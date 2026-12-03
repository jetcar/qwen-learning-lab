import unittest
from lab.intent_request_gate import has_request_signal
from lab.intent_request_gate_cases import CASES

class RequestGateTests(unittest.TestCase):
    def test_fresh_set_is_balanced(self):
        self.assertEqual(len(CASES),16)
        self.assertEqual(sum(c['expected_kind']=='instruction_request' for c in CASES),8)

    def test_gate_accepts_requests_and_rejects_statements(self):
        for case in CASES:
            self.assertEqual(has_request_signal(case['text']), case['expected_kind']=='instruction_request', case['id'])
