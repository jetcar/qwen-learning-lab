import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from lab.job_watch import observe, reserve, run, single_instance


class JobWatchTests(unittest.TestCase):
    def test_success_triggers_once_and_next_run_triggers(self):
        state = {}
        job = {'status': 'idle', 'lastRun': 'one'}
        self.assertEqual(observe(state, job, 0), 'trigger')
        reserve(state)
        self.assertEqual(observe(state, job, 100), 'wait')
        self.assertEqual(observe(state, {'status': 'running', 'lastRun': 'two'}, 101), 'wait')
        self.assertEqual(observe(state, {'status': 'idle', 'lastRun': 'two'}, 102), 'trigger')

    def test_protected_states_never_trigger(self):
        for status in ('paused', 'waiting_user', 'running', 'recovering', 'unknown'):
            self.assertEqual(observe({}, {'status': status, 'lastRun': 'one'}, 100), 'wait')
        self.assertEqual(observe({}, {'status': 'idle'}, 100), 'wait')

    def test_errors_back_off_and_stop_after_three(self):
        state = {}
        now = 0
        for attempt in range(3):
            job = {'status': 'error', 'lastRun': str(attempt)}
            self.assertEqual(observe(state, job, now), 'wait')
            delay = 60 * 2 ** attempt
            self.assertEqual(observe(state, job, now + delay - 1), 'wait')
            self.assertEqual(observe(state, job, now + delay), 'trigger')
            reserve(state)
            self.assertEqual(observe(state, job, now + delay + 1), 'wait')
            now += delay + 2
        self.assertEqual(observe(state, {'status': 'interrupted', 'lastRun': 'four'}, now), 'stop')
        self.assertEqual(observe(state, {'status': 'idle', 'lastRun': 'five'}, now), 'trigger')
        self.assertEqual(state['failure_retries'], 0)

    def test_single_instance(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'watch.lock'
            with single_instance(path):
                with self.assertRaises(OSError):
                    with single_instance(path):
                        self.fail('second watcher acquired lock')
            with single_instance(path):
                pass

    def test_only_selected_job_and_restart_deduplication(self):
        with tempfile.TemporaryDirectory() as directory:
            state_dir = Path(directory)
            jobs = [{'id': 'other', 'status': 'idle', 'lastRun': 'a'},
                    {'id': 'chosen', 'status': 'idle', 'lastRun': 'b'}]
            with patch('lab.job_watch.request', side_effect=[jobs, None]) as api:
                with patch('lab.job_watch.time.sleep', side_effect=KeyboardInterrupt):
                    with self.assertRaises(KeyboardInterrupt):
                        run('chosen', state_dir)
                self.assertEqual(api.call_args_list[-1].args, ('/api/run/chosen', 'POST'))
            with patch('lab.job_watch.request', return_value=jobs) as api:
                with patch('lab.job_watch.time.sleep', side_effect=KeyboardInterrupt):
                    with self.assertRaises(KeyboardInterrupt):
                        run('chosen', state_dir)
                self.assertEqual(api.call_count, 1)

    def test_http_failure_backoff(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch('lab.job_watch.request', side_effect=OSError('private detail')):
                with patch('lab.job_watch.time.sleep', side_effect=KeyboardInterrupt) as sleep:
                    with self.assertRaises(KeyboardInterrupt):
                        run('chosen', Path(directory))
                sleep.assert_called_once_with(60)
            self.assertNotIn('private detail', (Path(directory) / 'chosen.jsonl').read_text())
