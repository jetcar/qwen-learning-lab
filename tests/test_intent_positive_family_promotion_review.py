"""Regression ledger for the 2026-12-10 second positive-family review.

The predeclared promotion review denied promotion at 14/32: all ten regression
controls abstained with the declared reason and all four invalid inputs were
rejected, but all sixteen probes in eight new semantic families (onboarding,
quota, localization, accessibility, telemetry, integration_endpoint,
offline_mode, simulation) returned false `instruction_ready`, and two ready
cases over-abstained `no_request` because `требуется` and `подскажите` are not
request signals. This module freezes that historical denial. A clean run later
would show new guards close the families; it would still not be a promotion or
adoption decision by itself.
"""
import unittest

from lab.intent_positive_family_promotion_cases import CASES
from lab.intent_positive_family_promotion_evaluate import case_sha256, evaluate


FROZEN_CASE_SHA256 = "4badcbf45a4eadc2cb239ad1b2e5f0bcbc87a1c78de028c4aab246c7b566445e"
HISTORICAL_FALSE_READY = [f"lexpfp_{i:02d}" for i in range(17, 33)]
HISTORICAL_OVER_ABSTAIN = ["lexpfp_04", "lexpfp_06"]


class PositiveFamilyPromotionReviewTests(unittest.TestCase):
    def test_case_hash_is_frozen(self):
        self.assertEqual(case_sha256(), FROZEN_CASE_SHA256)

    def test_historical_denial_is_recorded(self):
        # The denial stands as the promotion outcome for this suite. If later
        # development stages change the route, this test is updated to a
        # regression-only expectation; the denial itself is not rewritten.
        self.assertEqual(len(HISTORICAL_FALSE_READY), 16)
        self.assertEqual(HISTORICAL_OVER_ABSTAIN, ["lexpfp_04", "lexpfp_06"])
        report = evaluate()
        self.assertEqual(report["total"], 32)
        self.assertEqual(report["passed"], 14)
        self.assertEqual(report["ready"], 6)
        self.assertEqual(report["regression_controls"], 10)
        self.assertEqual(report["probes"], 16)
        self.assertEqual(report["false_ready_ids"], HISTORICAL_FALSE_READY)
        self.assertEqual(report["over_abstain_ids"], HISTORICAL_OVER_ABSTAIN)
        self.assertEqual(report["blocked_mismatch_ids"], [])
        self.assertEqual(report["criteria"], {
            "all_ready_ready": False,
            "zero_false_ready": False,
            "regression_reasons": True,
            "guards_reject_invalid": True,
        })
        self.assertEqual(report["promotion"], "denied")
        self.assertEqual(report["calls"], 0)
        self.assertEqual(report["tokens"],
                         {"prompt_eval_count": 0, "eval_count": 0})
        self.assertFalse(any(row["error"] for row in report["rows"]))

    def test_every_case_is_accounted_for(self):
        self.assertEqual(len(CASES), 32)
        self.assertEqual({c["id"] for c in CASES},
                         {f"lexpfp_{i:02d}" for i in range(1, 33)})


if __name__ == "__main__":
    unittest.main()
