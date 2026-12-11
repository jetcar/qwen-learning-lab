"""Regression ledger for the 2026-12-11 fourth positive promotion review.

The predeclared promotion review denied promotion at 16/32: all six ready cases
stayed `instruction_ready`, all ten regression controls abstained with the
declared reason, and all four invalid inputs were rejected, but all sixteen
probes in eight new semantic families (printing, signature, encryption,
filtering, deduplication, backup, timezone, currency) returned false
`instruction_ready`. The historical denial stands; a clean future run would be a
regression observation, not a promotion or adoption decision.
"""
import unittest

from lab.intent_positive_wave4_cases import CASES
from lab.intent_positive_wave4_evaluate import case_sha256, evaluate


FROZEN_CASE_SHA256 = "ee2bdb9c575cd08258ed9801fa37b136bc6947d3a34c0518b4146900c5248df2"
HISTORICAL_FALSE_READY = [f"lexw4_{i:02d}" for i in range(17, 33)]


class PositiveWave4ReviewTests(unittest.TestCase):
    def test_case_hash_is_frozen(self):
        self.assertEqual(case_sha256(), FROZEN_CASE_SHA256)

    def test_historical_denial_is_frozen(self):
        self.assertEqual(len(HISTORICAL_FALSE_READY), 16)
        report = evaluate()
        self.assertEqual(report["total"], 32)
        self.assertEqual(report["passed"], 16)
        self.assertEqual(report["ready"], 6)
        self.assertEqual(report["regression"], 10)
        self.assertEqual(report["probes"], 16)
        self.assertEqual(report["false_ready_ids"], HISTORICAL_FALSE_READY)
        self.assertEqual(report["over_abstain_ids"], [])
        self.assertEqual(report["regression_reason_mismatch_ids"], [])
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

    def test_every_case_is_accounted_for(self):
        self.assertEqual(len(CASES), 32)
        self.assertEqual({c["id"] for c in CASES},
                         {f"lexw4_{i:02d}" for i in range(1, 33)})


if __name__ == "__main__":
    unittest.main()
