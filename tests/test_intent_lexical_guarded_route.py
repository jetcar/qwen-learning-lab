"""Tests for the structural-guarded lexical catalog boundary (development only).

The guarded route only vetoes a would-be `instruction_ready` decision, so the
frozen `route_lexical_gated` ledger and every existing abstention reason are
preserved. The synthetic cases here are coordinator-authored development data,
not heldout evaluation data.
"""
import importlib
import pkgutil
import re
import unittest

import lab
from lab.intent_lexical_gated_cases import CASES as GATED_CASES
from lab.intent_lexical_guarded_cases import CASES
from lab.intent_lexical_route import route_lexical_guarded

STRUCTURAL_REASONS = {
    "version", "yes_no", "state_fact", "explanation",
    "definition", "constraint", "data_request",
}


class StructuralGuardedRouteTests(unittest.TestCase):
    def test_set_composition(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"].casefold() for case in CASES}), 24)
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 6)
        self.assertEqual(sum(case["group"] == "probe" for case in CASES), 18)

    def test_texts_disjoint_from_stored_case_modules(self):
        mine = {case["text"].strip().casefold() for case in CASES}
        for info in pkgutil.iter_modules(lab.__path__):
            if (not re.search(r"intent.*case", info.name)
                    or info.name == "intent_lexical_guarded_cases"):
                continue
            module = importlib.import_module("lab." + info.name)
            for case in getattr(module, "CASES", []) or []:
                text = case.get("text") if isinstance(case, dict) else None
                if text:
                    with self.subTest(module=info.name, case=case.get("id")):
                        self.assertNotIn(text.strip().casefold(), mine)

    def test_ready_cases_stay_ready(self):
        for case in CASES:
            if case["expected_status"] != "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertEqual(route_lexical_guarded(case["text"])["status"],
                                 "instruction_ready")

    def test_probes_abstain_with_structural_reason(self):
        for case in CASES:
            if case["expected_status"] != "needs_information":
                continue
            with self.subTest(case=case["id"]):
                self.assertIn(case["expected_blocked"], STRUCTURAL_REASONS)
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
