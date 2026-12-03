import unittest
import importlib

from lab.intent_actor_cases_v3 import CASES


class ActorV3CasesTests(unittest.TestCase):
    def test_set_is_balanced_and_disjoint(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({case["id"] for case in CASES}), 16)
        self.assertEqual(len({case["text"] for case in CASES}), 16)
        self.assertEqual(sum(c["expected_kind"] == "instruction_request" for c in CASES), 8)
        prior_modules = ("intent_actor_cases", "intent_actor_cases_v2")
        prior = [case for module in prior_modules for case in importlib.import_module("lab." + module).CASES]
        self.assertTrue({c["id"] for c in CASES}.isdisjoint(c["id"] for c in prior))
        self.assertTrue({c["text"] for c in CASES}.isdisjoint(c["text"] for c in prior))
