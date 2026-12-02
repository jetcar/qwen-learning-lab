import unittest

from lab.intent_grounding_cases import CASES
from lab.intent_form_cases import CASES as QUOTED_CASES
from lab.intent_form_source_cases import CASES as SOURCE_CASES
from lab.intent_hierarchy_cases import CASES as HIERARCHY_CASES


class GroundingCaseTests(unittest.TestCase):
    def test_fresh_set_is_complete_and_disjoint(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), 16)
        self.assertEqual(len({case["text"] for case in CASES}), 16)
        old = {case["text"] for case in QUOTED_CASES + SOURCE_CASES + HIERARCHY_CASES}
        self.assertFalse(old & {case["text"] for case in CASES})

    def test_labels_have_explicit_slots_and_forms(self):
        forms = {case["expected_form"] for case in CASES}
        self.assertEqual(forms, {"procedure", "fact", "explanation", "creative", "execution", "cancellation"})
        for case in CASES:
            self.assertEqual(set(case["expected_slots"]) <= {"product", "version", "operation"}, True)
            self.assertIn(case["expected_status"], {"instruction_ready", "knowledge_missing", "needs_information", "unsupported"})
