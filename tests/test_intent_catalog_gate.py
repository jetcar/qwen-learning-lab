import unittest
from lab.intent_catalog_gate import catalog_gate
from lab.intent_catalog_gate_cases import CASES

class CatalogGateTests(unittest.TestCase):
    def test_two_tiers(self):
        for case in CASES:
            with self.subTest(case=case['id']):
                result=catalog_gate(case['text'],case['intent'],case['fields'])
                self.assertEqual(result['status'],case['expected'])
