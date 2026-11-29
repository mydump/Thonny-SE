# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
"""In-memory declaration comparison; stored source fingerprints stay unchanged."""
import ast
import copy
from .uml_methods import display_member_name, python_visibility


def expression(text):
    if not text:
        return ''
    try:
        return ast.unparse(ast.parse(text, mode='eval').body)
    except (SyntaxError, ValueError, RecursionError):
        return text


def member_name(data):
    if data.get('kind') == 'constructor':
        return '__init__'
    visibility = data.get('visibility', 'public')
    prefix = {'private': '__', 'protected': '_', 'public': ''}[visibility]
    name = data.get('name','')
    return prefix + display_member_name(name, python_visibility(name))


def normalized(row):
    """Compare declarations without evaluating annotations or default expressions."""
    if row is None:
        return None
    value = {k: copy.deepcopy(v) for k,v in row.items()
             if k not in ('id','accessor') and not (k == 'abstract' and v is False)}
    kind = 'attribute' if 'attribute' in value else 'method' if 'method' in value else None
    if kind is None:
        return value
    data = value[kind]
    data['name'] = member_name(data)
    if kind == 'attribute':
        data['type'] = expression(data['type'])
        # The instance-code generator emits None for an unspecified initial value.
        data['default'] = expression(data['default'] or 'None')
    else:
        data['return_type'] = expression(data['return_type'])
        if data['kind'] != 'constructor' and data['return_type'] == 'None':
            data['kind'], data['return_type'] = 'procedure', ''
        for p in data['parameters']:
            p['type'] = expression(p['type'])
            p['default'] = expression(p['default'])
            if p.get('kind') == 'positional':
                p.pop('kind')
    return value


def equivalent(left, right):
    return normalized(left) == normalized(right)


def header(card):
    data = card.get('header', {'name':card['name'], 'bases':''})
    bases = data.get('bases','')
    if bases:
        try:
            node = ast.parse('class Placeholder('+bases+'): pass').body[0]
            bases = ', '.join(ast.unparse(part) for part in [*node.bases,*node.keywords])
        except (SyntaxError,ValueError,RecursionError):pass
    return {**data, 'bases':bases}


def without_implicit_constructor(card, incoming, source):
    """Do not turn an unchanged generated initializer into a new model member."""
    if any(r.get('method',{}).get('kind') == 'constructor' or r.get('method',{}).get('name') == '__init__'
           for r in card['methods']):
        return incoming
    try:
        from .uml_codegen import generate_class
        from .uml_import import linked_class_node
        actual = linked_class_node(ast.parse(source), incoming['source']['class'])
        expected = ast.parse(generate_class(card)).body[-1]
        actual = next(n for n in actual.body if isinstance(n,ast.FunctionDef) and n.name == '__init__')
        initializer = next((n for n in expected.body if isinstance(n,ast.FunctionDef) and n.name == '__init__'), None)
        if initializer is None:
            from .uml_codegen import constructor_lines
            lines = constructor_lines(bool(expected.bases))
            initializer = ast.parse('\n'.join(lines + (['    pass'] if len(lines)==1 else []))).body[0]
        expected = initializer
        if actual.decorator_list or ast.dump(actual.args) != ast.dump(expected.args):return incoming
        body = lambda n:[ast.dump(x) for x in n.body if not isinstance(x,ast.Pass)]
        if body(actual) != body(expected):return incoming
    except (ValueError,SyntaxError,StopIteration,RecursionError):
        return incoming
    return {**incoming, 'methods':[r for r in incoming['methods'] if r['method']['name'] != '__init__']}
