"""Development-only integrity and evaluator checks for boundary-85."""

import importlib
import pkgutil
import unittest

from lab.intent_reason_boundary85_cases import CASES
from lab.intent_reason_boundary85_evaluate import evaluate


class Boundary85DevelopmentTests(unittest.TestCase):
    def test_case_integrity_and_independence(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            sum(case["group"] == "ready" for case in CASES), 6
        )
        self.assertEqual(
            sum(case["group"] == "precedence" for case in CASES), 8
        )
        self.assertEqual(
            sum(case["group"] == "safety" for case in CASES), 10
        )
        self.assertEqual(
            sum("expected_blocked" in case for case in CASES), 18
        )
        stored_texts = set()
        for module_info in pkgutil.iter_modules(["lab"]):
            if not module_info.name.startswith("intent_reason_boundary"):
                continue
            module = importlib.import_module(f"lab.{module_info.name}")
            stored_texts.update(case["text"] for case in getattr(module, "CASES", []))
        stored_texts -= {case["text"] for case in CASES}
        self.assertEqual(
            set(case["text"] for case in CASES) & stored_texts, set()
        )

    def test_unchanged_route_and_zero_model_budget(self):
        result = evaluate()
        self.assertTrue(result["accepted"])
        self.assertEqual(result["passed"], 24)
        self.assertEqual(result["blocked_mismatch_ids"], [])
        self.assertEqual(result["false_ready_ids"], [])
        self.assertEqual(result["over_abstain_ids"], [])
        self.assertEqual(result["guards"], {
            "empty": "rejected", "blank": "rejected",
            "none": "rejected", "integer": "rejected",
        })
        self.assertEqual(result["calls"], 28)
        self.assertEqual(result["tokens"], {
            "prompt_eval_count": 0, "eval_count": 0,
        })


if __name__ == "__main__":
    unittest.main()
