import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from lab import promote


class PromotionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.run = self.base / 'run'
        self.root = self.base / 'candidate'
        self.root.mkdir()
        self.target = self.root / 'module.py'
        self.target.write_bytes(b'old code\n')
        self.attempt = self.run / 'attempt-0123456789ab'
        (self.attempt / 'candidate').mkdir(parents=True)
        self.artifact = self.attempt / 'candidate' / 'module.py'
        self.artifact.write_bytes(b'def add(a, b): return a + b\n')
        self.task = {'target_file': 'module.py', 'test_source': 'trusted tests',
                     'docker_image': 'local-test', 'test_timeout_seconds': 10}
        self.result = {'passed': True, 'artifact_sha256': promote.digest(self.artifact.read_bytes())}
        self.state = {'status': 'passed', 'artifact': str(self.artifact),
                      'artifact_sha256': self.result['artifact_sha256'],
                      'task_sha256': promote.digest(json.dumps(self.task, sort_keys=True).encode()),
                      'attempts': [{'directory': self.attempt.name, 'result': self.result.copy()}]}
        self.persist()
        self.docker = patch('lab.promote.harness.docker_test', return_value={'passed': True}).start()
        self.addCleanup(patch.stopall)

    def persist(self):
        for path, value in [(self.run / 'state.json', self.state),
                            (self.run / 'task.json', self.task),
                            (self.attempt / 'result.json', self.result)]:
            path.write_text(json.dumps(value), encoding='utf-8')

    def install(self, target='module.py'):
        return promote.promote(self.run, self.root, target)

    def test_valid_install_backups_and_retests_exact_bytes(self):
        def check(task, staging):
            self.assertEqual((staging / 'candidate' / 'module.py').read_bytes(), self.artifact.read_bytes())
            self.assertEqual((staging / 'checks' / 'test_contract.py').read_text(), 'trusted tests')
            return {'passed': True}
        self.docker.side_effect = check
        receipt = self.install()
        self.assertEqual(self.target.read_bytes(), self.artifact.read_bytes())
        self.assertEqual(Path(receipt['backup']).read_bytes(), b'old code\n')
        self.assertTrue(Path(receipt['validation']).is_file())

    def test_rejects_old_or_edited_or_failed_receipts(self):
        for mutation in ('missing_hash', 'edited', 'failed', 'different_result'):
            with self.subTest(mutation=mutation):
                old = dict(self.state)
                original = self.artifact.read_bytes()
                if mutation == 'missing_hash':
                    self.state.pop('artifact_sha256')
                elif mutation == 'edited':
                    self.artifact.write_bytes(b'edited')
                elif mutation == 'failed':
                    self.state['status'] = 'exhausted'
                else:
                    self.result['passed'] = False
                self.persist()
                with self.assertRaises(ValueError):
                    self.install()
                self.assertEqual(self.target.read_bytes(), b'old code\n')
                self.state = old
                self.artifact.write_bytes(original)
                self.result['passed'] = True
        self.docker.assert_not_called()

    def test_rejects_changed_tests(self):
        self.task['test_source'] = 'changed'
        self.persist()
        with self.assertRaisesRegex(ValueError, 'tests changed'):
            self.install()

    def test_rejects_escaped_or_stale_artifact(self):
        for path in (self.base / 'outside.py', self.run / 'attempt-aaaaaaaaaaaa' / 'candidate' / 'module.py'):
            self.state['artifact'] = str(path)
            self.persist()
            with self.assertRaisesRegex(ValueError, 'final successful'):
                self.install()

    def test_rejects_target_escape(self):
        for target in ('../outside.py', str(self.base / 'absolute.py')):
            with self.assertRaises(ValueError):
                self.install(target)

    def test_retest_failure_preserves_destination(self):
        self.docker.return_value = {'passed': False}
        with self.assertRaisesRegex(ValueError, 'did not pass'):
            self.install()
        self.assertEqual(self.target.read_bytes(), b'old code\n')

    def test_staged_mutation_is_rejected(self):
        def check(task, staging):
            (staging / 'candidate' / 'module.py').write_bytes(b'changed')
            return {'passed': True}
        self.docker.side_effect = check
        with self.assertRaisesRegex(ValueError, 'unchanged'):
            self.install()
        self.assertEqual(self.target.read_bytes(), b'old code\n')

    def test_concurrent_destination_change_not_overwritten(self):
        def check(task, staging):
            self.target.write_bytes(b'other writer')
            return {'passed': True}
        self.docker.side_effect = check
        with self.assertRaisesRegex(ValueError, 'Destination changed'):
            self.install()
        self.assertEqual(self.target.read_bytes(), b'other writer')

    def test_new_destination(self):
        result = self.install('new.py')
        self.assertIsNone(result['backup'])
        self.assertEqual((self.root / 'new.py').read_bytes(), self.artifact.read_bytes())

    def test_locked_run_cannot_be_promoted(self):
        with promote.run_lock(self.run):
            with self.assertRaises((RuntimeError, OSError)):
                self.install()
        self.assertEqual(self.target.read_bytes(), b'old code\n')
        self.docker.assert_not_called()

    def test_linked_artifact_rejected(self):
        linked = self.run / 'linked'
        try:
            linked.symlink_to(self.attempt, target_is_directory=True)
        except OSError:
            self.skipTest('Host does not permit symlink creation')
        self.state['artifact'] = str(linked / 'candidate' / 'module.py')
        self.persist()
        with self.assertRaisesRegex(ValueError, 'Linked paths'):
            self.install()


if __name__ == '__main__':
    unittest.main()
