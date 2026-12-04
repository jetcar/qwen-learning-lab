import unittest
from lab.intent_typed_experimental import route_typed_experimental
from lab.intent_typed_uncertainty_cases import CASES


class TypedContractTests(unittest.TestCase):
    def test_fresh_cases(self):
        for case in CASES:
            with self.subTest(case=case["id"]):
                intent = dict(case["intent"])
                intent["evidence"] = {key: intent[key] for key in ("product", "version", "operation") if intent[key] is not None}
                fields = {"outcome": "explanation" if intent["kind"] == "instruction_request" else "none", **case["fields"]}
                self.assertEqual(route_typed_experimental(case["text"], intent, fields)["status"], case["expected"])


if __name__ == "__main__":
    unittest.main()
