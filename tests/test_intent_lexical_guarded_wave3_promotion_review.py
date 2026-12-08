"""Regression ledger for the wave-3 guarded-lexical promotion review.

The 2026-12-08 review denied promotion at 15/30: all five ready cases stayed
ready and all ten regression controls abstained with the declared reason, but
all fifteen probes in the new structural families returned false
`instruction_ready`. This module freezes that observed result as a ledger for a
later repair; it is not a promotion or adoption claim.
"""
import unittest

from lab.intent_lexical_guarded_wave3_promotion import evaluate
from lab.intent_lexical_guarded_wave3_promotion_cases import CASES

FROZEN_CASE_SHA256 = "c6f737c51a0a1230f03ff174d1e86fa3f130bbb9a871f4ca6736d0b36613a845"
OBSERVED_FALSE_READY = [
    "lexpw3_16", "lexpw3_17", "lexpw3_18", "lexpw3_19", "lexpw3_20",
    "lexpw3_21", "lexpw3_22", "lexpw3_23", "lexpw3_24", "lexpw3_25",
    "lexpw3_26", "lexpw3_27", "lexpw3_28", "lexpw3_29", "lexpw3_30",
]


class GuardedLexicalWave3PromotionReviewTests(unittest.TestCase):
    def test_historical_denial_is_frozen(self):
        report = evaluate()
        self.assertEqual(report["case_sha256"], FROZEN_CASE_SHA256)
        self.assertEqual(report["total"], 30)
        self.assertEqual(report["ready"], 5)
        self.assertEqual(report["regression_controls"], 10)
        self.assertEqual(report["probes"], 15)
        self.assertEqual(report["passed"], 15)
        self.assertEqual(report["over_abstain_ids"], [])
        self.assertEqual(report["blocked_mismatch_ids"], [])
        self.assertEqual(report["false_ready_ids"], OBSERVED_FALSE_READY)
        self.assertEqual(report["criteria"], {
            "all_ready_ready": True,
            "zero_false_ready": False,
            "regression_reasons": True,
            "guards_reject_invalid": True,
        })
        self.assertEqual(report["promotion"], "denied")
        self.assertEqual(report["calls"], 0)
        self.assertEqual(report["tokens"],
                         {"prompt_eval_count": 0, "eval_count": 0})
        self.assertFalse(any(row["error"] for row in report["rows"]))

    def test_inputs_are_rejected(self):
        from lab.intent_lexical_route import route_lexical_guarded
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_guarded(value)

    def test_every_case_is_accounted_for(self):
        self.assertEqual(len(CASES), 30)
        self.assertEqual({c["id"] for c in CASES},
                         {f"lexpw3_{i:02d}" for i in range(1, 31)})


if __name__ == "__main__":
    unittest.main()
