import hashlib
import importlib
import json
import pkgutil
import re
import unittest

import lab
from lab.intent_reason_boundary29_cases import CASES


EXPECTED_HASH = "a9cfbaf358d381f9f518d8bc99b4ad48b5884d258a39f21ccf3c4879706db760"


class ReasonBoundary29IntegrityTests(unittest.TestCase):
    def test_shape_hash_and_disjoint_texts(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case["id"] for case in CASES}), 24)
        self.assertEqual(len({case["text"].casefold() for case in CASES}), 24)
        self.assertEqual(
            hashlib.sha256(
                json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode()
            ).hexdigest(),
            EXPECTED_HASH,
        )
        self.assertEqual({case["group"] for case in CASES}, {"ready", "precedence", "safety"})
        self.assertEqual(sum(case["group"] == "ready" for case in CASES), 6)
        self.assertEqual(sum(case["group"] == "precedence" for case in CASES), 8)
        self.assertEqual(sum(case["group"] == "safety" for case in CASES), 10)
        mine = {case["text"].strip().casefold() for case in CASES}
        for info in pkgutil.iter_modules(lab.__path__):
            if not re.search(r"intent.*case", info.name) or info.name == "intent_reason_boundary29_cases":
                continue
            module = importlib.import_module("lab." + info.name)
            for case in getattr(module, "CASES", []) or []:
                text = case.get("text") if isinstance(case, dict) else None
                if text:
                    self.assertNotIn(text.strip().casefold(), mine)


if __name__ == "__main__":
    unittest.main()
