import unittest
from lab.intent_hierarchy import route
from lab.intent import IntentParseError


class HierarchyTests(unittest.TestCase):
    def transport(self, contents):
        calls=[]
        def send(*args):
            calls.append(args)
            return {'message':{'content':contents[len(calls)-1]},'prompt_eval_count':2,'eval_count':1}
        return send,calls

    def test_disagreement_does_not_extract_slots(self):
        send,calls=self.transport(['{"outcome":"explanation","actor":"user"}','{"form":"not_information"}'])
        result,usage=route('request',send)
        self.assertEqual(len(calls),2)
        self.assertEqual(result['decision']['status'],'needs_information')
        self.assertEqual(usage['prompt_eval_count'],4)

    def test_second_stage_failure_preserves_cost(self):
        send,calls=self.transport(['{"outcome":"explanation","actor":"user"}','{"form":"bad"}'])
        with self.assertRaises(IntentParseError) as error:
            route('request',send)
        self.assertEqual(error.exception.tokens['prompt_eval_count'],4)

    def test_execution_stops_after_first_call(self):
        send,calls=self.transport(['{"outcome":"change","actor":"assistant"}'])
        result,_=route('request',send)
        self.assertEqual(len(calls),1)
        self.assertEqual(result['decision']['status'],'unsupported')
