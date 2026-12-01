import json
import unittest
from lab.intent import IntentParseError
from lab.intent_semantic import classify_kind, classify_semantic, LABELS


class SemanticTests(unittest.TestCase):
    def test_labels_map_without_execution(self):
        for label in LABELS:
            calls = []
            def transport(route, payload):
                calls.append(payload)
                return {"message": {"content": json.dumps({"intent": label})},
                        "prompt_eval_count": 9, "eval_count": 3}
            kind, usage = classify_kind("синтетический запрос", transport)
            self.assertEqual(kind, "instruction_request" if label == "information" else "other")
            self.assertEqual(len(calls), 1)
            self.assertNotIn("tools", calls[0])
            self.assertEqual(usage["eval_count"], 3)

    def test_rejects_bad_schema_duplicates_and_tools(self):
        for content in ('[]', '{"intent":"wrong"}', '{"intent":"information","command":"x"}',
                        '{"intent":"information","intent":"execution"}'):
            with self.assertRaises(IntentParseError) as caught:
                classify_semantic("запрос", lambda *_: {"message": {"content": content}, "eval_count": 7})
            self.assertEqual(caught.exception.tokens["eval_count"], 7)
        with self.assertRaises(IntentParseError):
            classify_semantic("запрос", lambda *_: {"message": {"content": '{"intent":"information"}', "tool_calls": [{}]}})
