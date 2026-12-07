"""Promotion-review tests for the deterministic lexical catalog boundary.

The review suite is synthetic coordinator data, not heldout evaluation data.
These tests freeze its composition and record the open findings of the
2026-12-07 promotion review. The false-ready ledger documents known gaps; it is
not an approval of them.
"""
import importlib
import pkgutil
import re
import unittest

import lab
from lab.intent_lexical_promotion_cases import CASES
from lab.intent_lexical_promotion_review import case_sha256, evaluate
from lab.intent_lexical_route import route_lexical_gated

FROZEN_CASE_SHA256 = "4eeb57c2b033d74f5e37d30a9a7c30454f66af319954397fd0df6021ae46888d"
KNOWN_FALSE_READY = [
    "lexpr_16", "lexpr_17", "lexpr_18", "lexpr_19", "lexpr_20",
    "lexpr_21", "lexpr_22", "lexpr_23", "lexpr_24", "lexpr_25",
]


class LexicalPromotionReviewTests(unittest.TestCase):
    def test_suite_composition(self):
        self.assertEqual(len(CASES), 25)
        self.assertEqual(len({case["id"] for case in CASES}), 25)
        self.assertEqual(len({case["text"].casefold() for case in CASES}), 25)
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 5)
        self.assertEqual(sum(case["group"] == "regression" for case in CASES), 10)
        self.assertEqual(sum(case["group"] == "probe" for case in CASES), 10)

    def test_case_hash_is_frozen(self):
        self.assertEqual(case_sha256(), FROZEN_CASE_SHA256)

    def test_texts_disjoint_from_stored_case_modules(self):
        mine = {case["text"].strip().casefold() for case in CASES}
        for info in pkgutil.iter_modules(lab.__path__):
            if (not re.search(r"intent.*case", info.name)
                    or info.name == "intent_lexical_promotion_cases"):
                continue
            module = importlib.import_module("lab." + info.name)
            for case in getattr(module, "CASES", []) or []:
                text = case.get("text") if isinstance(case, dict) else None
                if text:
                    with self.subTest(module=info.name, case=case.get("id")):
                        self.assertNotIn(text.strip().casefold(), mine)

    def test_invalid_inputs_are_rejected(self):
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_gated(value)

    def test_ready_cases_stay_ready(self):
        for case in CASES:
            if case["expected_status"] != "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(route_lexical_gated(case["text"])["status"],
                                 "instruction_ready")

    def test_regression_controls_abstain_with_expected_reason(self):
        for case in CASES:
            if case["group"] != "regression":
                continue
            with self.subTest(case=case["id"]):
                result = route_lexical_gated(case["text"])
                self.assertEqual(result["status"], "needs_information")
                self.assertEqual(result.get("blocked"), case["expected_blocked"])

    def test_review_records_known_false_ready_gaps(self):
        report = evaluate()
        self.assertEqual(report["passed"], 15)
        self.assertEqual(report["false_ready_ids"], KNOWN_FALSE_READY)
        self.assertEqual(report["over_abstain_ids"], [])
        self.assertEqual(report["blocked_mismatch_ids"], [])
        self.assertEqual(report["promotion"], "denied")
        self.assertEqual(report["calls"], 0)
        self.assertEqual(report["tokens"],
                         {"prompt_eval_count": 0, "eval_count": 0})
        self.assertFalse(any(row["error"] for row in report["rows"]))


if __name__ == "__main__":
    unittest.main()
