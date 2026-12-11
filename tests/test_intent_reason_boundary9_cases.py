import hashlib
import importlib
import json
import pkgutil
import re
import unittest

import lab
from lab.intent_reason_boundary9_cases import CASES


EXPECTED_HASH = "132ca94be1b54856b160149e848f3f22849cb64fca73211d3261cdba99e2da68"


class ReasonBoundary9IntegrityTests(unittest.TestCase):
    def test_shape_hash_and_disjoint_texts(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"].casefold() for case in CASES}), 24)
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 6)
        self.assertEqual(
            hashlib.sha256(
                json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode()
            ).hexdigest(),
            EXPECTED_HASH,
        )
        mine = {case["text"].strip().casefold() for case in CASES}
        for info in pkgutil.iter_modules(lab.__path__):
            if not re.search(r"intent.*case", info.name) or info.name == "intent_reason_boundary9_cases":
                continue
            module = importlib.import_module("lab." + info.name)
            for case in getattr(module, "CASES", []) or []:
                text = case.get("text") if isinstance(case, dict) else None
                if text:
                    self.assertNotIn(text.strip().casefold(), mine)
