import unittest

from lab.intent_form_cases import CASES as FORM_CASES
from lab.intent_form_source_cases import CASES as SOURCE_CASES
from lab.intent_grounding_cases import CASES as GROUNDING_CASES
from lab.intent_guard_cases import CASES as GUARD_CASES
from lab.intent_guard_grounding_cases import CASES as PAIRED_CASES
from lab.intent_hierarchy_cases import CASES as HIERARCHY_CASES
from lab.intent_operation_cases import CASES as OPERATION_CASES
from lab.intent_prerouter_cases import CASES as PREROUTER_CASES
from lab.intent_slot_hint_cases import CASES
from lab.intent_slot_hint_replication_cases import CASES as REPLICATION_CASES
from lab.intent_slot_hints import extract_slot_hints


class SlotHintTests(unittest.TestCase):
    def test_preextracts_literal_catalog_slots(self):
        result = extract_slot_hints("Порядок экспортирования в ExampleApp версии 2")
        self.assertEqual(result, {"product": "ExampleApp", "version": "2", "operation": "экспорт"})

    def test_missing_slots_remain_absent(self):
        self.assertEqual(extract_slot_hints("Как выполнить экспорт?"), {"operation": "экспорт"})

    def test_fresh_set_is_unique_balanced_and_disjoint(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), 16)
        self.assertEqual(len({case["text"] for case in CASES}), 16)
        self.assertEqual(sum(case["expected_form"] == "procedure" for case in CASES), 8)
        prior = (FORM_CASES + SOURCE_CASES + GROUNDING_CASES + GUARD_CASES +
                 PAIRED_CASES + HIERARCHY_CASES + OPERATION_CASES + PREROUTER_CASES)
        self.assertTrue({case["id"] for case in CASES}.isdisjoint(case["id"] for case in prior))
        self.assertTrue({case["text"] for case in CASES}.isdisjoint(case["text"] for case in prior))

    def test_replication_set_is_fresh_and_balanced(self):
        self.assertEqual(len(REPLICATION_CASES), 16)
        self.assertEqual(len({case["id"] for case in REPLICATION_CASES}), 16)
        self.assertEqual(len({case["text"] for case in REPLICATION_CASES}), 16)
        self.assertEqual(sum(case["expected_form"] == "procedure" for case in REPLICATION_CASES), 8)
        prior = (FORM_CASES + SOURCE_CASES + GROUNDING_CASES + GUARD_CASES +
                 PAIRED_CASES + HIERARCHY_CASES + OPERATION_CASES + PREROUTER_CASES + CASES)
        self.assertTrue({case["id"] for case in REPLICATION_CASES}.isdisjoint(case["id"] for case in prior))
        self.assertTrue({case["text"] for case in REPLICATION_CASES}.isdisjoint(case["text"] for case in prior))
