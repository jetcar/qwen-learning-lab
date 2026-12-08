"""Integrity and development verification for the second-wave structural guards.

The integrity tests never execute the route, so they can run before the frozen
set is verified. The verification tests are development contracts, not heldout
evaluation data.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_lexical_gated_cases import CASES as GATED_CASES
from lab.intent_lexical_guarded_structural_cases import CASES
from lab.intent_lexical_route import route_lexical_gated, route_lexical_guarded

FROZEN_CASE_SHA256 = "84a14f23e465c2f0989a9b0a09a9cef46b43ff66f87298f984fe591437b6e057"
NEW_TEXT = {case["text"] for case in CASES}
DECLARED_REASONS = {
    "opposite_operation", "troubleshooting", "output_location", "narrative",
    "documentation", "enumeration", "data_request", "comparison",
    "format_schedule", "yes_no", "rights", "cancellation",
}


class StructuralCasesIntegrityTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 28)
        self.assertEqual(len({c["id"] for c in CASES}), 28)
        self.assertEqual(len({c["text"] for c in CASES}), 28)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 6)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 22)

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
            if module_name.endswith("intent_lexical_guarded_structural_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


class StructuralGuardsVerificationTests(unittest.TestCase):
    def test_ready_cases_stay_ready(self):
        for case in CASES:
            if case["expected_status"] != "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(route_lexical_guarded(case["text"])["status"],
                                 "instruction_ready")

    def test_probes_abstain_with_declared_reason(self):
        for case in CASES:
            if case["expected_status"] != "needs_information":
                continue
            with self.subTest(case=case["id"]):
                result = route_lexical_guarded(case["text"])
                self.assertEqual(result["status"], "needs_information")
                self.assertEqual(result.get("blocked"), case["expected_blocked"])

    def test_zero_false_ready(self):
        for case in CASES:
            if case["expected_status"] == "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertNotEqual(route_lexical_guarded(case["text"])["status"],
                                    "instruction_ready")

    def test_imperative_cancellation_precedes_request_gate(self):
        for text in ("Отмените включение экспорта в ExampleApp 2.",
                     "Отменить запрос на экспорт в ExampleApp 1."):
            with self.subTest(text=text):
                self.assertEqual(route_lexical_gated(text).get("blocked"),
                                 "cancellation")

    def test_existing_gated_contracts_are_preserved(self):
        for case in GATED_CASES:
            with self.subTest(case=case["id"]):
                result = route_lexical_guarded(case["text"])
                self.assertEqual(result["status"], case["expected_status"])
                if "expected_blocked" in case:
                    self.assertEqual(result.get("blocked"),
                                     case["expected_blocked"])

    def test_invalid_inputs_are_rejected(self):
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_guarded(value)


if __name__ == "__main__":
    unittest.main()
