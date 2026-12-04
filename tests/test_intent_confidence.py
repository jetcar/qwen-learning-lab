import unittest
from lab.intent_confidence import confidence_gate
from lab.intent_confidence_cases import CASES

class ConfidenceTests(unittest.TestCase):
    def test_gate(self):
        for case in CASES:
            with self.subTest(case=case['id']):
                result=confidence_gate(case['intent'],case['fields'])
                self.assertEqual(None if result is None else result['status'], case['expected'])
