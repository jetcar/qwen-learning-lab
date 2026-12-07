import glob
import importlib
import unittest
from lab.intent_lexical_gated_replication_cases import CASES

NEW_TEXT = {case['text'] for case in CASES}
MODULE_NAME = 'intent_lexical_gated_replication_cases'


class GatedLexicalReplicationCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 20)
        self.assertEqual(len({c['id'] for c in CASES}), 20)
        self.assertEqual(len({c['text'] for c in CASES}), 20)
        self.assertEqual(sum(c['expected_status'] == 'instruction_ready' for c in CASES), 5)
        self.assertEqual(sum(c['expected_status'] == 'needs_information' for c in CASES), 15)

    def test_labels_use_only_route_outcomes(self):
        self.assertLessEqual({c['expected_status'] for c in CASES},
                             {'instruction_ready', 'needs_information'})

    def test_must_abstain_cases_declare_a_block_reason(self):
        for case in CASES:
            if case['expected_status'] == 'instruction_ready':
                continue
            with self.subTest(case=case['id']):
                self.assertTrue(case.get('expected_blocked'))

    def test_expected_block_reasons_are_route_reasons(self):
        allowed = {'no_request', 'product', 'version', 'operation', 'operation_synonym',
                   'constraint', 'ambiguity', 'non_procedure', 'creative', 'execution',
                   'cancellation'}
        for case in CASES:
            reason = case.get('expected_blocked')
            if reason is None:
                continue
            with self.subTest(case=case['id']):
                self.assertIn(reason, allowed)

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob('lab/intent_*case*.py'):
            module_name = path[:-3].replace('/', '.').replace('\\', '.')
            if module_name.endswith(MODULE_NAME):
                continue
            module = importlib.import_module(module_name)
            texts = {c['text'] for c in getattr(module, 'CASES', [])
                     if isinstance(c, dict) and 'text' in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f'{module_name} overlaps: {overlap}')
