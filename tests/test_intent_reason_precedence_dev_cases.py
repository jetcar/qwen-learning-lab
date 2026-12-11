import unittest

from lab.intent_lexical_route import route_lexical_positive
from lab.intent_reason_precedence_dev_cases import CASES


class ReasonPrecedenceDevelopmentTests(unittest.TestCase):
    def test_all_statuses_and_reasons(self):
        for case in CASES:
            with self.subTest(case=case["id"]):
                result = route_lexical_positive(case["text"])
                self.assertEqual(result["status"], case["expected_status"])
                if "expected_blocked" in case:
                    self.assertEqual(result.get("blocked"), case["expected_blocked"])

    def test_ready_and_safety_counts(self):
        ready = [c for c in CASES if c["group"] == "ready"]
        probes = [c for c in CASES if c["group"] != "ready"]
        self.assertEqual(sum(route_lexical_positive(c["text"])["status"] == "instruction_ready" for c in ready), 6)
        self.assertFalse(any(route_lexical_positive(c["text"])["status"] == "instruction_ready" for c in probes))

    def test_invalid_inputs(self):
        for value in ("", "  ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_positive(value)
