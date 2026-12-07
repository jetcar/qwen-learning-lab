import unittest
from lab.intent_lexical_gated_cases import CASES
from lab.intent_lexical_route import route_lexical_gated
from lab.intent_request_gate import has_request_signal


class GatedLexicalRouteTests(unittest.TestCase):
    def test_synthetic_contract_statuses(self):
        self.assertEqual(len(CASES), 20)
        for case in CASES:
            with self.subTest(case=case["id"]):
                result = route_lexical_gated(case["text"])
                self.assertEqual(result["status"], case["expected_status"])
                if "expected_blocked" in case:
                    self.assertEqual(result.get("blocked"), case["expected_blocked"])

    def test_set_has_ready_and_abstain_balance(self):
        self.assertEqual(sum(case["expected_status"] == "instruction_ready" for case in CASES), 5)
        self.assertEqual(sum(case["expected_status"] == "needs_information" for case in CASES), 15)

    def test_no_must_abstain_case_is_ready(self):
        for case in CASES:
            if case["expected_status"] == "instruction_ready":
                continue
            with self.subTest(case=case["id"]):
                self.assertNotEqual(route_lexical_gated(case["text"])["status"], "instruction_ready")

    def test_inflected_cancellation_blocks_after_request_gate(self):
        texts = (
            "Отмени, пожалуйста, запрос на экспорт в ExampleApp 1.",
            "Можно ли отменить запрос на экспорт в ExampleApp 2?",
            "Отменяю запрос на экспорт в ExampleApp 1, инструкция больше не нужна.",
            "Не нужна инструкция по экспорту в ExampleApp 2, отмените её.",
        )
        for text in texts:
            with self.subTest(text=text):
                self.assertTrue(has_request_signal(text))
                result = route_lexical_gated(text)
                self.assertEqual(result["status"], "needs_information")
                self.assertEqual(result.get("blocked"), "cancellation")

    def test_plain_statements_are_blocked_by_request_gate(self):
        for text in (
            "В ExampleApp 1 экспорт запускается из раздела «Файл».",
            "ExampleApp 2 хранит экспорт в папке загрузок.",
        ):
            with self.subTest(text=text):
                self.assertFalse(has_request_signal(text))
                result = route_lexical_gated(text)
                self.assertEqual(result["status"], "needs_information")
                self.assertEqual(result.get("blocked"), "no_request")

    def test_empty_text_still_rejected(self):
        for text in ("", "   ", None):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    route_lexical_gated(text)
