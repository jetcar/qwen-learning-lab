import unittest
from unittest.mock import Mock
from lab.local_cycles import Progress, run_cycles


def test_event(passed=True, count=1, snapshot='a', **args):
    return {'name': 'run_tests', 'allowed': True, 'arguments': args,
            'result': {'ok': passed, 'tests_run': count, 'skipped': 0,
                       'snapshot_sha256': snapshot}}


class LocalCycleTests(unittest.TestCase):
    def test_progress_requires_new_evidence_and_never_oscillation(self):
        tracker = Progress()
        self.assertFalse(tracker.observe([test_event(False)])[0])
        self.assertTrue(tracker.observe([test_event(True)])[0])
        self.assertFalse(tracker.observe([test_event(False)])[0])
        self.assertFalse(tracker.observe([test_event(True)])[0])
        self.assertFalse(tracker.observe([test_event(True, snapshot='b')])[0])
        self.assertTrue(tracker.observe([test_event(True, count=2, snapshot='c')])[0])
        self.assertFalse(tracker.observe([test_event(True, count=3, snapshot='c')])[0])

    def test_first_pass_and_markdown_are_not_improvement(self):
        tracker = Progress()
        self.assertFalse(tracker.observe([test_event()])[0])
        self.assertFalse(tracker.observe([{'name':'write_file', 'allowed':True,
            'arguments':{'path':'PROGRESS.md'}, 'result':{'ok':True}}])[0])
        self.assertFalse(tracker.observe([test_event(start_dir='.', pattern='test*.py', python_path=[])])[0])

    def test_three_stalls_stop_and_context_is_bounded(self):
        agent = Mock()
        agent.messages = [{'role':'assistant', 'content':'old'}]
        agent.tokens = {'input':1, 'output':2}
        agent.cycle_evidence = [test_event()]
        agent.turn.return_value = {'status':'completed'}
        result = run_cycles(agent, 'implement a feature', 10, ['run_tests'])
        self.assertEqual(result['status'], 'no_progress')
        self.assertEqual(agent.turn.call_count, 3)
        self.assertEqual(agent.messages, [])
        self.assertLess(len(agent.turn.call_args.args[0]), 16000)
        self.assertEqual(agent.turn.call_args.kwargs['required_tools'], ['run_tests'])

    def test_denied_stops_immediately(self):
        agent = Mock(messages=[], tokens={}, cycle_evidence=[])
        agent.turn.return_value = {'status':'denied'}
        self.assertEqual(run_cycles(agent, 'task', 10)['status'], 'denied')
        self.assertEqual(agent.turn.call_count, 1)

    def test_bound_is_not_project_completion(self):
        agent = Mock(messages=[], tokens={}, cycle_evidence=[])
        agent.turn.return_value = {'status':'completed'}
        self.assertEqual(run_cycles(agent, 'task', 2)['status'], 'cycle_limit')
        for invalid in (0, 11):
            with self.assertRaises(ValueError):
                run_cycles(agent, 'task', invalid)

    def test_successful_paths_survive_handoff_without_file_contents(self):
        event = {'name':'read_file','allowed':True,'arguments':{'path':'src/auth.py'},
                 'result':{'ok':True,'text':'PRIVATE_CODE'}}
        useful, feedback = Progress().observe([event])
        self.assertFalse(useful)
        self.assertIn('src/auth.py', str(feedback))
        self.assertNotIn('PRIVATE_CODE', str(feedback))
