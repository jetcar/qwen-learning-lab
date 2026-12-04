import unittest
from lab.intent_preflight_replication_cases import CASES

class IntentPreflightReplicationCasesTests(unittest.TestCase):
    def test_set_is_unique_and_balanced(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({c['id'] for c in CASES}), 16)
        self.assertEqual(len({c['text'] for c in CASES}), 16)
        self.assertIn('unsupported', {c['expected_status'] for c in CASES})
        self.assertIn('needs_information', {c['expected_status'] for c in CASES})
