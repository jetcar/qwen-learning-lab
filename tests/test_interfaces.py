import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from lab import harness
from lab.interfaces import extract_interface, static_diagnostic, failure_signature


class InterfaceTests(unittest.TestCase):
    def test_legacy_task_keeps_fingerprint_shape_without_optional_field(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'checks.py').write_text('import unittest\n', encoding='utf-8')
            task = {'prompt': 'Implement f', 'target_file': 'solution.py', 'test_file': 'checks.py',
                    'docker_image': 'python:test'}
            path = root / 'task.json'
            path.write_text(json.dumps(task), encoding='utf-8')
            loaded = harness.load_task(path)
            self.assertNotIn('interfaces', loaded)
            self.assertEqual(loaded, dict(task, max_attempts=3, test_timeout_seconds=30,
                                         test_source='import unittest\n', contexts=[]))

    def test_extracts_contract_not_implementation_and_never_executes(self):
        source = '''raise RuntimeError("must not execute")
def count(items: list, *, strict: bool = True) -> int:
    return secret_implementation(items)
async def fetch(key: str) -> dict:
    pass
class Record:
    total: int = 0
    def value(self) -> int:
        return secret_implementation(self)
'''
        value = extract_interface('helpers.py', source)
        self.assertIn('async def fetch(key: str) -> dict', value['contract'])
        self.assertIn('  total: int', value['contract'])
        self.assertNotIn('secret_implementation', value['contract'])
        self.assertNotIn('RuntimeError', value['contract'])
        self.assertEqual(value['sync_nonawaitable'], ['count'])

    def test_await_guard_is_conservative_about_binding_and_return_type(self):
        contract = extract_interface('helpers.py', 'def count() -> int: ...\ndef later(): ...\nasync def fetch(): ...')
        bad = 'from helpers import count\nasync def f():\n    return await count()'
        self.assertEqual(static_diagnostic(bad, [contract])['diagnostic_type'], 'interface_await')
        for code in [bad.replace('helpers', 'other'),
                     'from helpers import count\nasync def f(count):\n    return await count()',
                     'from helpers import count\ncount = other\nasync def f():\n    return await count()',
                     'from helpers import later\nasync def f():\n    return await later()',
                     'from helpers import fetch\nasync def f():\n    return await fetch()',
                     'from helpers import *\nasync def f():\n    return await count()']:
            self.assertIsNone(static_diagnostic(code, [contract]), code)
        alias = bad.replace('import count', 'import count as calculate').replace('await count()', 'await calculate()')
        self.assertEqual(static_diagnostic(alias, [contract])['diagnostic_type'], 'interface_await')
        decorated = extract_interface('helpers.py', '@wrapper\ndef count() -> int: ...')
        self.assertIsNone(static_diagnostic(bad, [decorated]))
        for source in ['def count() -> int: ...\nasync def count(): ...',
                       'class int: pass\ndef count() -> int: ...',
                       'def count() -> int: ...\ncount = factory()']:
            self.assertIsNone(static_diagnostic(bad, [extract_interface('helpers.py', source)]))

    def test_syntax_check_includes_top_level_return(self):
        for code in ['def broken(', 'return 42']:
            self.assertEqual(static_diagnostic(code, [])['diagnostic_type'], 'syntax')

    def test_stable_failures_strip_receipt_paths_timing_but_keep_values(self):
        def result(path, nonce, duration, value=42):
            return {'diagnostic_type': 'test_failure', 'output':
                    f'File "{path}", line 10\nAssertionError: {value} != 7\nRan 2 tests in {duration}s\n'
                    f'__HARNESS_RECEIPT__{{"nonce":"{nonce}"}}\n'}
        first = failure_signature(result('/one/test.py', 'abc', '0.01'))
        self.assertEqual(first, failure_signature(result('C:\\two\\test.py', 'def', '1.35')))
        self.assertNotEqual(first, failure_signature(result('/one/test.py', 'abc', '0.01', 43)))

    def test_loop_stops_after_equivalent_failures_and_resume_does_not_call(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'checks.py').write_text('import unittest\n', encoding='utf-8')
            (root / 'helpers.py').write_text('def count() -> int: return 3', encoding='utf-8')
            task = {'prompt': 'Implement f', 'target_file': 'solution.py', 'test_file': 'checks.py',
                    'docker_image': 'python:test', 'max_attempts': 5, 'interface_files': ['helpers.py']}
            path = root / 'task.json'
            path.write_text(json.dumps(task), encoding='utf-8')
            calls = []
            def endpoint(route, payload=None, timeout=0):
                if route == '/api/tags':
                    return {'models': [{'name': harness.MODEL}]}
                calls.append(payload)
                return {'message': {'content': json.dumps({'code':
                    'from helpers import count\nasync def f():\n    return await count()'})}}
            with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', endpoint), \
                    patch.object(harness, 'docker_test') as docker:
                state, run = harness.execute(path, root / 'run')
                self.assertEqual(state['status'], 'needs_teacher')
                self.assertEqual(len(calls), 2)
                self.assertIn('def count() -> int', calls[0]['messages'][0]['content'])
                self.assertNotIn('return 3', calls[0]['messages'][0]['content'])
                self.assertEqual(state['attempts'][0]['result']['diagnostic_type'], 'interface_await')
                docker.assert_not_called()
                resumed, _ = harness.execute(path, run)
                self.assertEqual(resumed['status'], 'needs_teacher')
                self.assertEqual(len(calls), 2)
            (root / 'helpers.py').write_text('def count() -> int: return 4', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'changed task'):
                harness.execute(path, run)
            task['interface_files'] = ['../outside.py']
            path.write_text(json.dumps(task), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'inside'):
                harness.load_task(path)


if __name__ == '__main__':
    unittest.main()
