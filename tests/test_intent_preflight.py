import unittest
from lab.intent_preflight import preflight

class IntentPreflightTests(unittest.TestCase):
    def test_non_catalog_and_ambiguity_cases(self):
        self.assertEqual(preflight("Придумай слоган."), "unsupported")
        self.assertEqual(preflight("Версии 2 и 3 одновременно"), "needs_information")
        self.assertEqual(preflight("Можно ли экспортировать?"), "knowledge_missing")
