"""Regression ledger for the positive-evidence promotion review.

The 2026-12-08 review denied promotion at 22/32: all six ready cases stayed
ready, all ten regression controls abstained with the declared reason, and four
invalid inputs were rejected, but ten probes in new semantic families returned
false `instruction_ready`. This module freezes that historical denial as a
ledger. After the positive-frame guards it is used only as a regression check:
the previously false-ready families must stay closed. A clean run here is not a
promotion or adoption decision.
"""
import unittest

from lab.intent_lexical_positive_promotion import case_sha256, evaluate
from lab.intent_lexical_positive_promotion_cases import CASES


FROZEN_CASE_SHA256 = "4a3971f3fc5b2e89212c2f23d3059cdcac7f50db07908586df74bc9f9e436add"
HISTORICAL_FALSE_READY = [
    "lexpp_17", "lexpp_18", "lexpp_19", "lexpp_20", "lexpp_24",
    "lexpp_25", "lexpp_26", "lexpp_27", "lexpp_28", "lexpp_29",
]


class PositivePromotionReviewTests(unittest.TestCase):
    def test_case_hash_is_frozen(self):
        self.assertEqual(case_sha256(), FROZEN_CASE_SHA256)

    def test_frozen_suite_is_a_clean_regression_ledger(self):
        # The historical review result was 22/32 with these ten false-ready IDs.
        # The suite is now regression-only; a clean run shows the frame guards
        # close them and is not by itself a promotion or adoption decision.
        self.assertEqual(len(HISTORICAL_FALSE_READY), 10)
        report = evaluate()
        self.assertEqual(report["total"], 32)
        self.assertEqual(report["passed"], 32)
        self.assertEqual(report["ready"], 6)
        self.assertEqual(report["regression_controls"], 10)
        self.assertEqual(report["probes"], 16)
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

    def test_inputs_are_rejected(self):
        from lab.intent_lexical_route import route_lexical_positive
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_positive(value)

    def test_every_case_is_accounted_for(self):
        self.assertEqual(len(CASES), 32)
        self.assertEqual({c["id"] for c in CASES},
                         {f"lexpp_{i:02d}" for i in range(1, 33)})


if __name__ == "__main__":
    unittest.main()
