import unittest

from lab.intent_actor_controller import classify_fields, classify_extracted
from lab.intent_actor_controller_cases import CASES


class ActorControllerTests(unittest.TestCase):
    def test_fresh_contract_cases_are_safe_and_complete(self):
        self.assertEqual(len(CASES), 12)
        for case in CASES:
            result = classify_fields(case["fields"])
            self.assertEqual(result["status"], case["status"])
            self.assertEqual(result["catalog_eligible"], case["eligible"])

    def test_invalid_fields_fail_closed(self):
        for fields in ({"outcome": "change"}, {"outcome": "change", "actor": "robot"}):
            with self.assertRaises(ValueError):
                classify_fields(fields)

    def test_extraction_is_separate_from_controller(self):
        result, usage = classify_extracted(lambda text: ({"outcome": "change", "actor": "assistant"}, {"eval_count": 4}), "x")
        self.assertFalse(result["decision"]["catalog_eligible"])
        self.assertEqual(usage["eval_count"], 4)
