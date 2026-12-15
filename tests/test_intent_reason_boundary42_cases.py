import hashlib
import json
import unittest
from pathlib import Path

from lab.intent_reason_boundary42_cases import CASES


class Boundary42CaseIntegrityTests(unittest.TestCase):
    def test_shape_and_declared_split(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {group: sum(case["group"] == group for case in CASES) for group in ("ready", "precedence", "safety")},
            {"ready": 6, "precedence": 8, "safety": 10},
        )
        self.assertEqual(
            {case["expected_blocked"] for case in CASES if case["group"] != "ready"},
            {
                "enumeration",
                "ambiguity",
                "schedule_time",
                "format_schedule",
                "cancellation",
                "no_request",
                "product",
                "version",
                "operation_synonym",
                "constraint",
                "execution",
                "yes_no",
                "explanation",
                "data_request",
            },
        )

    def test_no_exact_text_collision_with_stored_synthetic_cases(self):
        current = {case["text"] for case in CASES}
        stored = set()
        for path in Path(__file__).parents[1].glob("lab/intent_reason_boundary*_cases.py"):
            if path.name == "intent_reason_boundary42_cases.py":
                continue
            namespace = {}
            exec(path.read_text(encoding="utf-8"), namespace)
            stored.update(case["text"] for case in namespace["CASES"])
        self.assertTrue(current.isdisjoint(stored))

    def test_canonical_hash(self):
        payload = json.dumps(
            CASES, ensure_ascii=False, sort_keys=True
        ).encode("utf-8")
        self.assertEqual(
            hashlib.sha256(payload).hexdigest(),
            "3b0cde314a463ed4e1de006e393555122230dd20136c0fef9c4dfa93d53eee45",
        )
