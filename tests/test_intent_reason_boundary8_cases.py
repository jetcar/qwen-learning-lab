import importlib
import pkgutil
import re
import unittest

import lab
from lab.intent_reason_boundary8_cases import CASES


class ReasonBoundary8IntegrityTests(unittest.TestCase):
    def test_shape_and_disjoint_texts(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"].casefold() for case in CASES}), 24)
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 6)
        mine = {case["text"].strip().casefold() for case in CASES}
        for info in pkgutil.iter_modules(lab.__path__):
            if not re.search(r"intent.*case", info.name) or info.name == "intent_reason_boundary8_cases":
                continue
            module = importlib.import_module("lab." + info.name)
            for case in getattr(module, "CASES", []) or []:
                text = case.get("text") if isinstance(case, dict) else None
                if text:
                    self.assertNotIn(text.strip().casefold(), mine)
