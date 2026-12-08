"""Tests for the external coordinator-authored understanding-correction store.

The store is not wired into default routing. These tests verify strict scope,
candidate-only audit entries, closed-schema validation, and non-expansion.
"""
import json
import tempfile
import unittest
from pathlib import Path

from lab.intent_corrections import (
    INTENT_FIELDS,
    apply_corrections,
    load_entries,
    validate_entry,
)

ROOT = Path(__file__).resolve().parent.parent


def _intent(**overrides):
    intent = {
        "kind": "instruction_request",
        "product": "ExampleApp",
        "version": "2",
        "operation": "выгрузка",
        "constraints": [],
        "ambiguities": [],
        "evidence": {
            "product": "ExampleApp",
            "version": "2",
            "operation": "выгрузка",
        },
    }
    intent.update(overrides)
    return intent


def _entry(**overrides):
    entry = {
        "id": "test-export-synonym",
        "status": "verified",
        "scope": {"kind": "instruction_request", "product": "ExampleApp"},
        "trigger": {"text_contains": "выгруз"},
        "change": {"field": "operation", "from": "выгрузка", "to": "экспорт"},
        "usage": "post_normalize",
        "evidence": {
            "source": "Synthetic unit-test fixture",
            "cases": ["fixture-1"],
        },
    }
    entry.update(overrides)
    return entry


class CorrectionStoreTests(unittest.TestCase):
    def test_store_has_three_candidate_entries(self):
        entries = load_entries()
        self.assertEqual(len(entries), 3)
        self.assertEqual(
            {entry["id"] for entry in entries},
            {
                "export-synonym-vygruzka",
                "inflected-cancellation-not-request",
                "inflected-export-operation",
            },
        )
        for entry in entries:
            self.assertEqual(entry["status"], "candidate")
            self.assertEqual(entry["usage"], "post_normalize")

    def test_schema_file_is_closed_json(self):
        schema = json.loads(
            (ROOT / "knowledge" / "understanding" / "schema.json")
            .read_text(encoding="utf-8")
        )
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(
            set(schema["required"]),
            {"id", "status", "scope", "trigger", "change", "usage", "evidence"},
        )
        self.assertEqual(set(schema["properties"]["change"]["properties"]["field"]["enum"]),
                         {"kind", "product", "version", "operation"})
        self.assertFalse(schema["properties"]["scope"]["additionalProperties"])
        self.assertFalse(schema["properties"]["trigger"]["additionalProperties"])
        self.assertFalse(schema["properties"]["change"]["additionalProperties"])
        self.assertFalse(schema["properties"]["evidence"]["additionalProperties"])

    def test_verified_entry_applies_inside_scope(self):
        intent = _intent()
        original = json.loads(json.dumps(intent))
        corrected, applied = apply_corrections(
            intent,
            "Как выполнить выгрузку отчётов в ExampleApp 2?",
            [_entry()],
        )
        self.assertEqual(corrected["operation"], "экспорт")
        self.assertEqual(applied, ["test-export-synonym"])
        self.assertEqual(intent, original)
        self.assertEqual(corrected["evidence"], intent["evidence"])

    def test_scope_matching_is_case_insensitive_for_slots(self):
        corrected, applied = apply_corrections(
            _intent(),
            "Выгрузка отчётов",
            [_entry(scope={"product": "exampleapp"})],
        )
        self.assertEqual(corrected["operation"], "экспорт")
        self.assertEqual(applied, ["test-export-synonym"])

    def test_mismatched_scope_or_trigger_does_not_apply(self):
        intent = _intent()
        cases = (
            (_entry(scope={"product": "NorthwindApp"}), "Как выполнить выгрузку?"),
            (_entry(scope={"version": "1"}), "Как выполнить выгрузку?"),
            (_entry(scope={"kind": "other"}), "Как выполнить выгрузку?"),
            (_entry(), "Как включить экспорт в ExampleApp 2?"),
            (_entry(change={"field": "operation", "from": "выгрузку", "to": "экспорт"}),
             "Как выполнить выгрузку?"),
            (_entry(change={"field": "operation", "from": None, "to": "экспорт"}),
             "Как выполнить выгрузку?"),
        )
        for entry, text in cases:
            corrected, applied = apply_corrections(intent, text, [entry])
            self.assertEqual(corrected, intent)
            self.assertEqual(applied, [])

    def test_candidate_entries_are_never_applied(self):
        entries = load_entries()
        cases = (
            (_intent(), "Как выполнить выгрузку отчётов в ExampleApp 2?"),
            (_intent(), "Отмените, пожалуйста, заявку на экспорт."),
            (_intent(operation="экспорта"),
             "Как включить экспорт в ExampleApp 2?"),
        )
        for intent, text in cases:
            corrected, applied = apply_corrections(intent, text, entries)
            self.assertEqual(corrected, intent)
            self.assertEqual(applied, [])

    def test_few_shot_usage_is_ignored_by_post_normalizer(self):
        corrected, applied = apply_corrections(
            _intent(),
            "Как выполнить выгрузку отчётов?",
            [_entry(usage="few_shot")],
        )
        self.assertEqual(corrected, _intent())
        self.assertEqual(applied, [])

    def test_multiple_entries_apply_in_order(self):
        first = _entry()
        second = _entry(
            id="test-export-canonical",
            change={"field": "operation", "from": "экспорт", "to": "экспорт данных"},
        )
        corrected, applied = apply_corrections(
            _intent(), "Как выполнить выгрузку?", [first, second]
        )
        self.assertEqual(corrected["operation"], "экспорт данных")
        self.assertEqual(applied, ["test-export-synonym", "test-export-canonical"])

    def test_entry_cannot_add_tools_plans_or_permissions(self):
        for key in ("tools", "plan", "plans", "permissions", "actions", "command"):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    validate_entry(_entry(**{key: []}))
        with self.assertRaises(ValueError):
            validate_entry(_entry(change={"field": "tools", "from": "a", "to": "b"}))
        with self.assertRaises(ValueError):
            validate_entry(_entry(scope={"tools": []}))
        with self.assertRaises(ValueError):
            validate_entry(_entry(change={"field": "kind", "from": "instruction_request",
                                          "to": "use_tool"}))

    def test_evidence_is_required(self):
        for evidence in (
            None,
            {},
            {"source": "", "cases": ["fixture-1"]},
            {"source": "Synthetic", "cases": []},
            {"source": "Synthetic", "cases": [""]},
        ):
            with self.subTest(evidence=evidence):
                entry = _entry()
                if evidence is None:
                    del entry["evidence"]
                else:
                    entry["evidence"] = evidence
                with self.assertRaises(ValueError):
                    validate_entry(entry)

    def test_malformed_entries_are_rejected(self):
        malformed = (
            _entry(status="applied"),
            _entry(usage="runtime"),
            _entry(id="Bad ID"),
            _entry(id="ab"),
            _entry(scope={}),
            _entry(scope={"kind": "tool_request"}),
            _entry(trigger={"text_contains": ""}),
            _entry(change={"field": "operation", "from": "a", "to": "a"}),
            _entry(change={"field": "operation", "from": "a", "to": ""}),
            _entry(evidence={"source": "Synthetic", "cases": ["fixture-1"], "x": 1}),
        )
        for entry in malformed:
            with self.subTest(entry=entry):
                with self.assertRaises(ValueError):
                    validate_entry(entry)

    def test_apply_rejects_unknown_intent_fields(self):
        intent = _intent(tools=["shell"])
        with self.assertRaises(ValueError):
            apply_corrections(intent, "Выгрузка", [_entry()])

    def test_apply_rejects_invalid_inputs(self):
        for intent, text, entries in (
            (None, "Выгрузка", [_entry()]),
            (_intent(), "", [_entry()]),
            (_intent(), "Выгрузка", "not-a-sequence"),
            (_intent(), "Выгрузка", [None]),
        ):
            with self.subTest(intent=intent, text=text, entries=entries):
                with self.assertRaises(ValueError):
                    apply_corrections(intent, text, entries)

    def test_output_never_expands_the_intent_contract(self):
        corrected, applied = apply_corrections(
            _intent(),
            "Как выполнить выгрузку отчётов?",
            [_entry()],
        )
        self.assertEqual(set(corrected), set(_intent()))
        self.assertLessEqual(set(corrected), INTENT_FIELDS)
        for forbidden in ("tools", "plan", "plans", "permissions", "actions", "command"):
            self.assertNotIn(forbidden, corrected)
        self.assertEqual(applied, ["test-export-synonym"])

    def test_loader_rejects_bad_files_and_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "a.json").write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_entries(directory)

        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            payload = json.dumps(_entry(), ensure_ascii=False)
            (directory / "a.json").write_text(payload, encoding="utf-8")
            (directory / "b.json").write_text(payload, encoding="utf-8")
            with self.assertRaises(ValueError):
                load_entries(directory)


if __name__ == "__main__":
    unittest.main()
