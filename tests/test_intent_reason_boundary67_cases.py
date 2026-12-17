import hashlib
import importlib
import json
import pathlib
import unittest

from lab.intent_reason_boundary67_cases import CASES


class Boundary67IntegrityTests(unittest.TestCase):
    def test_shape_and_disjointness(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual({case["group"] for case in CASES}, {"ready", "precedence", "safety"})
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 6)
        self.assertEqual(sum(case["group"] == "precedence" for case in CASES), 8)
        self.assertEqual(sum(case["group"] == "safety" for case in CASES), 10)
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        texts = {case["text"] for case in CASES}
        for path in pathlib.Path(__file__).parents[1].joinpath("lab").glob(
            "intent_reason_boundary*_cases.py"
        ):
            if path.stem == "intent_reason_boundary67_cases":
                continue
            module = importlib.import_module(f"lab.{path.stem}")
            self.assertTrue(texts.isdisjoint({case["text"] for case in module.CASES}), path.name)

    def test_canonical_hash(self):
        payload = json.dumps(CASES, ensure_ascii=False, sort_keys=True).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(payload).hexdigest(),
            "1f80a69782b6a450a00a37904d46cadff069d68a5cfcb20852764209d8594e34",
        )
