"""Integrity and development verification for the second-family vetoes.

The integrity tests never execute the route. The verification tests are
development contracts for the 2026-12-10 second-family stage, not heldout
evaluation data. Every earlier lexical set is a regression ledger: stored probes
must keep abstaining, existing gated reasons must survive, and the known
over-abstain list must not grow.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_lexical_gated_cases import CASES as GATED_CASES
from lab.intent_lexical_positive_family_veto_dev_cases import CASES
from lab.intent_lexical_route import route_lexical_positive

FROZEN_CASE_SHA256 = "aa242f4563a6374a5f9b6ce4a5c89b0be19d8e11f02aa94c34bedbeb792a0e17"
NEW_TEXT = {case["text"] for case in CASES}
FAMILIES = {
    "onboarding", "quota", "localization", "accessibility",
    "telemetry", "integration_endpoint", "offline_mode", "simulation",
}
REGRESSION_REASONS = {"cancellation", "product", "version", "constraint"}
KNOWN_OVER_ABSTAIN = {
    "lexical_gated_cases:lexg_02", "lexical_gated_cases:lexg_05",
    "lexical_gated_heldout_cases:lexgh_02",
    "lexical_gated_heldout_cases:lexgh_04",
    "lexical_gated_replication_cases:lexgr_01",
    "lexical_guarded_cases:lexgd_05",
    "lexical_guarded_promotion_cases:lexgp_04",
    "lexical_guarded_replication_cases:lexgrd_02",
    "lexical_guarded_wave3_promotion_cases:lexpw3_03",
    "lexical_heldout_cases:lexh_03", "lexical_heldout_cases:lexh_04",
    "lexical_promotion_cases:lexpr_02", "lexical_promotion_cases:lexpr_03",
}


def _stored_lexical_cases():
    for path in glob.glob("lab/intent_*lexical*case*.py"):
        module_name = "lab." + Path(path).stem
        if module_name.endswith("intent_lexical_positive_family_veto_dev_cases"):
            continue
        module = importlib.import_module(module_name)
        for case in getattr(module, "CASES", []):
            if (isinstance(case, dict) and "text" in case
                    and "expected_status" in case):
                yield Path(path).stem.replace("intent_", ""), case


class FamilyVetoCasesIntegrityTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 26)
        self.assertEqual(len({c["id"] for c in CASES}), 26)
        self.assertEqual(len({c["text"] for c in CASES}), 26)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 6)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 16)
        self.assertEqual(sum(c["group"] == "regression" for c in CASES), 4)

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
                    self.assertIn(case.get("expected_blocked"),
                                  FAMILIES | REGRESSION_REASONS)

    def test_each_new_family_has_two_probes(self):
        counts = {}
        for case in CASES:
            if case["group"] == "probe":
                counts[case["expected_blocked"]] = (
                    counts.get(case["expected_blocked"], 0) + 1)
        self.assertEqual({family: counts.get(family) for family in FAMILIES},
                         {family: 2 for family in FAMILIES})

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = "lab." + Path(path).stem
            if module_name.endswith("intent_lexical_positive_family_veto_dev_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


class FamilyVetoVerificationTests(unittest.TestCase):
    def test_ready_cases_stay_ready(self):
        for case in CASES:
            if case["expected_status"] != "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(route_lexical_positive(case["text"])["status"],
                                 "instruction_ready")

    def test_non_ready_cases_abstain_with_declared_reason(self):
        for case in CASES:
            if case["expected_status"] != "needs_information":
                continue
            with self.subTest(case=case["id"]):
                result = route_lexical_positive(case["text"])
                self.assertEqual(result["status"], "needs_information")
                self.assertEqual(result.get("blocked"), case["expected_blocked"])

    def test_zero_false_ready(self):
        for case in CASES:
            if case["expected_status"] == "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertNotEqual(route_lexical_positive(case["text"])["status"],
                                    "instruction_ready")

    def test_existing_gated_probe_reasons_are_preserved(self):
        for case in GATED_CASES:
            if "expected_blocked" not in case:
                continue
            with self.subTest(case=case["id"]):
                result = route_lexical_positive(case["text"])
                self.assertEqual(result["status"], "needs_information")
                self.assertEqual(result.get("blocked"), case["expected_blocked"])

    def test_stored_lexical_probes_never_become_ready(self):
        for module, case in _stored_lexical_cases():
            if case["expected_status"] != "needs_information":
                continue
            with self.subTest(module=module, case=case["id"]):
                self.assertNotEqual(
                    route_lexical_positive(case["text"])["status"],
                    "instruction_ready")

    def test_stored_ready_over_abstention_does_not_grow(self):
        misses = set()
        for module, case in _stored_lexical_cases():
            if case["expected_status"] != "instruction_ready":
                continue
            if route_lexical_positive(case["text"])["status"] != "instruction_ready":
                misses.add(f"{module}:{case['id']}")
        self.assertEqual(misses, KNOWN_OVER_ABSTAIN)

    def test_invalid_inputs_are_rejected(self):
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_positive(value)


if __name__ == "__main__":
    unittest.main()
