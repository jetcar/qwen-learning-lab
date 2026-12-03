import unittest
from lab.intent_answer_form import catalog_kind, extract
from lab.intent_answer_form_cases import CASES

class AnswerFormTests(unittest.TestCase):
    def test_fresh_set_shape(self):
        self.assertEqual(len(CASES),16)
        self.assertEqual(len({c['id'] for c in CASES}),16)
        self.assertEqual(sum(c['expected_kind']=='instruction_request' for c in CASES),8)

    def test_catalog_gate_excludes_creative_and_actions(self):
        self.assertEqual(catalog_kind({'outcome':'explanation','answer_form':'creative','actor':'user'}),'other')
        self.assertEqual(catalog_kind({'outcome':'change','answer_form':'procedure','actor':'assistant'}),'other')
        self.assertEqual(catalog_kind({'outcome':'explanation','answer_form':'procedure','actor':'user'}),'instruction_request')

    def test_invalid_model_output_rejected(self):
        with self.assertRaises(Exception):
            extract('x', lambda *args: {'message': {'content':'{"outcome":"explanation","actor":"user"}'}})
