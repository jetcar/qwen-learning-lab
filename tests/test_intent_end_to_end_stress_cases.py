import unittest
from lab.intent_end_to_end_stress_cases import CASES

class EndToEndStressCasesTests(unittest.TestCase):
    def test_set_is_unique_and_covers_negative_boundary(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({c['id'] for c in CASES}), 16)
        self.assertEqual(len({c['text'] for c in CASES}), 16)
        self.assertIn('unsupported', {c['expected_status'] for c in CASES})
        self.assertIn('needs_information', {c['expected_status'] for c in CASES})
