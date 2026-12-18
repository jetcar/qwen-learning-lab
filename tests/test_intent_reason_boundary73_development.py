import hashlib
import json
import unittest

from lab.intent_reason_boundary73_cases import CASES
from lab.intent_reason_boundary73_evaluate import evaluate


class Boundary73DevelopmentTests(unittest.TestCase):
    def test_case_shape_and_evaluator(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            [sum(case["group"] == group for case in CASES)
             for group in ("ready", "precedence", "safety")],
            [6, 8, 10],
        )
        self.assertEqual(
            hashlib.sha256(
                json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode("utf-8")
            ).hexdigest(),
            "ac66e974f76810fec6387e9d46dd30ca86b933d0b9dcb08fa21ab3e3f8c23924",
        )
        result = evaluate()
        self.assertTrue(result["accepted"])
        self.assertEqual(result["calls"], 28)
        self.assertEqual(result["tokens"], {"prompt_eval_count": 0, "eval_count": 0})

    def test_evaluator_continues_after_non_value_error(self):
        calls = []

        def route(value):
            calls.append(value)
            if len(calls) == 1:
                raise RuntimeError("synthetic route failure")
            return {"status": "needs_information", "blocked": None}

        result = evaluate(route=route)
        self.assertEqual(len(result["rows"]), 24)
        self.assertEqual(len(calls), 28)
        self.assertEqual(result["rows"][0]["error"], "RuntimeError: synthetic route failure")
        self.assertEqual(set(result["guards"].values()), {"accepted"})


if __name__ == "__main__":
    unittest.main()
