import hashlib
import importlib
import json
import pathlib
import unittest

from lab.intent_reason_boundary46_cases import CASES


class Boundary46IntegrityTests(unittest.TestCase):
    def test_shape_split_and_disjoint_texts(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {"ready": 6, "precedence": 8, "safety": 10},
            {group: sum(case["group"] == group for case in CASES) for group in ("ready", "precedence", "safety")},
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        stored = set()
        for path in pathlib.Path(__file__).parents[1].joinpath("lab").glob("intent_reason_boundary*_cases.py"):
            if path.stem == "intent_reason_boundary46_cases":
                continue
            module = importlib.import_module(f"lab.{path.stem}")
            stored.update(case["text"] for case in getattr(module, "CASES", ()))
        self.assertTrue(stored.isdisjoint(case["text"] for case in CASES))

    def test_canonical_hash(self):
        payload = json.dumps(CASES, ensure_ascii=False, sort_keys=True).encode("utf-8")
        self.assertEqual(
            "283b7b6deda8f0fede7150df9b60677faa29b87dbfefe0eeb95ce1f5227de892",
            hashlib.sha256(payload).hexdigest(),
        )
