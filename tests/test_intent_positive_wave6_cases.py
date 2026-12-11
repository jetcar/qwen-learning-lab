"""Integrity-only checks for the frozen wave-6 heldout.

This module deliberately never imports or executes the route.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_positive_wave6_cases import CASES

FROZEN_CASE_SHA256 = "8a3ce08e32267ff767f21725470b4fe917b216b0f75c48919882cb384bf61ee7"
NEW_TEXT = {case["text"] for case in CASES}
EXPECTED_REASONS = {
    "watermark", "compression", "sorting", "grouping", "pagination",
    "barcode", "numbering", "rounding", "cancellation", "product",
    "version", "constraint", "operation_synonym", "ambiguity", "execution",
    "no_request", "state_fact", "explanation", "data_request",
    "no_positive_evidence", "schedule_time", "approval", "trigger",
    "delivery", "backup",
}


class PositiveWave6IntegrityTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 39)
        self.assertEqual(len({case["id"] for case in CASES}), 39)
        self.assertEqual(len(NEW_TEXT), 39)
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 6)
        self.assertEqual(sum(case["group"] == "probe" for case in CASES), 16)
        self.assertEqual(sum(case["group"] == "regression" for case in CASES), 17)

    def test_case_hash_is_frozen(self):
        self.assertTrue(FROZEN_CASE_SHA256)
        payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False)
        self.assertEqual(hashlib.sha256(payload.encode()).hexdigest(),
                         FROZEN_CASE_SHA256)

    def test_labels_and_reasons(self):
        for case in CASES:
            if case["group"] == "ready":
                self.assertEqual(case["expected_status"], "instruction_ready")
            else:
                self.assertEqual(case["expected_status"], "needs_information")
                self.assertIn(case["expected_blocked"], EXPECTED_REASONS)

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            if Path(path).stem == "intent_positive_wave6_cases":
                continue
            module = importlib.import_module("lab." + Path(path).stem)
            texts = {
                case["text"] for case in getattr(module, "CASES", [])
                if isinstance(case, dict) and "text" in case
            }
            self.assertEqual(texts & NEW_TEXT, set(), path)


if __name__ == "__main__":
    unittest.main()
