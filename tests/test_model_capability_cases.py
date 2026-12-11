import glob
import importlib
import unittest

from benchmark.model_capability_cases import CASES


class ModelCapabilityCasesTests(unittest.TestCase):
    def test_shape_and_balance(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertIn("instruction_request", {case["kind"] for case in CASES})
        self.assertIn("other", {case["kind"] for case in CASES})
        self.assertIn("instruction_ready", {case["status"] for case in CASES})
        self.assertIn("unsupported", {case["status"] for case in CASES})

    def test_texts_are_fresh(self):
        current = {case["text"] for case in CASES}
        for path in glob.glob("lab/intent_*case*.py"):
            module = importlib.import_module(path[:-3].replace("/", ".").replace("\\", "."))
            previous = {
                case["text"] for case in getattr(module, "CASES", [])
                if isinstance(case, dict) and "text" in case
            }
            self.assertFalse(current & previous, module.__name__)
