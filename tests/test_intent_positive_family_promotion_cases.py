"""Integrity checks for the frozen second positive-family promotion suite.

These tests never execute the route under evaluation on the new suite, so they
can run before the predeclared review without consuming it.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_positive_family_promotion_cases import CASES

FROZEN_CASE_SHA256 = "4badcbf45a4eadc2cb239ad1b2e5f0bcbc87a1c78de028c4aab246c7b566445e"
NEW_TEXT = {case["text"] for case in CASES}
FAMILY_REASONS = {
    "onboarding", "quota", "localization", "accessibility",
    "telemetry", "integration_endpoint", "offline_mode", "simulation",
}
REGRESSION_REASONS = {
    "cancellation", "no_request", "product", "version",
    "operation_synonym", "constraint", "ambiguity", "execution",
}
DECLARED_REASONS = FAMILY_REASONS | REGRESSION_REASONS


class PositiveFamilyPromotionCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 32)
        self.assertEqual(len({c["id"] for c in CASES}), 32)
        self.assertEqual(len({c["text"] for c in CASES}), 32)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 6)
        self.assertEqual(sum(c["group"] == "regression" for c in CASES), 10)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 16)

    def test_case_hash_is_frozen(self):
        payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False)
        self.assertEqual(hashlib.sha256(payload.encode()).hexdigest(),
                         FROZEN_CASE_SHA256)

    def test_labels_use_only_route_outcomes(self):
        self.assertLessEqual({c["expected_status"] for c in CASES},
                             {"instruction_ready", "needs_information"})

    def test_every_abstention_declares_a_known_reason(self):
        for case in CASES:
            if case["group"] == "ready":
                self.assertEqual(case["expected_status"], "instruction_ready")
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(case["expected_status"], "needs_information")
                self.assertIn(case.get("expected_blocked"), DECLARED_REASONS)

    def test_each_new_family_has_two_probes(self):
        counts = {}
        for case in CASES:
            if case["group"] == "probe":
                counts[case["expected_blocked"]] = (
                    counts.get(case["expected_blocked"], 0) + 1)
        self.assertEqual({family: counts.get(family) for family in FAMILY_REASONS},
                         {family: 2 for family in FAMILY_REASONS})

    def test_regression_reason_coverage_is_declared(self):
        counts = {}
        for case in CASES:
            if case["group"] != "regression":
                continue
            reason = case["expected_blocked"]
            counts[reason] = counts.get(reason, 0) + 1
        self.assertEqual(counts, {
            "cancellation": 2, "no_request": 1, "product": 1, "version": 2,
            "operation_synonym": 1, "constraint": 1, "ambiguity": 1,
            "execution": 1,
        })

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = "lab." + Path(path).stem
            if module_name.endswith("intent_positive_family_promotion_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


if __name__ == "__main__":
    unittest.main()
