import unittest
from lab.intent_disagreement import detect_disagreement
from lab.intent_disagreement_cases import CASES

class DisagreementTests(unittest.TestCase):
    def test_structured_cases(self):
        for case in CASES:
            with self.subTest(case=case['id']):
                result=detect_disagreement(case['intent'],case['fields'])
                self.assertEqual(None if result is None else result['status'], case['expected'])
