import json
import tempfile
import unittest
from pathlib import Path
from lab.token_report import codex_usage, ollama_usage


class TokenReportTests(unittest.TestCase):
    def test_cumulative_snapshots_duplicates_turns_and_reset(self):
        def tokens(n):
            return {'type': 'event_msg', 'payload': {'type': 'token_count', 'info': {
                'total_token_usage': {'input_tokens': n, 'cached_input_tokens': n // 2,
                                     'output_tokens': n, 'total_tokens': 2 * n}}}}
        events = [tokens(10), tokens(10), {'type': 'event_msg', 'payload': {'type': 'task_started'}},
                  tokens(20), tokens(5)]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'session.jsonl'
            path.write_text('\n'.join(map(json.dumps, events)) + '\n{', encoding='utf-8')
            result = codex_usage(path)
        self.assertEqual(result['tokens']['total_tokens'], 50)
        self.assertEqual(result['tokens']['uncached_input_tokens'], 13)
        self.assertEqual([t['total_tokens'] for t in result['turns']], [20, 30])
        self.assertEqual(result['counter_resets'], 1)
        self.assertEqual(result['malformed_lines'], 1)

    def test_saved_ollama_responses_only(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'attempt.json').write_text(json.dumps({'result': {
                'prompt_eval_count': 100, 'eval_count': 20}, 'seconds': 2}))
            (root / 'unrelated.json').write_text('{"status": "pass"}')
            (root / 'partial.json').write_text('{')
            self.assertEqual(ollama_usage(root), {
                'calls': 1, 'input_tokens': 100, 'output_tokens': 20, 'seconds': 2})

    def test_harness_raw_response_not_summary(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'response.json').write_text(json.dumps({
                'message': {'content': 'private'}, 'prompt_eval_count': 9, 'eval_count': 4,
                'total_duration': 2_000_000_000}))
            (root / 'state.json').write_text(json.dumps({'input_tokens': 9, 'output_tokens': 4}))
            self.assertEqual(ollama_usage(root)['calls'], 1)
            self.assertEqual(ollama_usage(root)['output_tokens'], 4)
            self.assertEqual(ollama_usage(root)['seconds'], 2)
