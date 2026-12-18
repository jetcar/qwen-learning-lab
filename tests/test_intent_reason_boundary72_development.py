import unittest

from lab.intent_reason_boundary72_cases import CASES
from lab.intent_reason_boundary72_evaluate import evaluate


class Boundary72DevelopmentTests(unittest.TestCase):
    def test_case_shape_and_evaluator(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(
            [sum(case["group"] == group for case in CASES)
             for group in ("ready", "precedence", "safety")],
            [6, 8, 10],
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        result = evaluate(CASES[:1])
        self.assertEqual(result["calls"], 5)
        self.assertEqual(result["tokens"], {"prompt_eval_count": 0, "eval_count": 0})

    def test_evaluator_continues_after_non_value_error(self):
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
        self.assertIn("criteria", result)
        self.assertIn("accepted", result)
