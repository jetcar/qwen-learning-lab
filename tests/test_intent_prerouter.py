import unittest

from lab.intent_form_cases import CASES as FORM_CASES
from lab.intent_form_source_cases import CASES as SOURCE_CASES
from lab.intent_grounding_cases import CASES as GROUNDING_CASES
from lab.intent_guard_cases import CASES as GUARD_CASES
from lab.intent_guard_grounding_cases import CASES as PAIRED_CASES
from lab.intent_hierarchy_cases import CASES as HIERARCHY_CASES
from lab.intent_operation_cases import CASES as OPERATION_CASES
from lab.intent_prerouter import pre_route_form
from lab.intent_prerouter_cases import CASES


class PreRouterTests(unittest.TestCase):
    def test_explicit_procedures_are_pre_routed(self):
        for case in CASES[:8]:
            self.assertEqual(pre_route_form(case["text"]), "procedure", case["id"])

    def test_nonprocedures_are_left_for_model(self):
        for case in CASES[8:]:
            self.assertIsNone(pre_route_form(case["text"]), case["id"])

    def test_fresh_set_is_unique_balanced_and_disjoint(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), 16)
        self.assertEqual(len({case["text"] for case in CASES}), 16)
        self.assertEqual(sum(case["expected_form"] == "procedure" for case in CASES), 8)
        prior = (FORM_CASES + SOURCE_CASES + GROUNDING_CASES + GUARD_CASES +
                 PAIRED_CASES + HIERARCHY_CASES + OPERATION_CASES)
        self.assertTrue({case["id"] for case in CASES}.isdisjoint(case["id"] for case in prior))
        self.assertTrue({case["text"] for case in CASES}.isdisjoint(case["text"] for case in prior))
