"""Coordinator-authored corrections for extracted intent slots.

The store is external to Qwen: an entry records a correction that the
coordinator has verified from observed failures. ``candidate`` entries are an
audit trail only and are never applied; only ``verified`` entries with
``post_normalize`` usage can be applied, and only to the existing intent slots.
No entry can add tools, plans, permissions, commands, or actions.
"""
import copy
import json
from pathlib import Path

SCHEMA_VERSION = 1
INTENT_FIELDS = {
    "kind", "product", "version", "operation",
    "constraints", "ambiguities", "evidence",
}
CORRECTABLE_FIELDS = {"kind", "product", "version", "operation"}
SCOPE_FIELDS = CORRECTABLE_FIELDS
KINDS = {"instruction_request", "other"}
STATUSES = {"candidate", "verified"}
USAGES = {"post_normalize", "few_shot"}
_ENTRY_KEYS = {"id", "status", "scope", "trigger", "change", "usage", "evidence"}
_FORBIDDEN_KEYS = {
    "tool", "tools", "plan", "plans", "permission", "permissions",
    "action", "actions", "command", "commands",
}
_ID_PATTERN_TEXT = "id must be 3..64 lowercase letters, digits or hyphens"


def _is_text(value, limit):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= limit


def _check_id(value):
    if not _is_text(value, 64) or not 3 <= len(value) <= 64:
        raise ValueError(_ID_PATTERN_TEXT)
    if any(char not in "abcdefghijklmnopqrstuvwxyz0123456789-" for char in value):
        raise ValueError(_ID_PATTERN_TEXT)
    if value[0] == "-":
        raise ValueError(_ID_PATTERN_TEXT)


def _check_slot_value(value, field, limit=200):
    if field == "kind":
        if value not in KINDS:
            raise ValueError("Invalid kind value")
        return
    if value is None:
        return
    if not _is_text(value, limit):
        raise ValueError(f"Invalid {field} value")


def _check_keys(value, expected, label):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    unknown = set(value) - expected
    if unknown:
        raise ValueError(f"Unsupported {label} fields: {sorted(unknown)}")


def _check_exact_keys(value, expected, label):
    _check_keys(value, expected, label)
    missing = set(expected) - set(value)
    if missing:
        raise ValueError(f"Missing {label} fields: {sorted(missing)}")


def _find_forbidden_keys(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(key, str) and key.casefold() in _FORBIDDEN_KEYS:
                return key
            found = _find_forbidden_keys(item)
            if found is not None:
                return found
    elif isinstance(value, list):
        for item in value:
            found = _find_forbidden_keys(item)
            if found is not None:
                return found
    return None


def validate_entry(entry):
    """Validate one correction entry and return an independent copy.

    The schema is deliberately closed: unknown fields at any level, a
    non-correctable field, or an entry without literal evidence is rejected.
    """
    if not isinstance(entry, dict):
        raise ValueError("Correction entry must be an object")
    forbidden = _find_forbidden_keys(entry)
    if forbidden is not None:
        raise ValueError(f"Correction may not add {forbidden!r}")
    if set(entry) != _ENTRY_KEYS:
        missing = _ENTRY_KEYS - set(entry)
        extra = set(entry) - _ENTRY_KEYS
        raise ValueError(f"Correction fields mismatch: missing={sorted(missing)} extra={sorted(extra)}")

    _check_id(entry["id"])
    if entry["status"] not in STATUSES:
        raise ValueError("Invalid correction status")
    if entry["usage"] not in USAGES:
        raise ValueError("Invalid correction usage")

    scope = entry["scope"]
    _check_keys(scope, SCOPE_FIELDS, "scope")
    if not scope:
        raise ValueError("scope must constrain at least one intent slot")
    for field, value in scope.items():
        _check_slot_value(value, field)

    trigger = entry["trigger"]
    _check_exact_keys(trigger, {"text_contains"}, "trigger")
    if not _is_text(trigger["text_contains"], 200):
        raise ValueError("trigger.text_contains must be 1..200 characters")

    change = entry["change"]
    _check_exact_keys(change, {"field", "from", "to"}, "change")
    field = change["field"]
    if field not in CORRECTABLE_FIELDS:
        raise ValueError("Correction may only change an intent slot")
    _check_slot_value(change["from"], field)
    _check_slot_value(change["to"], field)
    if change["from"] == change["to"]:
        raise ValueError("Correction from and to must differ")

    evidence = entry["evidence"]
    _check_exact_keys(evidence, {"source", "cases"}, "evidence")
    if not _is_text(evidence["source"], 500):
        raise ValueError("evidence.source must be 1..500 characters")
    cases = evidence["cases"]
    if not isinstance(cases, list) or not 1 <= len(cases) <= 20:
        raise ValueError("evidence.cases must contain 1..20 observations")
    for case in cases:
        if not _is_text(case, 200):
            raise ValueError("evidence.cases entries must be 1..200 characters")

    return json.loads(json.dumps(entry, ensure_ascii=False))


def _same(left, right):
    if left is None or right is None:
        return left is None and right is None
    if isinstance(left, str) and isinstance(right, str):
        return left.casefold() == right.casefold()
    return False


def _scope_matches(scope, intent):
    return all(_same(intent.get(field), expected)
               for field, expected in scope.items())


def apply_corrections(intent, text, entries):
    """Apply verified post-normalization corrections in list order.

    Returns ``(corrected_intent, applied_ids)``. The input intent is not
    mutated, unknown intent fields are rejected, and only the four existing
    slots can change. Evidence stays as the original literal source; a verified
    correction is external coordinator knowledge, so the corrected value is not
    re-validated as a literal span. Candidate and ``few_shot`` entries are
    ignored.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Request must contain text")
    if not isinstance(intent, dict):
        raise ValueError("Intent must be an object")
    unknown = set(intent) - INTENT_FIELDS
    if unknown:
        raise ValueError(f"Intent contains unsupported fields: {sorted(unknown)}")
    if not isinstance(entries, (list, tuple)):
        raise ValueError("Corrections must be a sequence")

    corrected = copy.deepcopy(intent)
    applied = []
    for entry in entries:
        entry = validate_entry(entry)
        if entry["status"] != "verified" or entry["usage"] != "post_normalize":
            continue
        if not _scope_matches(entry["scope"], corrected):
            continue
        if entry["trigger"]["text_contains"].casefold() not in text.casefold():
            continue
        change = entry["change"]
        current = corrected.get(change["field"])
        if not _same(current, change["from"]) or _same(current, change["to"]):
            continue
        corrected[change["field"]] = change["to"]
        applied.append(entry["id"])
    return corrected, applied


def load_entries(directory=None):
    """Load and validate every ``*.json`` correction entry in a directory.

    The default directory is ``knowledge/understanding/entries`` next to the
    package. Files are read in sorted name order so application order is
    deterministic. Duplicate ids are rejected.
    """
    if directory is None:
        directory = (Path(__file__).resolve().parent.parent
                     / "knowledge" / "understanding" / "entries")
    path = Path(directory)
    if not path.is_dir():
        raise ValueError(f"Correction directory not found: {path}")
    entries = []
    ids = set()
    for file_path in sorted(path.glob("*.json")):
        try:
            payload = json.loads(file_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise ValueError(f"Invalid correction file {file_path}: {exc}") from exc
        entry = validate_entry(payload)
        if entry["id"] in ids:
            raise ValueError(f"Duplicate correction id: {entry['id']}")
        ids.add(entry["id"])
        entries.append(entry)
    return entries
