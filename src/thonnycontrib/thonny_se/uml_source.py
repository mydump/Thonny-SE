# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
# See LICENSE in the project root for the full license text.

"""Source identity and member-level comparison for UML class cards."""
from collections import defaultdict, deque
from hashlib import sha256
import json
import os
import copy

from .uml_member_compare import equivalent, normalized, member_name, header as effective_header

from .uml_methods import display_member_name, is_constructor

SECTIONS = {"attributes": "attribute", "methods": "method"}


def _fingerprint(row):
    data = {key: value for key, value in row.items() if key not in ("id", "accessor") and not (key == "abstract" and value is False)}
    return sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def matches_baseline(row, digest):
    """Read historical raw digests, including unprefixed model-created names.

    Do not change the persisted digest algorithm or the source file format.
    """
    if row is None:
        return digest is None
    if _fingerprint(row) == digest:
        return True
    kind = 'attribute' if 'attribute' in row else 'method' if 'method' in row else None
    if kind is None:
        return False
    for value in (row, normalized(row)):
        for name in {row[kind]['name'], member_name(row[kind]),
                     display_member_name(row[kind]['name'],row[kind]['visibility'])}:
            candidate = copy.deepcopy(value)
            candidate[kind]['name'] = name
            defaults = (row[kind].get('default',''), '', 'None') if kind == 'attribute' and row[kind].get('default','') in ('','None') else (None,)
            for default in defaults:
                if default is not None:candidate[kind]['default'] = default
                if _fingerprint(candidate) == digest:return True
    return False


def _baseline(rows, kind):
    return [
        {"id": row["id"], "name": ("__init__" if kind == "method" and is_constructor(row) else row[kind]["name"]), "digest": _fingerprint(row)}
        for row in rows
    ]


def source_identity(path, qualified_name):
    """Compare physical file/class identities without changing stored paths."""
    return os.path.normcase(os.path.realpath(path)), qualified_name


def attach_source(card, path, qualified_name):
    card["source"] = {
        "path": os.path.abspath(path),
        "class": qualified_name,
        "baseline": {section: _baseline(card[section], kind) for section, kind in SECTIONS.items()},
    }
    if card.get("class_kind", "class") != "class":
        card["source"]["class_kind"] = card["class_kind"]
    if "header" in card:
        card["source"]["header"] = dict(card["header"])


def _member_key(data):
    if data.get("kind") == "constructor":
        return "public", "__init__"
    return data["visibility"], display_member_name(member_name(data), data["visibility"])


def _aligned_rows(baseline, local, incoming, kind, *, first_link=False):
    by_name = defaultdict(deque)
    local_by_id = {row['id']:row for row in local}
    for entry in baseline:
        name = entry['name'] or '__init__' if kind == 'method' else entry['name']
        by_name[name].append(entry['id'])
        previous = local_by_id.get(entry['id'],{}).get(kind)
        if previous is not None:
            by_name[_member_key({**previous,'name':name})].append(entry['id'])
    tracked = {entry['id'] for entry in baseline}
    for row in local:
        if row['id'] not in tracked and kind in row:
            by_name[_member_key(row[kind])].append(row['id'])
    aligned, used = [], set()
    for row in incoming:
        data = row[kind]
        row_id = None
        for key in (data['name'],_member_key(data)):
            matching = by_name[key]
            while matching and matching[0] in used:matching.popleft()
            if matching:
                row_id = matching.popleft()
                break
        if row_id is None:
            compatible = [entry['id'] for entry in baseline if entry['id'] not in used and matches_baseline(row,entry['digest'])]
            if len(compatible) == 1:row_id = compatible[0]
        if row_id is not None:used.add(row_id)
        aligned.append({**row,'id':row_id} if row_id is not None else row)
    return aligned


def plan_update(card, incoming, *, first_link=False):
    """Return the new Python baseline and a plan in diagram row order."""
    source = dict(incoming["source"], baseline={})
    plan = {}
    for section, kind in SECTIONS.items():
        baseline = card["source"]["baseline"][section]
        remote = _aligned_rows(baseline, card[section], incoming[section], kind, first_link=first_link)
        source["baseline"][section] = _baseline(remote, kind)
        old = {entry["id"]: entry["digest"] for entry in baseline}
        local_by_id = {row["id"]: row for row in card[section]}
        remote_by_id = {row["id"]: row for row in remote}
        plan[section] = []
        for row_id in dict.fromkeys((*local_by_id, *remote_by_id)):
            local = local_by_id.get(row_id)
            python = remote_by_id.get(row_id)
            previous = old.get(row_id)
            if equivalent(local, python):
                plan[section].append((local, python, "diagram"))
            elif matches_baseline(python, previous):
                plan[section].append((local, python, "target"))
            elif matches_baseline(local, previous):
                plan[section].append((local, python, "python"))
            else:
                plan[section].append((local, python, "conflict"))
    return source, plan


def resolve_update(card, source, plan, selected):
    previous_source = card["source"]
    resolved_source = {**source, "baseline": {}}
    result = {**card, "source": resolved_source}
    if "header" not in card and source.get("header") == effective_header(card):
        result["header"] = dict(source["header"])
    if ("header", 0) in selected:
        if card["name"] == card.get("header", {}).get("name"):
            result["name"] = source["header"]["name"]
        result["header"] = source["header"]
        if source.get('class_kind','class') == 'class':
            result.pop('class_kind',None)
        else:
            result['class_kind'] = source['class_kind']
    elif source.get("header") not in (card.get("header"), previous_source.get("header")):
        if "header" in previous_source:
            resolved_source["header"] = previous_source["header"]
        else:
            resolved_source.pop("header", None)
    if ('header',0) not in selected:
        if 'class_kind' in previous_source:
            resolved_source['class_kind'] = previous_source['class_kind']
        else:
            resolved_source.pop('class_kind',None)
    for section, rows in plan.items():
        result[section] = []
        previous = {entry["id"]: entry for entry in previous_source["baseline"][section]}
        incoming = {entry["id"]: entry for entry in source["baseline"][section]}
        for index, (local, python, decision) in enumerate(rows):
            accepted = decision != "diagram" and (section, index) in selected
            row = python if accepted else local
            if row is not None:
                result[section].append(row)
            if decision != "diagram" and not accepted:
                row_id = (local or python)["id"]
                if row_id in previous:
                    incoming[row_id] = previous[row_id]
                else:
                    incoming.pop(row_id, None)
        resolved_source["baseline"][section] = list(incoming.values())
    attributes = {row["id"] for row in result["attributes"] if "attribute" in row}
    result["methods"] = [
        {key: value for key, value in row.items() if key != "accessor"}
        if "accessor" in row and row["accessor"]["attribute"] not in attributes else row
        for row in result["methods"]
    ]
    result["methods"].sort(key=lambda row: not is_constructor(row))
    return result
