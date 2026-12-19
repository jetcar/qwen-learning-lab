import hashlib
import json
import unittest
from pathlib import Path

from lab.intent_reason_boundary78_cases import CASES
from lab.intent_reason_boundary78_evaluate import evaluate


class Boundary78DevelopmentTests(unittest.TestCase):
    def test_cases_are_fresh_and_balanced(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"] for case in CASES}), 24)
        self.assertEqual(
            {group: sum(case["group"] == group for case in CASES)
             for group in ("ready", "precedence", "safety")},
            {"ready": 6, "precedence": 8, "safety": 10},
        )
        self.assertEqual(sum("expected_blocked" in case for case in CASES), 18)
        stored = []
        for path in Path(__file__).parents[1].joinpath("lab").glob(
            "intent_*case*.py"
        ):
            if path.name != "intent_reason_boundary78_cases.py":
                stored.append(path.read_text(encoding="utf-8"))
        texts = {case["text"] for case in CASES}
        self.assertFalse(any(
            f'"text": "{text}"' in content
            for text in texts
            for content in stored
        ))

    def test_canonical_hash_and_evaluator_contract(self):
        self.assertEqual(
            hashlib.sha256(
                json.dumps(
                    CASES, sort_keys=True, ensure_ascii=False
                ).encode("utf-8")
            ).hexdigest(),
            "31d5eecb37afadc6a107963843cb031054365d40689b2ccdf128be9de739680c",
        )
        result = evaluate()
        self.assertEqual(result["calls"], 28)
        self.assertEqual(result["tokens"], {"prompt_eval_count": 0, "eval_count": 0})
        self.assertTrue(result["accepted"])
