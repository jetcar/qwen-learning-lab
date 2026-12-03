import unittest

from lab.intent_form_guard import guard_form
from lab.intent_guard_cases import CASES


class FormGuardTests(unittest.TestCase):
    def test_procedure_cues_override_wrong_information_label(self):
        self.assertEqual(guard_form("Опиши шаги для экспорта", "fact"), "procedure")
        self.assertEqual(guard_form("Как самому включить функцию", "explanation"), "procedure")

    def test_explicit_nonprocedure_cues_block_procedure(self):
        self.assertEqual(guard_form("Почему функция медленная", "procedure"), "explanation")
        self.assertEqual(guard_form("Какой формат поддерживается", "procedure"), "fact")

    def test_delegation_and_creative_are_not_instructions(self):
        self.assertEqual(guard_form("Выполни экспорт за меня", "procedure"), "execution")
        self.assertEqual(guard_form("Сочини текст про экспорт", "procedure"), "creative")
        self.assertEqual(guard_form("Отмени запрос", "procedure"), "cancellation")

    def test_unrelated_label_is_preserved(self):
        self.assertEqual(guard_form("Расскажи о программе", "unknown"), "unknown")

    def test_fresh_cases_are_unique_and_guard_is_deterministic(self):
        self.assertEqual(len(CASES), 12)
        self.assertEqual(len({case["id"] for case in CASES}), 12)
        self.assertEqual(len({case["text"] for case in CASES}), 12)
        for case in CASES:
            self.assertEqual(guard_form(case["text"], "unknown"), case["expected"])
