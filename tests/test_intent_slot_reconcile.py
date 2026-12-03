import unittest

from lab.intent_form_cases import CASES as FORM_CASES
from lab.intent_form_source_cases import CASES as SOURCE_CASES
from lab.intent_grounding_cases import CASES as GROUNDING_CASES
from lab.intent_guard_cases import CASES as GUARD_CASES
from lab.intent_guard_grounding_cases import CASES as PAIRED_CASES
from lab.intent_hierarchy_cases import CASES as HIERARCHY_CASES
from lab.intent_operation_cases import CASES as OPERATION_CASES
from lab.intent_prerouter_cases import CASES as PREROUTER_CASES
from lab.intent_slot_hint_cases import CASES as HINT_CASES
from lab.intent_slot_hint_replication_cases import CASES as REPLICATION_CASES
from lab.intent_slot_hints import extract_slot_hints
from lab.intent_slot_reconcile import reconcile_slots
from lab.intent_slot_reconcile_cases import CASES


class SlotReconcileTests(unittest.TestCase):
    def test_reconciles_expanded_model_operation_to_literal_hint(self):
        intent = {"kind":"instruction_request", "product":"ExampleApp", "version":"2",
                  "operation":"включение экспорта", "constraints":[], "ambiguities":[],
                  "evidence":{"product":"ExampleApp", "version":"2", "operation":"включение экспорта"}}
        result = reconcile_slots(intent, "Покажи включение экспорта в ExampleApp версии 2",
                                 extract_slot_hints("Покажи включение экспорта в ExampleApp версии 2"))
        self.assertEqual(result["operation"], "экспорт")

    def test_fresh_set_is_unique_balanced_and_disjoint(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), 16)
        self.assertEqual(len({case["text"] for case in CASES}), 16)
        self.assertEqual(sum(case["expected_form"] == "procedure" for case in CASES), 8)
        prior = (FORM_CASES + SOURCE_CASES + GROUNDING_CASES + GUARD_CASES + PAIRED_CASES +
                 HIERARCHY_CASES + OPERATION_CASES + PREROUTER_CASES + HINT_CASES + REPLICATION_CASES)
        self.assertTrue({case["id"] for case in CASES}.isdisjoint(case["id"] for case in prior))
        self.assertTrue({case["text"] for case in CASES}.isdisjoint(case["text"] for case in prior))
