import contextlib
import io
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

from lab.intent_split_evaluate import main, save_report


class SplitEvaluationTests(unittest.TestCase):
    def test_failed_report_update_keeps_previous_arm(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            save_report(path, {"single": "complete"})
            previous = path.read_bytes()
            with patch("lab.intent_split_evaluate.os.replace", side_effect=OSError("disk error")):
                with self.assertRaises(OSError):
                    save_report(path, {"single": "complete", "split": "complete"})
            self.assertEqual(path.read_bytes(), previous)

    def test_existing_report_is_preserved_without_network(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            path.write_text("previous evidence", encoding="utf-8")
            with patch("sys.argv", ["eval", "--output", str(path)]), patch(
                    "lab.intent_split_evaluate.request_json") as network:
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                    main()
                network.assert_not_called()
            self.assertEqual(path.read_text(encoding="utf-8"), "previous evidence")

    def test_offline_preflight_makes_one_attempt_and_no_model_calls(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            with patch("sys.argv", ["eval", "--output", str(path)]), patch(
                    "lab.intent_split_evaluate.request_json", side_effect=ConnectionError("offline")) as network, patch(
                    "lab.intent_split_evaluate.evaluate") as evaluate:
                with self.assertRaises(ConnectionError):
                    main()
                self.assertEqual(network.call_count, 1)
                evaluate.assert_not_called()
            self.assertFalse(path.exists())

    def test_gold_new_cases_agree_with_controller(self):
        from lab.intent_cases_v4 import HELDOUT_CASES
        from lab.intent_evaluate import evaluate
        mapping = {case["text"]: case for case in HELDOUT_CASES}
        def reference(text):
            case = mapping[text]
            intent = {k: v[0] for k, v in case["expected_slots"].items()}
            intent.update(evidence={k: intent[k] for k in ("product", "version", "operation")
                                    if intent[k] is not None}, constraints=[], ambiguities=[])
            for key, required in case["expected_nonempty"].items():
                if required:
                    intent[key] = ["synthetic condition"]
            return intent, {}
        report = evaluate(HELDOUT_CASES, parser=reference)
        self.assertEqual(report["passed"], 20)
        self.assertEqual(report["false_match_count"], 0)
