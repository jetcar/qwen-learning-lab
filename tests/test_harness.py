import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from lab import harness


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / 'contract.py').write_text('import unittest\n', encoding='utf-8')
        self.task = {'id': 'test', 'prompt': 'Implement f', 'target_file': 'solution.py',
                     'test_file': 'contract.py', 'docker_image': 'python:3.12-alpine', 'max_attempts': 3}
        self.path = self.root / 'task.json'
        self.write_task()
        self.calls = []

    def tearDown(self):
        self.temp.cleanup()

    def write_task(self):
        self.path.write_text(json.dumps(self.task), encoding='utf-8')

    def test_repetition_preserves_attempt_and_stops_as_needs_teacher(self):
        def endpoint(route, payload=None, timeout=120):
            if route == '/api/tags':
                return {'models': [{'name': harness.MODEL, 'digest': 'test'}]}
            raise harness.ModelGenerationError('token repeat limit reached')
        with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', side_effect=endpoint) as api:
            state, run = harness.execute(self.path, self.root / 'repetition')
            self.assertEqual(state['status'], 'needs_teacher')
            self.assertEqual(len(state['attempts']), 1)
            self.assertTrue(state['attempts'][0]['result']['usage_unavailable'])
            self.assertFalse(state['attempts'][0]['result']['blocked'])
            count = api.call_count
            harness.execute(self.path, run)
            self.assertEqual(api.call_count, count)

    def test_database_mode_is_restricted_to_one_internal_postgres(self):
        self.task['database'] = {'network': 'bank-qwen-isolated-20261125',
                                 'container': 'bank-qwen-postgres-20261125'}
        self.write_task()
        network = {'Name': 'bank-qwen-isolated-20261125', 'Internal': True,
                   'Containers': {'123': {'Name': 'bank-qwen-postgres-20261125'}}}
        db = {'Name': '/bank-qwen-postgres-20261125', 'State': {'Running': True,
              'Health': {'Status': 'healthy'}}, 'Config': {'Image': 'postgres:15.20-bookworm',
              'Env': ['POSTGRES_USER=test user', 'POSTGRES_PASSWORD=p@ss/word',
                      'POSTGRES_DB=synthetic']}, 'HostConfig': {'PortBindings': {}},
              'NetworkSettings': {'Networks': {'bank-qwen-isolated-20261125': {}}}}
        with patch.object(harness.subprocess, 'run', side_effect=[
                type('Completed', (), {'returncode': 0, 'stdout': json.dumps(network)})(),
                type('Completed', (), {'returncode': 0, 'stdout': json.dumps(db)})()]) as run:
            options = harness.database_runtime(self.task['database'])
        self.assertEqual(options['network'], 'bank-qwen-isolated-20261125')
        self.assertIn('test%20user:p%40ss%2Fword@bank-qwen-postgres-20261125',
                      options['url'])
        self.assertEqual(run.call_count, 2)

    def test_database_mode_rejects_public_or_shared_network(self):
        config = {'network': 'bank-qwen-isolated-20261125',
                  'container': 'bank-qwen-postgres-20261125'}
        network = {'Name': config['network'], 'Internal': False,
                   'Containers': {'123': {'Name': config['container']}}}
        with patch.object(harness.subprocess, 'run', return_value=
                type('Completed', (), {'returncode': 0, 'stdout': json.dumps(network)})()):
            with self.assertRaisesRegex(RuntimeError, 'internal'):
                harness.database_runtime(config)

    def test_database_mode_rejects_published_ports_and_extra_members(self):
        config = {'network': 'bank-qwen-isolated-20261125',
                  'container': 'bank-qwen-postgres-20261125'}
        network = {'Name': config['network'], 'Internal': True, 'Containers': {
            '123': {'Name': config['container']}, '456': {'Name': 'unexpected'}}}
        with patch.object(harness.subprocess, 'run', return_value=
                type('Completed', (), {'returncode': 0, 'stdout': json.dumps(network)})()):
            with self.assertRaisesRegex(RuntimeError, 'only the declared'):
                harness.database_runtime(config)
        network['Containers'] = {'123': {'Name': config['container']}}
        db = {'Name': '/' + config['container'], 'State': {'Running': True,
              'Health': {'Status': 'healthy'}}, 'Config': {'Image': 'postgres:15.20-bookworm',
              'Env': ['POSTGRES_USER=u', 'POSTGRES_PASSWORD=p', 'POSTGRES_DB=d']},
              'HostConfig': {'PortBindings': {'5432/tcp': [{'HostPort': '5432'}]}},
              'NetworkSettings': {'Networks': {config['network']: {}}}}
        with patch.object(harness.subprocess, 'run', side_effect=[
                type('Completed', (), {'returncode': 0, 'stdout': json.dumps(network)})(),
                type('Completed', (), {'returncode': 0, 'stdout': json.dumps(db)})()]):
            with self.assertRaisesRegex(RuntimeError, 'published'):
                harness.database_runtime(config)

    def endpoint(self, route, payload=None, timeout=120):
        if route == '/api/tags':
            return {'models': [{'name': harness.MODEL, 'digest': 'synthetic'}]}
        self.calls.append(payload)
        return {'message': {'content': json.dumps({'code': 'def f(): return 42'})},
                'prompt_eval_count': 10, 'eval_count': 5}

    def test_repair_feedback_and_terminal_resume(self):
        results = [{'passed': False, 'blocked': False, 'output': 'Expected 42, got 3'},
                   {'passed': True, 'blocked': False, 'output': 'Ran 2 tests OK'}]
        with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', self.endpoint), \
                patch.object(harness, 'docker_test', side_effect=results) as check:
            state, run = harness.execute(self.path, self.root / 'run')
            self.assertEqual(state['status'], 'passed')
            self.assertEqual(state['input_tokens'], 20)
            self.assertEqual(state['output_tokens'], 10)
            self.assertIn('Expected 42, got 3', self.calls[1]['messages'][0]['content'])
            self.assertTrue(Path(state['artifact']).exists())
            harness.execute(self.path, run)
            self.assertEqual(check.call_count, 2)

    def test_observed_missing_name_guidance_reaches_retry(self):
        results = [{'passed': False, 'output': "NameError: name 'Callable' is not defined"},
                   {'passed': True, 'output': 'OK'}]
        with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', self.endpoint), \
                patch.object(harness, 'docker_test', side_effect=results):
            state, run = harness.execute(self.path, self.root / 'hint-run')
        self.assertEqual(state['status'], 'passed')
        self.assertIn("Name 'Callable' is undefined", self.calls[1]['messages'][0]['content'])
        first = json.loads((run / state['attempts'][0]['directory'] / 'result.json').read_text())
        self.assertEqual(first['output'], results[0]['output'])
        self.assertIn('repair_hint', first)

    def test_exhausted_is_finite(self):
        failures = [{'passed': False, 'blocked': False, 'output': f'bad {i}'} for i in range(3)]
        with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', self.endpoint), \
                patch.object(harness, 'docker_test', side_effect=failures) as check:
            state, _ = harness.execute(self.path, self.root / 'run')
            self.assertEqual(state['status'], 'exhausted')
            self.assertEqual(check.call_count, 3)

    def test_infrastructure_blocked_without_model_call(self):
        with patch.object(harness, 'preflight', side_effect=OSError('Docker unavailable')), \
                patch.object(harness, 'request_json') as model:
            state, _ = harness.execute(self.path, self.root / 'run')
            self.assertEqual(state['status'], 'blocked')
            model.assert_not_called()
            self.assertEqual(state['attempts'], [])

    def test_changed_contract_cannot_resume(self):
        with patch.object(harness, 'preflight', side_effect=OSError('offline')):
            _, run = harness.execute(self.path, self.root / 'run')
        self.task['prompt'] += ' changed'
        self.write_task()
        with self.assertRaises(ValueError):
            harness.execute(self.path, run)

    def test_interrupted_requests_consume_budget_on_resume(self):
        self.task['max_attempts'] = 1
        self.write_task()
        def disconnected(route, payload=None, timeout=120):
            if route == '/api/tags':
                return self.endpoint(route)
            raise OSError('Ollama disconnected during generation')
        with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', disconnected):
            state, run = harness.execute(self.path, self.root / 'run')
            self.assertEqual(state['status'], 'blocked')
            self.assertEqual(len(state['attempts']), 1)
            state, _ = harness.execute(self.path, run)
            self.assertEqual(state['status'], 'exhausted')

    def test_orphan_recovery_stops_only_unfinished_owned_container(self):
        import subprocess
        run = self.root / 'run'
        run.mkdir()
        entries = []
        for suffix in ('a' * 12, 'b' * 12):
            attempt = run / ('attempt-' + suffix)
            attempt.mkdir()
            harness.save(attempt / 'container.json', {'name': harness.container_name(attempt)})
            entries.append({'directory': attempt.name})
        harness.save(run / entries[1]['directory'] / 'result.json', {'passed': True})
        expected = harness.container_name(run / entries[0]['directory'])
        with patch.object(harness.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0, stdout=expected + '\n')) as docker:
            harness.recover_containers(run, {'attempts': entries})
            self.assertEqual(docker.call_count, 2)
            self.assertEqual(docker.call_args_list[1].args[0], ['docker', 'stop', '--time=1', expected])

    def test_resume_stop_failure_blocks_before_new_generation(self):
        import subprocess
        def interrupted(task, attempt):
            harness.save(attempt / 'container.json', {'name': harness.container_name(attempt)})
            raise OSError('Host interrupted')
        with patch.object(harness, 'preflight'), patch.object(harness, 'request_json', self.endpoint), \
                patch.object(harness, 'docker_test', side_effect=interrupted):
            state, run = harness.execute(self.path, self.root / 'run')
        name = harness.container_name(run / state['attempts'][0]['directory'])
        with patch.object(harness.subprocess, 'run', side_effect=[subprocess.CompletedProcess([], 0, stdout=name+'\n'), OSError('stop failed')]), \
                patch.object(harness, 'request_json') as model:
            state, _ = harness.execute(self.path, run)
            self.assertEqual(state['status'], 'blocked')
            model.assert_not_called()
            self.assertEqual(len(state['attempts']), 1)

    def test_early_exit_zero_without_receipt_fails(self):
        from io import BytesIO
        from unittest.mock import Mock
        attempt = self.root / 'attempt-cccccccccccc'
        (attempt / 'checks').mkdir(parents=True)
        fake = Mock(stdout=BytesIO(b''), returncode=0)
        fake.wait.return_value = 0
        task = harness.load_task(self.path)
        with patch.object(harness.subprocess, 'Popen', return_value=fake):
            result = harness.docker_test(task, attempt)
        self.assertFalse(result['passed'])
        self.assertEqual(result['returncode'], 0)

    def test_timeout_stop_failure_still_reaps_cli(self):
        from io import BytesIO
        from unittest.mock import Mock
        import subprocess
        attempt = self.root / 'attempt-dddddddddddd'
        (attempt / 'checks').mkdir(parents=True)
        fake = Mock(stdout=BytesIO(b''), returncode=-1)
        fake.wait.side_effect = [subprocess.TimeoutExpired('docker', 1), -1]
        with patch.object(harness.subprocess, 'Popen', return_value=fake), \
                patch.object(harness.subprocess, 'run', side_effect=OSError('stop failed')):
            with self.assertRaises(OSError):
                harness.docker_test(harness.load_task(self.path), attempt)
        fake.kill.assert_called_once()
        self.assertEqual(fake.wait.call_count, 2)

    def test_path_escape_rejected(self):
        for field, value in [('target_file', '../oops.py'), ('test_file', '../outside.py')]:
            original = self.task[field]
            self.task[field] = value
            self.write_task()
            with self.assertRaises(ValueError):
                harness.load_task(self.path)
            self.task[field] = original

    def test_zero_and_all_skipped_are_failures(self):
        # Execute only our trusted runner with a fake unittest suite, never generated code.
        from types import SimpleNamespace
        for count, run, skipped in [(0, 0, []), (2, 2, ['a', 'b'])]:
            suite = SimpleNamespace(countTestCases=lambda: count)
            result = SimpleNamespace(wasSuccessful=lambda: True, testsRun=run, skipped=skipped)
            with patch('unittest.defaultTestLoader.discover', return_value=suite), \
                    patch('unittest.TextTestRunner') as runner, patch('sys.path', []):
                runner.return_value.run.return_value = result
                with self.assertRaises(SystemExit) as raised:
                    exec(harness.RUNNER, {})
                self.assertNotEqual(raised.exception.code, 0)


if __name__ == '__main__':
    unittest.main()
