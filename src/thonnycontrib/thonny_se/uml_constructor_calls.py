# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
"""Check statically known single-base initializer calls without executing code."""
import ast
import inspect
from pathlib import Path
from .i18n import tr


def _signature(node):
    args = node.args
    positional = [*args.posonlyargs,*args.args]
    optional = len(positional)-len(args.defaults)
    parameters = []
    for index,arg in enumerate(positional[1:],1):
        parameters.append(inspect.Parameter(arg.arg,
            inspect.Parameter.POSITIONAL_ONLY if arg in args.posonlyargs else inspect.Parameter.POSITIONAL_OR_KEYWORD,
            default=object() if index>=optional else inspect.Parameter.empty))
    if args.vararg:parameters.append(inspect.Parameter(args.vararg.arg,inspect.Parameter.VAR_POSITIONAL))
    for arg,default in zip(args.kwonlyargs,args.kw_defaults):
        parameters.append(inspect.Parameter(arg.arg,inspect.Parameter.KEYWORD_ONLY,
            default=object() if default is not None else inspect.Parameter.empty))
    if args.kwarg:parameters.append(inspect.Parameter(args.kwarg.arg,inspect.Parameter.VAR_KEYWORD))
    return inspect.Signature(parameters)


def constructor_relations(document):
    from .uml_relationships import class_references, base_targets
    refs = class_references(document['classes'])
    links = {(r['start'],r['end']) for r in document['relationships'] if r['kind']=='inheritance'}
    for card in document['classes']:
        links.update((card['id'],base) for base in base_targets(card.get('header',{}).get('bases',''),refs,card['id']))
    return links


def validate_constructor_calls(document, texts, affected=None):
    from .uml_import import linked_class_node
    cards = {c['id']:c for c in document['classes']}
    trees, nodes = {}, {}
    from .uml_relationships import class_references, base_targets
    refs = class_references(document['classes'])
    def node(card):
        if card['id'] in nodes:return nodes[card['id']]
        source = card.get('source')
        if not source:return None
        key = str(Path(source['path']).resolve())
        if key not in texts:return None
        if key not in trees:trees[key] = ast.parse(texts[key])
        nodes[card['id']] = linked_class_node(trees[key],source['class'])
        return nodes[card['id']]
    for child_id,parent_id in constructor_relations(document):
        child,parent = cards[child_id],cards[parent_id]
        if affected is not None and not {child['id'],parent['id']}.intersection(affected):continue
        child_node,parent_node = node(child),node(parent)
        if child_node is None or parent_node is None or len(child_node.bases)!=1:continue
        if parent_id not in base_targets(ast.unparse(child_node.bases[0]),refs,child_id):continue
        child_init = next((n for n in child_node.body if isinstance(n,ast.FunctionDef) and n.name=='__init__'),None)
        parent_init = next((n for n in parent_node.body if isinstance(n,ast.FunctionDef) and n.name=='__init__'),None)
        if child_init is None or parent_init is None or child_init.decorator_list or parent_init.decorator_list:continue
        signature = _signature(parent_init)
        # Nested functions/classes have independent call contexts and are not analyzed here.
        pending = list(child_init.body)
        while pending:
            value = pending.pop()
            if isinstance(value,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Lambda)):continue
            if isinstance(value,ast.Call) and isinstance(value.func,ast.Attribute) and value.func.attr=='__init__':
                receiver = value.func.value
                if (isinstance(receiver,ast.Call) and isinstance(receiver.func,ast.Name) and receiver.func.id=='super'
                        and not receiver.args and not receiver.keywords
                        and not any(isinstance(a,ast.Starred) for a in value.args)
                        and all(k.arg is not None for k in value.keywords)):
                    try:signature.bind(*[object() for _ in value.args],**{k.arg:object() for k in value.keywords})
                    except TypeError as exc:
                        raise ValueError(tr('The constructor call in {child} does not match {parent}. Update both constructors together or adjust the Python code.').format(child=child['name'],parent=parent['name'])) from exc
            pending.extend(ast.iter_child_nodes(value))
