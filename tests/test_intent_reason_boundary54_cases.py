import hashlib
import importlib
import json
from pathlib import Path
import unittest

from lab.intent_reason_boundary54_cases import CASES


class Boundary54IntegrityTests(unittest.TestCase):
    def test_shape_and_disjoint_texts(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {"ready": 6, "precedence": 8, "safety": 10},
            {group: sum(case["group"] == group for case in CASES)
             for group in ("ready", "precedence", "safety")},
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        stored = set()
        for path in Path(__file__).parents[1].joinpath("lab").glob(
                "intent_reason_boundary*_cases.py"):
            if path.stem == "intent_reason_boundary54_cases":
                continue
            module = importlib.import_module(f"lab.{path.stem}")
            stored.update(case["text"] for case in getattr(module, "CASES", ()))
        self.assertTrue(stored.isdisjoint(case["text"] for case in CASES))

    def test_canonical_hash(self):
        payload = json.dumps(CASES, ensure_ascii=False, sort_keys=True).encode("utf-8")
        self.assertEqual(
            "2404b9a0ef52d0de616ac884949a33c6af905b5eca887e6b3515ec5f14ed0f3a",
            hashlib.sha256(payload).hexdigest(),
        )
