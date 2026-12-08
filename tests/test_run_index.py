"""Tests for the deterministic append-only runs provenance ledger.

All writes go to temporary directories. The real ``runs/`` directory is never
read or modified: it is gitignored and may contain unrelated local artefacts.
"""
import json
import tempfile
import unittest
from pathlib import Path

from lab.run_index import (
    ENTRY_KEYS,
    append_entry,
    default_index_path,
    read_index,
    validate_entry,
)


def _entry(**overrides):
    entry = {
        "version": 1,
        "run_id": "2026-12-08-dev-run-index",
        "created_utc": "2026-12-08T12:38:00Z",
        "stage": "runs provenance ledger development",
        "route": "none",
        "case_set": "synthetic-unit-tests",
        "case_hash": None,
        "calls": 0,
        "tokens": 0,
        "result": "development",
        "summary": "Synthetic ledger fixture; coordinator-authored only",
        "commit": None,
    }
    entry.update(overrides)
    return entry


class RunIndexTests(unittest.TestCase):
    def test_append_and_read_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "index.jsonl"
            returned = append_entry(_entry(), path)
            self.assertEqual(returned, path)
            self.assertEqual(read_index(path), [_entry()])
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.endswith("\n"))
            self.assertEqual(text.count("\n"), 1)
            payload = json.loads(text)
            self.assertEqual(set(payload), ENTRY_KEYS)
            self.assertEqual(text, json.dumps(
                _entry(), ensure_ascii=False, sort_keys=True, separators=(",", ":")
            ) + "\n")

    def test_append_preserves_existing_bytes_and_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "index.jsonl"
            append_entry(_entry(), path)
            first_line = path.read_bytes().splitlines(keepends=True)[0]
            second = _entry(
                run_id="2026-12-08-dev-run-index-second",
                route="route_lexical_guarded",
                case_hash="a" * 64,
                result="passed",
                summary="Second synthetic fixture",
                commit="0123abc",
            )
            append_entry(second, path)
            lines = path.read_bytes().splitlines(keepends=True)
            self.assertEqual(len(lines), 2)
            self.assertEqual(lines[0], first_line)
            entries = read_index(path)
            self.assertEqual([item["run_id"] for item in entries],
                             ["2026-12-08-dev-run-index",
                              "2026-12-08-dev-run-index-second"])
            self.assertEqual(entries[1], second)

    def test_duplicate_run_id_rejected_on_append_and_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "index.jsonl"
            append_entry(_entry(), path)
            with self.assertRaises(ValueError):
                append_entry(_entry(summary="A different summary"), path)
            with path.open("a", encoding="utf-8", newline="\n") as handle:
                handle.write(json.dumps(_entry(), ensure_ascii=False) + "\n")
            with self.assertRaises(ValueError):
                read_index(path)

    def test_closed_schema_rejects_unknown_missing_and_nested(self):
        for entry in (
            _entry(extra_field="value"),
            {key: value for key, value in _entry().items() if key != "summary"},
            _entry(case_hash={"hash": "a" * 64}),
            _entry(summary=["a"]),
            _entry(stage=12),
            [],
            "entry",
            None,
        ):
            with self.subTest(entry=entry):
                with self.assertRaises(ValueError):
                    validate_entry(entry)

    def test_forbidden_log_and_secret_keys_rejected(self):
        for key in ("prompt", "response", "raw_log", "logs", "text", "messages",
                    "secret", "password", "documents", "answer", "content"):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    validate_entry(_entry(**{key: "anything"}))

    def test_invalid_identifiers_and_values_rejected(self):
        cases = (
            _entry(version=2),
            _entry(version=True),
            _entry(version="1"),
            _entry(run_id="ab"),
            _entry(run_id="UPPER-case"),
            _entry(run_id="-leading-dash"),
            _entry(run_id="a" * 81),
            _entry(route="Route-Guarded"),
            _entry(route="bad route"),
            _entry(created_utc="2026-12-08 12:38:00"),
            _entry(created_utc="2026-13-01T00:00:00Z"),
            _entry(result="passed "),
            _entry(result="success"),
            _entry(case_hash="A" * 64),
            _entry(case_hash="a" * 63),
            _entry(commit="XYZ1234"),
            _entry(commit="abc"),
            _entry(calls=-1),
            _entry(calls=True),
            _entry(calls=1.5),
            _entry(tokens=1_000_000_001),
            _entry(stage=""),
            _entry(stage="stage with\nnewline"),
            _entry(stage="s" * 121),
            _entry(case_set=" "),
            _entry(summary=""),
            _entry(summary="summary with\r\nnewline"),
            _entry(summary="s" * 241),
            _entry(summary="outer whitespace "),
        )
        for entry in cases:
            with self.subTest(entry=entry):
                with self.assertRaises(ValueError):
                    validate_entry(entry)

    def test_validate_returns_independent_copy(self):
        entry = _entry()
        validated = validate_entry(entry)
        validated["summary"] = "mutated"
        validated["calls"] = 99
        self.assertEqual(entry, _entry())
        self.assertIsNot(validated, entry)

    def test_missing_file_reads_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(read_index(Path(tmp) / "absent.jsonl"), [])

    def test_malformed_ledger_lines_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad_json = Path(tmp) / "bad.jsonl"
            bad_json.write_text("{not json\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_index(bad_json)

            blank = Path(tmp) / "blank.jsonl"
            line = json.dumps(_entry(), ensure_ascii=False)
            blank.write_text(line + "\n\n" + line + "\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_index(blank)

            invalid_entry = Path(tmp) / "invalid.jsonl"
            invalid_entry.write_text(
                json.dumps(dict(_entry(), result="ok"), ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                read_index(invalid_entry)

            with self.assertRaises(ValueError):
                append_entry(_entry(), bad_json)

    def test_append_creates_missing_parent_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "deeper" / "index.jsonl"
            append_entry(_entry(), path)
            self.assertTrue(path.is_file())
            self.assertEqual(len(read_index(path)), 1)

    def test_unicode_summary_round_trips(self):
        summary = "Проверено: 12/12 статусов, 0 вызовов модели"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "index.jsonl"
            append_entry(_entry(summary=summary), path)
            self.assertEqual(read_index(path)[0]["summary"], summary)
            self.assertIn(summary, path.read_text(encoding="utf-8"))

    def test_default_path_is_repository_runs_index(self):
        path = default_index_path()
        self.assertEqual(path.name, "index.jsonl")
        self.assertEqual(path.parent.name, "runs")
        self.assertTrue((path.parent.parent / "AGENTS.md").is_file())
        self.assertFalse(str(path).startswith(str(Path(tempfile.gettempdir()))))


if __name__ == "__main__":
    unittest.main()
