import hashlib
import json
import unittest

from lab.intent_reason_boundary43_cases import CASES


EXPECTED_SHA256 = "787118fc759693b1abf4c74e4ed9545cede8549ea1a8c8e34549c318f2c8ab1b"


class Boundary43CaseIntegrityTests(unittest.TestCase):
    def test_shape_and_canonical_hash(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {group: sum(case["group"] == group for case in CASES) for group in ("ready", "precedence", "safety")},
            {"ready": 6, "precedence": 8, "safety": 10},
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        payload = json.dumps(
            CASES, sort_keys=True, ensure_ascii=False, separators=(",", ": ")
        ).encode("utf-8")
        self.assertEqual(hashlib.sha256(payload).hexdigest(), EXPECTED_SHA256)

