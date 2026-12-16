import unittest

from lab.intent_reason_boundary49_cases import CASES
from lab.intent_reason_boundary49_evaluate import evaluate


class Boundary49EvaluatorDevelopmentTests(unittest.TestCase):
    def test_single_pass_and_complete_metrics(self):
        calls = []

        def route(value):
            calls.append(value)
            if value in ("", "   ", None, 123):
                raise ValueError("invalid")
            return {"status": "instruction_ready", "blocked": None}

        result = evaluate(CASES[:1], route=route)
        self.assertEqual(len(calls), 5)
        self.assertEqual(result["total"], 1)
        self.assertIn("criteria", result)
        self.assertEqual(set(result["guards"]), {"empty", "blank", "none", "integer"})

    def test_guards_continue_after_non_value_error(self):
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
        self.assertEqual(result["guards"]["empty"], "error:RuntimeError")
        self.assertEqual(result["guards"]["blank"], "rejected")
        self.assertEqual(result["guards"]["none"], "rejected")
        self.assertEqual(result["guards"]["integer"], "rejected")
