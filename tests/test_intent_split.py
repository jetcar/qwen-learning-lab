import json
import unittest

from lab.intent import IntentParseError
from lab.intent_split import parse_split


class SplitTests(unittest.TestCase):
    text = "Как включить экспорт в ExampleApp версии 2?"

    def response(self, content):
        return {"message": {"content": json.dumps(content)},
                "prompt_eval_count": 20, "eval_count": 5}

    def transport(self, responses):
        self.calls = []
        def call(route, payload):
            self.calls.append(payload)
            self.assertNotIn("tools", payload)
            response = responses.pop(0)
            if isinstance(response, Exception):
                raise response
            return response
        return call

    def test_other_short_circuits_extraction(self):
        intent, usage = parse_split(self.text, self.transport([self.response({"kind": "other"})]))
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(intent["kind"], "other")
        self.assertIsNone(intent["operation"])
        self.assertEqual(usage, {"prompt_eval_count": 20, "eval_count": 5})

    def test_two_calls_preserve_parameters_and_sum_usage(self):
        extracted = {"kind": "other", "product": "ExampleApp", "version": "2",
                     "operation": "экспорт", "constraints": [], "ambiguities": [],
                     "evidence": {"product": "ExampleApp", "version": "2", "operation": "экспорт"}}
        intent, usage = parse_split(self.text, self.transport([
            self.response({"kind": "instruction_request"}), self.response(extracted)]))
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(intent["kind"], "instruction_request")
        self.assertEqual(intent["evidence"], extracted["evidence"])
        self.assertEqual(usage, {"prompt_eval_count": 40, "eval_count": 10})

    def test_invalid_classifier_never_reaches_extractor(self):
        for invalid in ({"kind": "execute"}, {"kind": "other", "command": "x"}, [], None):
            with self.subTest(invalid=invalid), self.assertRaises(IntentParseError):
                parse_split(self.text, self.transport([self.response(invalid)]))
            self.assertEqual(len(self.calls), 1)
        response = self.response({"kind": "other"})
        response["message"]["tool_calls"] = [{"name": "x"}]
        with self.assertRaises(IntentParseError):
            parse_split(self.text, self.transport([response]))

    def test_failed_second_call_keeps_usage_or_unknown(self):
        with self.assertRaises(IntentParseError) as caught:
            parse_split(self.text, self.transport([
                self.response({"kind": "instruction_request"}), self.response({})]))
        self.assertEqual(caught.exception.tokens["prompt_eval_count"], 40)
        with self.assertRaises(ConnectionError) as caught:
            parse_split(self.text, self.transport([
                self.response({"kind": "instruction_request"}), ConnectionError("offline")]))
        self.assertIsNone(caught.exception.tokens["prompt_eval_count"])


if __name__ == "__main__":
    unittest.main()
