import hashlib
import json
import unittest

from lab.intent_reason_boundary74_cases import CASES
from lab.intent_reason_boundary74_evaluate import evaluate


class Boundary74DevelopmentTests(unittest.TestCase):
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
            "732b2fd03c8960394c1f894a2f981ac4712e97981489f457622c9861f93be5f8",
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
