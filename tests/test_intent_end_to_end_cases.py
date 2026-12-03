import unittest
from lab.intent_end_to_end_cases import CASES

class EndToEndCasesTests(unittest.TestCase):
    def test_set_is_balanced_and_unique(self):
        self.assertEqual(len(CASES),16)
        self.assertEqual(len({c['id'] for c in CASES}),16)
        self.assertEqual(len({c['text'] for c in CASES}),16)
