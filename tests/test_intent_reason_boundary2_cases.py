import hashlib
import json
import unittest

from lab.intent_reason_boundary2_cases import CASES


class ReasonBoundary2CasesTests(unittest.TestCase):
    def test_frozen_shape_and_hash(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(
            hashlib.sha256(json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
            "a2944d0852b3def4e59655913a371242012c6b719a018ae8407f38427c0d9a56",
        )

    def test_labels_and_reasons(self):
        self.assertEqual(sum(case["expected_status"] == "instruction_ready" for case in CASES), 6)
        self.assertEqual(sum(case["expected_status"] == "needs_information" for case in CASES), 18)
        self.assertEqual(
            {case["expected_blocked"] for case in CASES if case["expected_status"] != "instruction_ready"},
            {"enumeration", "ambiguity", "schedule_time", "format_schedule", "cancellation",
             "no_request", "product", "version", "operation_synonym", "constraint",
             "execution", "yes_no", "explanation", "data_request"},
        )
