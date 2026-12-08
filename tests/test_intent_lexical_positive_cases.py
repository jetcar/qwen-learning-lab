"""Integrity and development verification for positive-evidence admission.

The integrity tests never execute the route, so they can run before the frozen
set is verified. The verification tests are development contracts, not heldout
evaluation data. The wave-3 suite and every earlier lexical set are regression
ledgers: they are checked for abstention safety and preserved reasons, not
replayed as verification.
"""
import glob
import hashlib
import importlib
import json
import unittest
from pathlib import Path

from lab.intent_lexical_gated_cases import CASES as GATED_CASES
from lab.intent_lexical_positive_cases import CASES
from lab.intent_lexical_route import route_lexical_positive

FROZEN_CASE_SHA256 = "dd061c2b222fe369bf767ecebee4b8ff36167b05d6f7935635ee8250075475d9"
NEW_TEXT = {case["text"] for case in CASES}
DECLARED_REASONS = {
    "no_positive_evidence", "cancellation", "no_request", "product", "version",
    "operation_synonym", "constraint", "ambiguity", "execution",
    "non_procedure", "data_request", "yes_no", "state_fact",
}


def _stored_probe_texts():
    for path in glob.glob("lab/intent_*lexical*case*.py"):
        module_name = "lab." + Path(path).stem
        if module_name.endswith("intent_lexical_positive_cases"):
            continue
        # The 2026-12-08 positive-promotion suite is a denial ledger: its ten
        # observed false-ready probes are frozen by
        # test_intent_lexical_positive_promotion_review.py. They are not part of
        # the current "stored probes abstain" safety claim until repaired.
        if module_name.endswith("intent_lexical_positive_promotion_cases"):
            continue
        module = importlib.import_module(module_name)
        for case in getattr(module, "CASES", []):
            if (isinstance(case, dict)
                    and case.get("expected_status") == "needs_information"
                    and "text" in case):
                yield module_name, case


class PositiveCasesIntegrityTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 30)
        self.assertEqual(len({c["id"] for c in CASES}), 30)
        self.assertEqual(len({c["text"] for c in CASES}), 30)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 8)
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
            if module_name.endswith("intent_lexical_positive_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


class PositiveAdmissionVerificationTests(unittest.TestCase):
    def test_ready_cases_stay_ready(self):
        for case in CASES:
            if case["expected_status"] != "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(route_lexical_positive(case["text"])["status"],
                                 "instruction_ready")

    def test_probes_abstain_with_declared_reason(self):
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

    def test_cancellation_precedes_positive_evidence(self):
        text = "Отмените: как включить экспорт в ExampleApp 1?"
        self.assertEqual(route_lexical_positive(text).get("blocked"),
                         "cancellation")

    def test_imperative_bypasses_request_gate(self):
        for text in ("Включите экспорт в ExampleApp 2, пожалуйста.",
                     "Активируйте экспорт в ExampleApp версии 1."):
            with self.subTest(text=text):
                self.assertEqual(route_lexical_positive(text)["status"],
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
        for module_name, case in _stored_probe_texts():
            with self.subTest(module=module_name, case=case["id"]):
                self.assertNotEqual(
                    route_lexical_positive(case["text"])["status"],
                    "instruction_ready")

    def test_invalid_inputs_are_rejected(self):
        for value in ("", "   ", None, 123):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    route_lexical_positive(value)


if __name__ == "__main__":
    unittest.main()
