"""Integrity checks for the frozen positive-evidence heldout set.

These tests never execute the route under evaluation, so they can run before the
predeclared evaluation without consuming the heldout set.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_lexical_positive_heldout_cases import CASES

FROZEN_CASE_SHA256 = "01f1202376250a3c00d13ff741c78832595187cd699d3efd01209a7d62f38308"
NEW_TEXT = {case["text"] for case in CASES}
DECLARED_REASONS = {
    "cancellation", "no_request", "product", "version", "operation_synonym",
    "constraint", "ambiguity", "execution", "non_procedure", "yes_no",
    "state_fact", "explanation", "definition", "output_location",
    "opposite_operation", "troubleshooting", "comparison", "documentation",
    "format_schedule", "rights", "enumeration", "narrative",
    "no_positive_evidence",
}


class PositiveHeldoutCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 36)
        self.assertEqual(len({c["id"] for c in CASES}), 36)
        self.assertEqual(len({c["text"] for c in CASES}), 36)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 8)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 28)

    def test_case_hash_is_frozen(self):
        payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False)
        self.assertEqual(hashlib.sha256(payload.encode()).hexdigest(),
                         FROZEN_CASE_SHA256)

    def test_labels_use_only_route_outcomes(self):
        self.assertLessEqual({c["expected_status"] for c in CASES},
                             {"instruction_ready", "needs_information"})

    def test_every_probe_declares_a_known_reason(self):
        for case in CASES:
            if case["group"] == "ready":
                self.assertEqual(case["expected_status"], "instruction_ready")
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(case["expected_status"], "needs_information")
                self.assertIn(case.get("expected_blocked"), DECLARED_REASONS)

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = "lab." + Path(path).stem
            if module_name.endswith("intent_lexical_positive_heldout_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


if __name__ == "__main__":
    unittest.main()
