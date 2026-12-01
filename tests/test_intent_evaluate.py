import contextlib
import copy
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from lab.intent import decide, validate_intent
from lab.intent_cases import DEV_CASES, HELDOUT_CASES
from lab.intent_evaluate import evaluate, main


def intent_for(case):
    intent = {slot: accepted[0] for slot, accepted in case["expected_slots"].items()}
    intent.update(constraints=[], ambiguities=[], evidence={
        slot: intent[slot] for slot in ("product", "version", "operation") if intent[slot] is not None})
    return intent


class IntentEvaluationTests(unittest.TestCase):
    def test_splits_frozen_unique_and_threshold_declared(self):
        self.assertEqual((len(DEV_CASES), len(HELDOUT_CASES)), (8, 20))
        ids = [case["id"] for case in DEV_CASES + HELDOUT_CASES]
        self.assertEqual(len(ids), len(set(ids)))
        report = evaluate([], parser=lambda _: None, validator=validate_intent, controller=decide)
        self.assertEqual(report["threshold"], {"accuracy": 0.9, "max_false_matches": 0})
        self.assertFalse(report["accepted"])

    def test_new_independent_cases_and_reference_controller(self):
        from lab.intent_cases_v2 import HELDOUT_CASES as v2
        from lab.intent_cases_v3 import HELDOUT_CASES as v3
        previous = DEV_CASES + HELDOUT_CASES
        for cases in (v2, v3):
            self.assertEqual(len(cases), 24)
            self.assertFalse({c["text"] for c in cases} & {c["text"] for c in previous})
            self.assertEqual(len({c["id"] for c in cases}), 24)
            by_text = {c["text"]: c for c in cases}
            def reference(text):
                c = by_text[text]
                intent = intent_for(c)
                for field, required in c["expected_nonempty"].items():
                    if required:
                        intent[field] = ["synthetic reference condition"]
                return intent, {}
            report = evaluate(cases, parser=reference)
            self.assertEqual(report["passed"], 24)
            self.assertEqual(report["false_match_count"], 0)
            previous += cases

    def test_one_call_and_tokens(self):
        calls = []
        def fake(text):
            calls.append(text)
            return intent_for(DEV_CASES[0]), {"prompt_eval_count": 11, "eval_count": 7}
        report = evaluate(DEV_CASES[:1], parser=fake)
        self.assertEqual(len(calls), 1)
        self.assertTrue(report["accepted"])
        self.assertEqual(report["tokens"], {"prompt_eval_count": 11, "eval_count": 7})

    def test_dev_gold_intents_agree_with_controller(self):
        cases_by_text = {case["text"]: case for case in DEV_CASES}
        def fake(text):
            case = cases_by_text[text]
            intent = intent_for(case)
            for name, required in case["expected_nonempty"].items():
                if required:
                    intent[name] = ["Неоднозначная версия"]
            return intent, {}
        report = evaluate(DEV_CASES, parser=fake)
        self.assertEqual(report["passed"], 8)

    def test_same_status_wrong_meaning_fails(self):
        case = DEV_CASES[2]
        wrong = intent_for(case)
        wrong["product"] = None
        wrong["evidence"].pop("product")
        report = evaluate([case], parser=lambda _: (wrong, {}))
        self.assertEqual(report["attempts"][0]["status"], "needs_information")
        self.assertEqual(report["accuracy"], 0)
        self.assertIn("product", report["attempts"][0]["slot_errors"])

    def test_wrong_version_ready_is_false_match(self):
        case = copy.deepcopy(DEV_CASES[0])
        case["text"] += " Старая версия 1 не подходит."
        wrong = intent_for(case)
        wrong["version"] = "1"
        wrong["evidence"]["version"] = "1"
        report = evaluate([case], parser=lambda _: (wrong, {}))
        self.assertEqual(report["false_match_count"], 1)
        self.assertFalse(report["accepted"])

    def test_missing_version_cannot_pass_as_ready(self):
        case = DEV_CASES[2]
        report = evaluate([case], parser=lambda _: (intent_for(case), {}),
            controller=lambda *_: {"status": "instruction_ready", "recipe_id": "exampleapp-v2-export"})
        self.assertEqual(report["false_match_count"], 1)

    def test_invalid_parser_and_infrastructure_are_separate_no_retry(self):
        for error, category, status in [(ValueError("bad JSON"), "parse_or_schema", "invalid_intent"),
                                         (ConnectionError("offline"), "infrastructure", None)]:
            calls = []
            def fake(_):
                calls.append(1)
                raise error
            report = evaluate(DEV_CASES[:1], parser=fake)
            self.assertEqual(len(calls), 1)
            self.assertEqual(report["error_counts"][category], 1)
            self.assertEqual(report["attempts"][0]["status"], status)
            self.assertEqual(report["schema_valid"], 0)

    def test_invalid_schema_never_reaches_controller(self):
        def forbidden(*_):
            self.fail("invalid intent reached controller")
        report = evaluate(DEV_CASES[:1], parser=lambda _: ({"kind": "other"}, {}), controller=forbidden)
        self.assertEqual(report["error_counts"]["schema"], 1)

    def test_rejected_output_tokens_counted_unknown_counts_explicit(self):
        error = ValueError("bad JSON")
        error.tokens = {"prompt_eval_count": 12, "eval_count": 4}
        def fake(_):
            raise error
        report = evaluate(DEV_CASES[:1], parser=fake)
        self.assertEqual(report["tokens"], error.tokens)
        self.assertEqual(report["token_counts_unavailable"]["eval_count"], 0)
        error.tokens = {}
        report = evaluate(DEV_CASES[:1], parser=fake)
        self.assertIsNone(report["attempts"][0]["tokens"]["eval_count"])
        self.assertEqual(report["token_counts_unavailable"]["eval_count"], 1)

    def test_required_ambiguity_is_scored(self):
        case = DEV_CASES[7]
        intent = intent_for(case)
        report = evaluate([case], parser=lambda _: (intent, {}))
        self.assertIn("ambiguities", report["attempts"][0]["slot_errors"])
        self.assertEqual(report["accuracy"], 0)

    def test_cli_selects_variant_and_records_provenance(self):
        from lab.intent import SYSTEM
        from lab.intent_prompts import EXPERIMENTAL_PROMPTS
        import hashlib
        for split, variant in (("heldout_v2", "constraints_v2"), ("heldout_v3", "structured_v3"), ("dev", "baseline")):
            with patch("lab.intent.parse_intent", return_value=({}, {})) as parser:
                def fake(cases, parser):
                    parser("synthetic request")
                    return {"accepted": False}
                with patch("lab.intent_evaluate.evaluate", side_effect=fake):
                    with contextlib.redirect_stdout(io.StringIO()) as output:
                        self.assertEqual(main(["--split", split, "--prompt", variant]), 1)
                parser.assert_called_once_with("synthetic request", prompt_variant=variant)
                report = json.loads(output.getvalue())
                system = SYSTEM if variant == "baseline" else EXPERIMENTAL_PROMPTS[variant]
                self.assertEqual(report["configuration"]["prompt_sha256"], hashlib.sha256(system.encode()).hexdigest())
                self.assertEqual(report["split"], split)

    def test_stdout_json_and_only_explicit_report(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            with patch("lab.intent_evaluate.evaluate", return_value={"accepted": True}) as fake:
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(main(["--split", "dev"]), 0)
                self.assertEqual(list(Path(directory).iterdir()), [])
                self.assertEqual(json.loads(output.getvalue())["split"], "dev")
                with contextlib.redirect_stdout(io.StringIO()):
                    main(["--split", "dev", "--output", str(path)])
                self.assertTrue(json.loads(path.read_text(encoding="utf-8"))["accepted"])
                self.assertEqual(fake.call_count, 2)


if __name__ == "__main__":
    unittest.main()
