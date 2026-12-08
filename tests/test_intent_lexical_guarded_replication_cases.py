"""Integrity checks for the frozen second guarded-lexical heldout set.

These tests never execute the route under evaluation, so they can run before
the predeclared evaluation without consuming the heldout set.
"""
import glob
import importlib
import unittest

from lab.intent_lexical_guarded_replication_cases import CASES

NEW_TEXT = {case["text"] for case in CASES}


class GuardedLexicalReplicationCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 23)
        self.assertEqual(len({c["id"] for c in CASES}), 23)
        self.assertEqual(len({c["text"] for c in CASES}), 23)
        self.assertEqual(sum(c["group"] == "ready" for c in CASES), 5)
        self.assertEqual(sum(c["group"] == "probe" for c in CASES), 18)

    def test_labels_use_only_route_outcomes(self):
        self.assertLessEqual({c["expected_status"] for c in CASES},
                             {"instruction_ready", "needs_information"})

    def test_must_abstain_cases_declare_a_block_reason(self):
        for case in CASES:
            if case["expected_status"] == "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertTrue(case.get("expected_blocked"))

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob("lab/intent_*case*.py"):
            module_name = path[:-3].replace("/", ".").replace("\\", ".")
            if module_name.endswith("intent_lexical_guarded_replication_cases"):
                continue
            module = importlib.import_module(module_name)
            texts = {c["text"] for c in getattr(module, "CASES", [])
                     if isinstance(c, dict) and "text" in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f"{module_name} overlaps: {overlap}")


if __name__ == "__main__":
    unittest.main()
