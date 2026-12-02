import unittest

from lab.intent_spans import ground_slots


class IntentSpanTests(unittest.TestCase):
    def base(self):
        return {"kind": "instruction_request", "product": "exampleapp",
                "version": "2", "operation": "export", "constraints": [],
                "ambiguities": [], "evidence": {}}

    def test_grounding_preserves_source_spelling(self):
        result = ground_slots(self.base(), "Покажи экспорт в ExampleApp версии 2.")
        self.assertEqual(result["product"], "ExampleApp")
        self.assertEqual(result["version"], "2")
        self.assertNotIn("operation", result["evidence"])
        self.assertEqual(len(result["ambiguities"]), 1)

    def test_missing_literal_becomes_unknown(self):
        result = ground_slots(self.base(), "Как сделать экспорт в ExampleApp версии 2?")
        self.assertIsNone(result["operation"])
        self.assertNotIn("operation", result["evidence"])
        self.assertIn("operation='export' is not a literal source span",
                      result["ambiguities"])

    def test_null_slot_stays_unknown(self):
        value = self.base()
        value["version"] = None
        value["evidence"] = {"product": "bad"}
        result = ground_slots(value, "Справка для ExampleApp")
        self.assertNotIn("version", result["evidence"])
        self.assertEqual(result["product"], "ExampleApp")
