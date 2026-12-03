import unittest

from lab.intent_form_cases import CASES as FORM_CASES
from lab.intent_form_source_cases import CASES as SOURCE_CASES
from lab.intent_grounding_cases import CASES as GROUNDING_CASES
from lab.intent_guard_cases import CASES as GUARD_CASES
from lab.intent_guard_grounding_cases import CASES as PAIRED_CASES
from lab.intent_hierarchy_cases import CASES as HIERARCHY_CASES
from lab.intent_operation_cases import CASES
from lab.intent_spans import normalize_operation_evidence


class OperationEvidenceTests(unittest.TestCase):
    def test_inflected_export_is_canonicalized_and_grounded(self):
        intent = {"operation": "экспорта", "ambiguities": [], "evidence": {"operation": "экспорта"}}
        result = normalize_operation_evidence(intent, "Порядок экспорта в ExampleApp")
        self.assertEqual(result["operation"], "экспорт")
        self.assertEqual(result["evidence"]["operation"], "экспорт")

    def test_unapproved_synonym_is_preserved(self):
        intent = {"operation": "выгрузка", "ambiguities": [], "evidence": {"operation": "выгрузка"}}
        result = normalize_operation_evidence(intent, "Порядок выгрузки в ExampleApp")
        self.assertEqual(result["operation"], "выгрузка")

    def test_fresh_set_is_unique_balanced_and_disjoint(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), 16)
        self.assertEqual(len({case["text"] for case in CASES}), 16)
        self.assertEqual(sum(case["expected_form"] == "procedure" for case in CASES), 8)
        prior = FORM_CASES + SOURCE_CASES + GROUNDING_CASES + GUARD_CASES + PAIRED_CASES + HIERARCHY_CASES
        self.assertTrue({case["id"] for case in CASES}.isdisjoint(case["id"] for case in prior))
        self.assertTrue({case["text"] for case in CASES}.isdisjoint(case["text"] for case in prior))
