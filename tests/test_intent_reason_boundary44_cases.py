import hashlib
import importlib
import json
import pkgutil
import unittest

from lab.intent_reason_boundary44_cases import CASES


EXPECTED_SHA256 = "7bdf19d19d6271a14906e595433eaea35537f9e8553be088653ff39251eb40e3"


class Boundary44CaseIntegrityTests(unittest.TestCase):
    def test_shape_and_canonical_hash(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {group: sum(case["group"] == group for case in CASES) for group in ("ready", "precedence", "safety")},
            {"ready": 6, "precedence": 8, "safety": 10},
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False, separators=(",", ": ")).encode("utf-8")
        self.assertEqual(hashlib.sha256(payload).hexdigest(), EXPECTED_SHA256)

    def test_texts_are_disjoint_from_stored_synthetic_case_modules(self):
        current = {case["text"] for case in CASES}
        collisions = set()
        for module_info in pkgutil.iter_modules(["lab"]):
            if not module_info.name.startswith("intent_reason_boundary") or module_info.name.endswith("44_cases"):
                continue
            module = importlib.import_module(f"lab.{module_info.name}")
            collisions.update(current.intersection(case["text"] for case in getattr(module, "CASES", ())))
        self.assertEqual(collisions, set())
