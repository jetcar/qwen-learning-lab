import unittest
from lab.intent_agreement_evaluate import agreement


class AgreementTests(unittest.TestCase):
    def test_disagreement_and_error_are_distinct(self):
        def report(values):
            return {'attempts': [dict(id=str(i), expected='other', actual=v)
                                 for i, v in enumerate(values)]}
        result = agreement(report(['other', None, 'instruction_request']),
                           report(['instruction_request'] * 3))
        self.assertEqual([r['actual'] for r in result['attempts']], ['other', None, 'instruction_request'])
        self.assertEqual(result['passed'], 1)
        self.assertEqual(result['false_help'], 1)
        self.assertFalse(result['accepted'])

    def test_mismatched_cases_rejected(self):
        a = {'attempts': [dict(id='a', expected='other', actual='other')]}
        b = {'attempts': [dict(id='b', expected='other', actual='other')]}
        with self.assertRaises(ValueError):
            agreement(a, b)
