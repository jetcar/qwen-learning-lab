import importlib, unittest
from lab.intent_request_gate_cases_replication import CASES
class RequestGateReplicationTests(unittest.TestCase):
    def test_set_is_fresh_and_balanced(self):
        self.assertEqual(len(CASES),16)
        self.assertEqual(sum(c['expected_kind']=='instruction_request' for c in CASES),8)
        prior=[c for m in ('intent_request_gate_cases','intent_answer_form_cases_replication') for c in importlib.import_module('lab.'+m).CASES]
        self.assertTrue({c['id'] for c in CASES}.isdisjoint(c['id'] for c in prior))
        self.assertTrue({c['text'] for c in CASES}.isdisjoint(c['text'] for c in prior))
