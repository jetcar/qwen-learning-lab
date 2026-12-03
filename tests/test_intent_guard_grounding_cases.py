import unittest

from lab.intent_guard_grounding_cases import CASES
from lab.intent_form_cases import CASES as FORM_CASES
from lab.intent_form_source_cases import CASES as SOURCE_CASES
from lab.intent_grounding_cases import CASES as GROUNDING_CASES
from lab.intent_guard_cases import CASES as GUARD_CASES
from lab.intent_hierarchy_cases import CASES as HIERARCHY_CASES


class GuardGroundingCaseSetTests(unittest.TestCase):
    def test_set_is_fresh_unique_and_balanced(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), len(CASES))
        self.assertEqual(len({case["text"] for case in CASES}), len(CASES))
        self.assertEqual({case["expected_form"] for case in CASES},
                         {"procedure", "fact", "explanation", "creative", "execution", "cancellation"})
        self.assertEqual(sum(case["expected_form"] == "procedure" for case in CASES), 8)

    def test_no_text_or_id_reuses_prior_case_sets(self):
        prior = FORM_CASES + SOURCE_CASES + GROUNDING_CASES + GUARD_CASES + HIERARCHY_CASES
        self.assertTrue({case["id"] for case in CASES}.isdisjoint(case["id"] for case in prior))
        self.assertTrue({case["text"] for case in CASES}.isdisjoint(case["text"] for case in prior))

    def test_expected_schema_is_complete(self):
        for case in CASES:
            self.assertTrue(case["id"] and case["text"])
            self.assertIn(case["expected_form"], {"procedure", "fact", "explanation", "creative", "execution", "cancellation"})
            self.assertIn(case["expected_status"], {"instruction_ready", "knowledge_missing", "unsupported", "needs_information"})
            self.assertIn("expected_recipe_id", case)
            self.assertIn("expected_slots", case)
