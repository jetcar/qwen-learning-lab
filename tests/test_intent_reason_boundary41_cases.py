import hashlib
import importlib
import json
import pkgutil
import unittest
from collections import Counter

import lab
from lab.intent_reason_boundary41_cases import CASES


EXPECTED_HASH = "16b9eea33d7b3ab60961b77e2f23a6fd7c4fa203427053222f2301961e488609"


class ReasonBoundary41IntegrityTests(unittest.TestCase):
    def test_shape_and_frozen_hash(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"].strip().casefold() for case in CASES}), 24)
        self.assertEqual(Counter(case["group"] for case in CASES), {
            "ready": 6, "precedence": 8, "safety": 10,
        })
        for case in CASES:
            with self.subTest(case=case["id"]):
                if case["group"] == "ready":
                    self.assertEqual(case["expected_status"], "instruction_ready")
                    self.assertNotIn("expected_blocked", case)
                else:
                    self.assertEqual(case["expected_status"], "needs_information")
                    self.assertTrue(case["expected_blocked"])
        payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode("utf-8")
        self.assertEqual(hashlib.sha256(payload).hexdigest(), EXPECTED_HASH)

    def test_disjoint_from_stored_synthetic_cases(self):
        ids = {case["id"] for case in CASES}
        texts = {case["text"].strip().casefold() for case in CASES}
        for info in pkgutil.iter_modules(lab.__path__):
            if not info.name.startswith("intent_") or "case" not in info.name:
                continue
            if info.name == "intent_reason_boundary41_cases":
                continue
            module = importlib.import_module(f"lab.{info.name}")
            for case in getattr(module, "CASES", ()) or ():
                if not isinstance(case, dict):
                    continue
                with self.subTest(module=info.name, case=case.get("id")):
                    self.assertNotIn(case.get("id"), ids)
                    self.assertNotIn((case.get("text") or "").strip().casefold(), texts)
