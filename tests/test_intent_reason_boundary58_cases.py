import hashlib
import importlib
import json
from pathlib import Path
import unittest

from lab.intent_reason_boundary58_cases import CASES


class Boundary58IntegrityTests(unittest.TestCase):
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
            if path.stem == "intent_reason_boundary58_cases":
                continue
            module = importlib.import_module(f"lab.{path.stem}")
            stored.update(case["text"] for case in getattr(module, "CASES", ()))
        self.assertTrue(stored.isdisjoint(case["text"] for case in CASES))

    def test_canonical_hash(self):
        payload = json.dumps(CASES, ensure_ascii=False, sort_keys=True).encode("utf-8")
        self.assertEqual(
            "bfe02c3889a3d8517232e2155aa70483c7f0adea9739f049cd8543fa36e7b35c",
            hashlib.sha256(payload).hexdigest(),
        )
