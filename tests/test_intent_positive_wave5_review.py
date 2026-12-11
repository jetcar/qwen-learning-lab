"""Regression ledger for the 2026-12-11 fifth positive promotion review.

The predeclared promotion review denied promotion at 16/32: all six ready cases
stayed `instruction_ready`, all ten regression controls abstained with the
declared reason, and all four invalid inputs were rejected, but all sixteen
probes in eight new semantic families (watermark, compression, sorting,
grouping, pagination, barcode, numbering, rounding) returned false
`instruction_ready`. This module freezes that observed result as a ledger for a
later repair; it is not a promotion or adoption claim.
"""
import unittest

from lab.intent_positive_wave5_cases import CASES
from lab.intent_positive_wave5_evaluate import case_sha256, evaluate


FROZEN_CASE_SHA256 = "0b3934281ddac64d94707d851d365f98b771ca0dbd57719c1e828e701f7337d8"
OBSERVED_FALSE_READY = [f"lexw5p_{i:02d}" for i in range(17, 33)]


class PositiveWave5PromotionReviewTests(unittest.TestCase):
    def test_historical_denial_is_frozen(self):
        report = evaluate()
        self.assertEqual(report["case_sha256"], FROZEN_CASE_SHA256)
        self.assertEqual(report["total"], 32)
        self.assertEqual(report["ready"], 6)
        self.assertEqual(report["regression"], 10)
        self.assertEqual(report["probes"], 16)
        self.assertEqual(report["passed"], 16)
        self.assertEqual(report["over_abstain_ids"], [])
        self.assertEqual(report["regression_reason_mismatch_ids"], [])
        self.assertEqual(report["false_ready_ids"], OBSERVED_FALSE_READY)
        self.assertEqual(report["criteria"], {
            "all_ready_ready": True,
            "zero_false_ready": False,
            "regression_reasons": True,
            "guards_reject_invalid": True,
        })
        self.assertFalse(report["accepted"])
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
                         {f"lexw5p_{i:02d}" for i in range(1, 33)})


if __name__ == "__main__":
    unittest.main()
