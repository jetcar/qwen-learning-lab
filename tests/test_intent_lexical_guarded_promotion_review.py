"""Regression tests for the frozen guarded-lexical promotion suite.

The suite is synthetic coordinator data, not heldout evaluation data. It was
authored for the 2026-12-08 promotion review, which denied promotion at 18/35.
After the second-wave structural guards it is used only as a regression ledger:
this module records that the previously known false-ready gaps stay closed. It is
not a promotion or adoption decision.
"""
import unittest

from lab.intent_lexical_guarded_promotion_cases import CASES
from lab.intent_lexical_guarded_promotion_review import case_sha256, evaluate
from lab.intent_lexical_route import route_lexical_guarded

FROZEN_CASE_SHA256 = "18de34ccabebbba2e93d9d0c5b4ed54b7a2f24938638e4053ec1bef8ac1d2d65"
HISTORICAL_FALSE_READY = [
    "lexgp_19", "lexgp_20", "lexgp_21", "lexgp_22", "lexgp_23",
    "lexgp_24", "lexgp_25", "lexgp_26", "lexgp_27", "lexgp_28",
    "lexgp_29", "lexgp_30", "lexgp_31", "lexgp_32", "lexgp_33",
    "lexgp_34", "lexgp_35",
]


class GuardedLexicalPromotionReviewTests(unittest.TestCase):
    def test_case_hash_is_frozen(self):
        self.assertEqual(case_sha256(), FROZEN_CASE_SHA256)

    def test_ready_cases_stay_ready(self):
        for case in CASES:
            if case["expected_status"] != "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(route_lexical_guarded(case["text"])["status"],
                                 "instruction_ready")

    def test_regression_controls_abstain(self):
        for case in CASES:
            if case["group"] != "regression":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(
                    route_lexical_guarded(case["text"])["status"],
                    "needs_information")

    def test_invalid_inputs_are_rejected(self):
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_guarded(value)

    def test_frozen_suite_is_a_clean_regression_ledger(self):
        # The historical review result was 18/35 with these false-ready IDs.
        # The suite is now regression-only; a clean run shows the gaps stay
        # closed and is not by itself a promotion or adoption decision.
        self.assertEqual(len(HISTORICAL_FALSE_READY), 17)
        report = evaluate()
        self.assertEqual(report["total"], 35)
        self.assertEqual(report["passed"], 35)
        self.assertEqual(report["ready"], 6)
        self.assertEqual(report["regression_controls"], 12)
        self.assertEqual(report["probes"], 17)
        self.assertEqual(report["false_ready_ids"], [])
        self.assertEqual(report["over_abstain_ids"], [])
        self.assertEqual(report["blocked_mismatch_ids"], [])
        self.assertEqual(report["criteria"], {
            "all_ready_ready": True,
            "zero_false_ready": True,
            "regression_reasons": True,
            "guards_reject_invalid": True,
        })
        self.assertEqual(report["calls"], 0)
        self.assertEqual(report["tokens"],
                         {"prompt_eval_count": 0, "eval_count": 0})
        self.assertFalse(any(row["error"] for row in report["rows"]))


if __name__ == "__main__":
    unittest.main()
