"""Integrity checks for the frozen wave-3 guarded-lexical promotion suite.

These tests never execute the route under review, so they can run before the
predeclared promotion evaluation without consuming the suite.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_lexical_guarded_wave3_promotion_cases import CASES

FROZEN_CASE_SHA256 = "c6f737c51a0a1230f03ff174d1e86fa3f130bbb9a871f4ca6736d0b36613a845"
NEW_TEXT = {case["text"] for case in CASES}
DECLARED_REASONS = {
    "cancellation", "no_request", "product", "version", "operation_synonym",
    "constraint", "ambiguity", "execution", "non_procedure",
    "confirmation", "follow_up", "eligibility", "translation", "doc_edit",
    "migration", "meta_verification", "support", "ownership", "frequency",
    "audit", "rollback", "reinstall", "preview", "dependency",
}


class GuardedLexicalWave3PromotionCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 30)
        self.assertEqual(len({c["id"] for c in CASES}), 30)
        self.assertEqual(len({c["text"] for c in CASES}), 30)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 5)
        self.assertEqual(sum(c["group"] == "regression" for c in CASES), 10)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 15)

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

    def test_probe_classes_are_new(self):
        # Each probe must name a structural family absent from the two route
        # ledgers exercised by the wave-2 guards.
        old_families = {
            "cancellation", "no_request", "product", "version",
            "operation_synonym", "ambiguity", "non_procedure", "yes_no",
            "state_fact", "explanation", "definition", "constraint",
            "data_request", "output_location", "opposite_operation",
            "troubleshooting", "comparison", "format_schedule", "rights",
            "documentation", "narrative", "enumeration", "creative",
            "execution",
        }
        probes = {c["expected_blocked"] for c in CASES if c["group"] == "probe"}
        self.assertEqual(len(probes), 15)
        self.assertEqual(probes & old_families, set())

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = "lab." + Path(path).stem
            if module_name.endswith("intent_lexical_guarded_wave3_promotion_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


if __name__ == "__main__":
    unittest.main()
