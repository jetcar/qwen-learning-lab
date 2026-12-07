import glob
import importlib
import unittest
from lab.intent_catalog_gate_heldout_cases import CASES

NEW_TEXT = {case['text'] for case in CASES}

class CatalogGateHeldoutCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({c['id'] for c in CASES}), 16)
        self.assertEqual(len({c['text'] for c in CASES}), 16)
        self.assertIn('instruction_ready', {c['expected_status'] for c in CASES})
        self.assertIn('needs_information', {c['expected_status'] for c in CASES})

    def test_texts_are_disjoint_from_existing_sets(self):
        for path in glob.glob('lab/intent_*case*.py'):
            module_name = path[:-3].replace('/', '.').replace('\\', '.')
            if module_name.endswith('intent_catalog_gate_heldout_cases'):
                continue
            module = importlib.import_module(module_name)
            texts = {c['text'] for c in getattr(module, 'CASES', [])
                     if isinstance(c, dict) and 'text' in c}
            overlap = texts & NEW_TEXT
            self.assertEqual(overlap, set(), f'{module_name} overlaps: {overlap}')
