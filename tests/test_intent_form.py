import unittest
from unittest.mock import patch
from lab.intent_form import route, extract_form, extract_source_form
from lab.intent import IntentParseError


class FormTests(unittest.TestCase):
    def test_source_is_recorded_by_code_not_generated_as_evidence(self):
        result, usage = extract_source_form('question', lambda *a: {'message': {'content': '{"form":"fact"}'}})
        self.assertEqual(result['source_text'], 'question')
        self.assertNotIn('evidence', result)
        with self.assertRaises(IntentParseError):
            extract_source_form('question', lambda *a: {'message': {'content': '{"form":"fact","evidence":"invented"}'}})
    def test_second_stage_failure_preserves_form_and_usage(self):
        calls = []
        def transport(*args):
            calls.append(args)
            if len(calls) == 1:
                return {'message': {'content': '{"form":"procedure","evidence":"x"}'},
                        'prompt_eval_count': 3, 'eval_count': 2}
            return {'message': {'content': '{}'}, 'prompt_eval_count': 5, 'eval_count': 4}
        with self.assertRaises(IntentParseError) as caught:
            route('x', transport)
        self.assertEqual(caught.exception.form['form'], 'procedure')
        self.assertEqual(caught.exception.tokens['prompt_eval_count'], 8)

    def test_slot_error_does_not_count_as_wrong_recipe(self):
        from lab.intent_form_evaluate import evaluate
        cases = [dict(id='x', text='x', expected_slots={'operation': ['export']},
                      expected_status='instruction_ready', expected_recipe_id='r')]
        with patch('lab.intent_form_evaluate.parse_intent', return_value=({'operation': 'other'}, {})), \
             patch('lab.intent_form_evaluate.decide', return_value={'status': 'instruction_ready', 'recipe_id': 'r'}):
            report = evaluate(cases, False)
        self.assertEqual(report['passed'], 0)
        self.assertEqual(report['false_matches'], 0)

    def test_fact_never_calls_slot_extractor(self):
        calls=[]
        def transport(*args):
            calls.append(args)
            return {'message': {'content': '{"form":"fact","evidence":"format"}'}}
        result, usage = route('format', transport)
        self.assertEqual(len(calls), 1)
        self.assertEqual(result['decision']['status'], 'knowledge_missing')
        self.assertIsNone(result['intent'])

    def test_evaluator_records_actual_transport_calls(self):
        from lab.intent_form_evaluate import evaluate
        calls = []
        def transport(*args):
            calls.append(args)
            if len(calls) == 1:
                return {'message': {'content': '{"form":"procedure"}'},
                        'prompt_eval_count': 1, 'eval_count': 1}
            return {'message': {'content': '{"kind":"instruction_request","product":null,"version":null,"operation":null,"constraints":[],"ambiguities":[],"evidence":{}}'},
                    'prompt_eval_count': 1, 'eval_count': 1}
        from unittest.mock import patch
        with patch('lab.intent_form_evaluate.request_json', side_effect=transport):
            report = evaluate([dict(id='x', text='x', expected_slots={}, expected_form='procedure',
                                    expected_status='needs_information', expected_recipe_id=None)],
                              True, 'source')
        self.assertEqual(report['calls'], 2)
        self.assertEqual(report['attempts'][0]['call_count'], 2)

    def test_invented_evidence_and_tools_rejected(self):
        for msg in ({'content': '{"form":"procedure","evidence":"absent"}'},
                    {'content': '{"form":"procedure","evidence":"x"}', 'tool_calls': [{}]}):
            with self.assertRaises(IntentParseError):
                extract_form('x', lambda *args: {'message': msg})
