import unittest

from lab.intent import IntentParseError
from lab.intent_classification_evaluate import evaluate


class ClassificationTests(unittest.TestCase):
    def cases(self):
        return [{"id": str(i), "group": "g", "text": str(i), "expected_kind": kind}
                for i, kind in enumerate(("instruction_request", "other", "other"))]

    def test_confusion_distinguishes_false_help_from_over_rejection(self):
        answers = ["other", "instruction_request", "other"]
        report = evaluate(self.cases(), lambda text: (answers[int(text)], {"prompt_eval_count": 10, "eval_count": 2}))
        self.assertEqual(report["passed"], 1)
        self.assertEqual(report["confusion"]["other"]["instruction_request"], 1)
        self.assertEqual(report["confusion"]["instruction_request"]["other"], 1)
        self.assertEqual(report["tokens"]["prompt_eval_count"], 30)
        self.assertFalse(report["accepted"])

    def test_failures_are_not_correct_negative_predictions(self):
        errors = [IntentParseError("bad JSON", {"prompt_eval_count": 10, "eval_count": 2}),
                  ConnectionError("offline"), ValueError("bad schema")]
        calls = []
        def fake(text):
            calls.append(text)
            raise errors[int(text)]
        report = evaluate(self.cases(), fake)
        self.assertEqual(len(calls), 3)
        self.assertEqual(report["passed"], 0)
        self.assertEqual(report["confusion"]["other"][None], 2)
        self.assertEqual(report["tokens"]["prompt_eval_count"], 10)
        self.assertEqual(report["token_counts_unavailable"]["prompt_eval_count"], 2)

    def test_perfect_and_empty_sets(self):
        cases = self.cases()
        self.assertTrue(evaluate(cases, lambda text: (cases[int(text)]["expected_kind"], {}))["accepted"])
        self.assertFalse(evaluate([], lambda _: None)["accepted"])
