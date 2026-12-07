import unittest
from lab.intent_lexical_cases import CASES
from lab.intent_lexical_route import route_lexical

class LexicalRouteTests(unittest.TestCase):
    def test_synthetic_contract(self):
        for case in CASES:
            with self.subTest(case=case['id']):
                self.assertEqual(route_lexical(case['text'])['status'], case['expected'])

    def test_never_returns_ready_without_literal_slots(self):
        for text in (
            "Как включить экспорт в ExampleApp?",
            "Как включить экспорт?",
            "Как выгрузить отчёт из ExampleApp 2?",
            "Выполни экспорт в ExampleApp 2.",
        ):
            with self.subTest(text=text):
                self.assertNotEqual(route_lexical(text)['status'], 'instruction_ready')
