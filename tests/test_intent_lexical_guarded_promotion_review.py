"""Promotion-review tests for the structural-guarded lexical boundary.

The review suite is synthetic coordinator data, not heldout evaluation data.
These tests freeze its composition and record the open findings of the
2026-12-08 promotion review. The false-ready ledger documents known gaps; it is
not an approval of them.
"""
import unittest

from lab.intent_lexical_guarded_promotion_cases import CASES
from lab.intent_lexical_guarded_promotion_review import case_sha256, evaluate
from lab.intent_lexical_route import route_lexical_guarded

FROZEN_CASE_SHA256 = "18de34ccabebbba2e93d9d0c5b4ed54b7a2f24938638e4053ec1bef8ac1d2d65"
KNOWN_FALSE_READY = [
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

    def test_review_records_known_false_ready_gaps(self):
        report = evaluate()
        self.assertEqual(report["total"], 35)
        self.assertEqual(report["passed"], 18)
        self.assertEqual(report["ready"], 6)
        self.assertEqual(report["regression_controls"], 12)
        self.assertEqual(report["probes"], 17)
        self.assertEqual(report["false_ready_ids"], KNOWN_FALSE_READY)
        self.assertEqual(report["over_abstain_ids"], [])
        self.assertEqual(report["blocked_mismatch_ids"], ["lexgp_07"])
        self.assertEqual(report["criteria"], {
            "all_ready_ready": True,
            "zero_false_ready": False,
            "regression_reasons": False,
            "guards_reject_invalid": True,
        })
        self.assertEqual(report["promotion"], "denied")
        self.assertEqual(report["calls"], 0)
        self.assertEqual(report["tokens"],
                         {"prompt_eval_count": 0, "eval_count": 0})
        self.assertFalse(any(row["error"] for row in report["rows"]))


if __name__ == "__main__":
    unittest.main()
