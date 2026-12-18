import unittest

from lab.intent_reason_boundary68_cases import CASES
from lab.intent_reason_boundary68_evaluate import evaluate


class Boundary68DevelopmentTests(unittest.TestCase):
    def test_evaluator_emits_complete_metrics_after_guard_exception(self):
        calls = []

        def route(value):
            calls.append(value)
            if value == "":
                raise RuntimeError("guard failure")
            if value in ("   ", None, 123):
                raise ValueError("invalid")
            return {"status": "instruction_ready", "blocked": None}

        result = evaluate(CASES[:1], route=route)
        self.assertEqual(len(calls), 5)
        self.assertEqual(result["calls"], 5)
        self.assertEqual(result["guards"]["empty"], "error:RuntimeError")
        self.assertEqual(result["guards"]["blank"], "rejected")
        self.assertEqual(result["guards"]["none"], "rejected")
        self.assertEqual(result["guards"]["integer"], "rejected")
        self.assertIn("criteria", result)
        self.assertIn("accepted", result)

