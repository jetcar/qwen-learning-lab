"""Contract and controller tests use synthetic text and a mocked local transport."""
import copy
import json
import unittest

from lab.intent import INTENT_SCHEMA, MODEL, IntentParseError, decide, parse_intent, validate_intent


class IntentTests(unittest.TestCase):
    def setUp(self):
        self.text = "Как включить экспорт в ExampleApp версии 2?"
        self.intent = dict(kind="instruction_request", product="ExampleApp", version="2",
                           operation="включить экспорт", constraints=[], ambiguities=[],
                           evidence=dict(product="ExampleApp", version="2",
                                         operation="включить экспорт"))

    def test_strict_contract(self):
        self.assertEqual(validate_intent(self.intent, self.text), self.intent)
        for field, value in [("tools", []), ("plan", []), ("kind", "execute"),
                             ("constraints", "none"), ("ambiguities", [False]),
                             ("version", 2), ("operation", "export")]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_intent({**self.intent, field: value}, self.text)
        for value in (None, [], {}, True):
            with self.assertRaises(ValueError):
                validate_intent(value, self.text)

    def test_evidence_and_bounds(self):
        for evidence in ({}, {**self.intent["evidence"], "tools": "x"},
                         {**self.intent["evidence"], "version": "3"},
                         {**self.intent["evidence"], "product": "exampleapp"}):
            with self.assertRaises(ValueError):
                validate_intent({**self.intent, "evidence": evidence}, self.text)
        for field, value in [("constraints", ["x"] * 9), ("ambiguities", ["x" * 301]),
                             ("product", "x" * 201)]:
            with self.assertRaises(ValueError):
                validate_intent({**self.intent, field: value}, self.text)
        with self.assertRaises(ValueError):
            validate_intent(self.intent, "x" * 4001)

    def test_controller_versions_and_unknown(self):
        first = decide(self.intent, self.text)
        self.intent["version"] = self.intent["evidence"]["version"] = "1"
        second = decide(self.intent, self.text.replace("2", "1"))
        self.assertNotEqual(first["instruction"], second["instruction"])
        self.assertEqual(second["recipe_id"], "exampleapp-v1-export")
        self.intent["version"] = self.intent["evidence"]["version"] = "999"
        self.assertEqual(decide(self.intent, self.text.replace("2", "999")),
                         {"status": "knowledge_missing"})

    def test_no_guessing_or_ignored_ambiguity(self):
        for field in ("product", "version", "operation"):
            intent = copy.deepcopy(self.intent)
            intent[field] = None
            del intent["evidence"][field]
            self.assertEqual(decide(intent, self.text)["status"], "needs_information")
        for field in ("constraints", "ambiguities"):
            self.assertEqual(decide({**self.intent, field: ["не менять настройки"]},
                                    self.text)["status"], "needs_information")
        self.assertEqual(decide({**self.intent, "kind": "other"}, self.text),
                         {"status": "unsupported"})
        with self.assertRaises(ValueError):
            decide({**self.intent, "tools": []}, self.text)

    def test_single_local_schema_call(self):
        calls = []
        def transport(route, payload):
            calls.append((route, payload))
            return {"message": {"content": json.dumps(self.intent)},
                    "prompt_eval_count": 100, "eval_count": 30}
        intent, tokens = parse_intent(self.text, transport)
        self.assertEqual(intent, self.intent)
        self.assertEqual(tokens["eval_count"], 30)
        self.assertEqual(len(calls), 1)
        route, payload = calls[0]
        self.assertEqual(route, "/api/chat")
        self.assertEqual(payload["model"], MODEL)
        self.assertEqual(payload["format"], INTENT_SCHEMA)
        self.assertFalse(INTENT_SCHEMA["additionalProperties"])
        self.assertNotIn("tools", payload)
        self.assertNotIn("exampleapp-v", json.dumps(payload))

    def test_variants_keep_one_local_call_and_unknown_variant_never_calls(self):
        from lab.intent import SYSTEM
        from lab.intent_prompts import EXPERIMENTAL_PROMPTS
        for variant, system in {"baseline": SYSTEM, **EXPERIMENTAL_PROMPTS}.items():
            calls = []
            def transport(route, payload):
                calls.append(payload)
                return {"message": {"content": json.dumps(self.intent)}}
            parse_intent(self.text, transport, prompt_variant=variant)
            self.assertEqual(len(calls), 1)
            self.assertEqual(calls[0]["messages"][0]["content"].split("\nJSON Schema:")[0], system)
            self.assertNotIn("tools", calls[0])
        def forbidden(*args):
            self.fail("unknown variant reached transport")
        with self.assertRaises(ValueError):
            parse_intent(self.text, forbidden, prompt_variant="unknown")

    def test_malformed_model_output_rejected(self):
        for content in ("not json", "[]", '{"kind":"other","kind":"other"}',
                        json.dumps({**self.intent, "plan": ["execute"]}),
                        json.dumps({**self.intent, "version": "77"})):
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_intent(self.text, lambda *args: {"message": {"content": content}})
        for response in ({}, [], {"message": {"content": "{}", "tool_calls": [{}]}}):
            with self.assertRaises(ValueError):
                parse_intent(self.text, lambda *args: response)

    def test_rejected_output_preserves_token_usage(self):
        for content in ("not json", json.dumps({**self.intent, "tools": []}),
                        json.dumps({**self.intent, "version": "77"})):
            response = {"message": {"content": content},
                        "prompt_eval_count": 110, "eval_count": 55}
            with self.assertRaises(IntentParseError) as caught:
                parse_intent(self.text, lambda *args: response)
            self.assertEqual(caught.exception.tokens,
                             {"prompt_eval_count": 110, "eval_count": 55})


if __name__ == "__main__":
    unittest.main()
