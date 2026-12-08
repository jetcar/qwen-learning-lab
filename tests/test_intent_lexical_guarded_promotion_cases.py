"""Integrity checks for the frozen guarded-lexical promotion suite.

These tests never execute the route under evaluation, so they can run before the
predeclared review without consuming the suite.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_lexical_guarded_promotion_cases import CASES

FROZEN_CASE_SHA256 = "18de34ccabebbba2e93d9d0c5b4ed54b7a2f24938638e4053ec1bef8ac1d2d65"
NEW_TEXT = {case["text"] for case in CASES}


class GuardedLexicalPromotionCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 35)
        self.assertEqual(len({c["id"] for c in CASES}), 35)
        self.assertEqual(len({c["text"] for c in CASES}), 35)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 6)
        self.assertEqual(sum(c["group"] == "regression" for c in CASES), 12)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 17)

    def test_case_hash_is_frozen(self):
        payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False)
        self.assertEqual(hashlib.sha256(payload.encode()).hexdigest(),
                         FROZEN_CASE_SHA256)

    def test_labels_use_only_route_outcomes(self):
        self.assertLessEqual({c["expected_status"] for c in CASES},
                             {"instruction_ready", "needs_information"})

    def test_regression_controls_declare_a_block_reason(self):
        for case in CASES:
            if case["group"] != "regression":
                continue
            with self.subTest(case=case["id"]):
                self.assertTrue(case.get("expected_blocked"))

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = "lab." + Path(path).stem
            if module_name.endswith("intent_lexical_guarded_promotion_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


if __name__ == "__main__":
    unittest.main()
