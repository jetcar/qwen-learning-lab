"""Read Python contracts without importing or executing project code."""
import ast
import hashlib
from pathlib import PurePosixPath
import re


def extract_interface(name, source):
    tree = ast.parse(source, filename=name)
    lines, sync = [], []
    bindings = {}
    for node in tree.body:
        names = []
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names = [node.name]
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [alias.asname or alias.name.split('.')[0] for alias in node.names]
        else:
            names = [item.id for item in ast.walk(node) if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store)]
        for bound in names:
            bindings[bound] = bindings.get(bound, 0) + 1
    def signature(node, prefix=''):
        kind = 'async def ' if isinstance(node, ast.AsyncFunctionDef) else 'def '
        returns = ' -> ' + ast.unparse(node.returns) if node.returns else ''
        lines.append(prefix + kind + node.name + '(' + ast.unparse(node.args) + ')' + returns)
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            signature(node)
            # A sync function may return an awaitable. Only reject await when its
            # explicit contract says it returns a plain built-in value.
            if (isinstance(node, ast.FunctionDef) and not node.decorator_list
                    and bindings.get(node.name) == 1 and '*' not in bindings
                    and isinstance(node.returns, ast.Name)
                    and node.returns.id not in bindings
                    and node.returns.id in {'int', 'float', 'str', 'bool', 'bytes', 'dict', 'list', 'tuple', 'set'}):
                sync.append(node.name)
        elif isinstance(node, ast.ClassDef):
            lines.append('class ' + node.name + ':')
            for member in node.body:
                if isinstance(member, ast.AnnAssign) and isinstance(member.target, ast.Name):
                    lines.append('  ' + member.target.id + ': ' + ast.unparse(member.annotation))
                elif isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    signature(member, '  ')
    module = '.'.join(PurePosixPath(name.replace('\\', '/')).with_suffix('').parts)
    return {'name': name, 'module': module, 'sha256': hashlib.sha256(source.encode()).hexdigest(),
            'contract': '\n'.join(lines), 'sync_nonawaitable': sync}


def static_diagnostic(code, interfaces):
    try:
        tree = ast.parse(code)
        compile(tree, '<candidate>', 'exec')
    except SyntaxError as exc:
        return {'passed': False, 'blocked': False, 'diagnostic_type': 'syntax',
                'output': f'SyntaxError: {exc.msg} (line {exc.lineno})'}
    known = {item['module']: set(item['sync_nonawaitable']) for item in interfaces}
    imported, ambiguous = {}, set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            for alias in node.names:
                local = alias.asname or alias.name
                if local in imported or alias.name == '*':
                    ambiguous.add(local)
                if not node.level and alias.name in known.get(node.module, set()):
                    imported[local] = node.module + '.' + alias.name
                else:
                    ambiguous.add(local)
        elif isinstance(node, ast.Import):
            ambiguous.update(alias.asname or alias.name.split('.')[0] for alias in node.names)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            ambiguous.add(node.id)
        elif isinstance(node, ast.arg):
            ambiguous.add(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            ambiguous.add(node.name)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            ambiguous.add(node.name)
        elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
            ambiguous.add(node.name)
        elif isinstance(node, ast.MatchMapping) and node.rest:
            ambiguous.add(node.rest)
    if '*' in ambiguous:
        return None
    for node in ast.walk(tree):
        if isinstance(node, ast.Await) and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name):
            name = node.value.func.id
            if name in imported and name not in ambiguous:
                return {'passed': False, 'blocked': False, 'diagnostic_type': 'interface_await',
                        'output': f'Interface contract: {imported[name]} is synchronous and returns a non-awaitable value; remove await.'}
    return None


def failure_signature(result):
    """Stable comparison, retaining assertion values while dropping run noise."""
    output = re.sub(r'^__HARNESS_RECEIPT__.*$', '', result.get('output', ''), flags=re.M)
    output = re.sub(r'File "[^"]+", line \d+', 'File <path>, line <n>', output)
    output = re.sub(r'(?m)^Ran \d+ tests? in [\d.]+s\s*$', '', output)
    output = re.sub(r'qwen-harness-[0-9a-f]+|attempt-[0-9a-f]+', '<run>', output)
    output = re.sub(r'0x[0-9a-fA-F]+', '<address>', output)
    normalized = ' '.join(output.split())
    return hashlib.sha256((result['diagnostic_type'] + ':' + normalized).encode()).hexdigest()
