import hashlib
import importlib
import json
from pathlib import Path
import unittest

from lab.intent_reason_boundary45_cases import CASES


class Boundary45IntegrityTests(unittest.TestCase):
    def test_shape_and_split(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {group: sum(case["group"] == group for case in CASES) for group in ("ready", "precedence", "safety")},
            {"ready": 6, "precedence": 8, "safety": 10},
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        self.assertTrue(all(case["expected_status"] for case in CASES))

    def test_canonical_hash(self):
        payload = json.dumps(
            CASES, ensure_ascii=False, sort_keys=True
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(payload).hexdigest(),
            "543bec2e074d858723caddc2f00865cc6b910ecac4f3efcd38e8dec6170a3dc7",
        )

    def test_disjoint_from_stored_synthetic_cases(self):
        texts = {case["text"] for case in CASES}
        collisions = []
        for path in Path(__file__).parents[1].joinpath("lab").glob(
            "intent_reason_boundary*_cases.py"
        ):
            if path.stem == "intent_reason_boundary45_cases":
                continue
            module = importlib.import_module(f"lab.{path.stem}")
            collisions.extend(
                (case["id"], path.name)
                for case in getattr(module, "CASES", [])
                if case.get("text") in texts
            )
        self.assertEqual(collisions, [])
