import unittest
from lab.intent_actor import classify, extract
from lab.intent import IntentParseError


class ActorTests(unittest.TestCase):
    def test_explanation_about_assistant_is_not_execution(self):
        def transport(*args):
            return {'message': {'content': '{"outcome":"explanation","actor":"assistant"}'}, 'eval_count': 10}
        kind, usage = classify('Explain', transport)
        self.assertEqual(kind, 'instruction_request')
        self.assertEqual(usage['eval_count'], 10)

    def test_invalid_or_duplicate_fields_rejected(self):
        for content in ('{"outcome":"change","actor":"robot"}', '{"outcome":"change","outcome":"explanation","actor":"user"}'):
            with self.assertRaises(IntentParseError):
                extract('x', lambda *args: {'message': {'content': content}})
