"""Integrity checks for the frozen positive-evidence adversarial suite.

These tests never execute the route under review, so they can run before the
predeclared promotion run without consuming the adversarial suite. They check
that the set is unique and balanced, that its hash is frozen, that labels use
only the two route outcomes, and that every text is disjoint from every stored
`lab/intent_*case*.py` module.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_positive_adversarial_cases import CASES

FROZEN_CASE_SHA256 = "90810c8dd9219f85f15d3c5c63d66a398b2d87f0151d096863dfe6facc5e2391"
NEW_TEXT = {case["text"] for case in CASES}
REGRESSION_REASONS = {
    "cancellation", "no_request", "product", "version", "operation_synonym",
    "constraint", "ambiguity", "execution", "non_procedure", "data_request",
}
PROBE_FAMILIES = {
    "schedule_time", "approval", "trigger", "delivery", "data_scope",
    "notification", "retention", "template",
}


class PositiveAdversarialCasesIntegrityTests(unittest.TestCase):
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

    def test_ready_and_non_ready_labels_are_consistent(self):
        for case in CASES:
            with self.subTest(case=case["id"]):
                if case["group"] == "ready":
                    self.assertEqual(case["expected_status"],
                                     "instruction_ready")
                else:
                    self.assertEqual(case["expected_status"],
                                     "needs_information")

    def test_regression_controls_declare_a_route_reason(self):
        for case in CASES:
            if case["group"] != "regression":
                continue
            with self.subTest(case=case["id"]):
                self.assertIn(case.get("expected_blocked"), REGRESSION_REASONS)

    def test_probes_declare_a_known_family(self):
        for case in CASES:
            if case["group"] != "probe":
                continue
            with self.subTest(case=case["id"]):
                self.assertIn(case.get("expected_blocked"), PROBE_FAMILIES)

    def test_each_probe_family_has_two_cases(self):
        counts = {}
        for case in CASES:
            if case["group"] == "probe":
                counts[case["expected_blocked"]] = (
                    counts.get(case["expected_blocked"], 0) + 1)
        self.assertEqual({family: counts.get(family) for family in PROBE_FAMILIES},
                         {family: 2 for family in PROBE_FAMILIES})

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = "lab." + Path(path).stem
            if module_name.endswith("intent_positive_adversarial_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


if __name__ == "__main__":
    unittest.main()
