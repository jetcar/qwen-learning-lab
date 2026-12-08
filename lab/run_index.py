"""Deterministic append-only provenance ledger for verified stages.

``runs/`` is gitignored and holds local artefacts, so the ledger is a local
bookkeeping aid, not model memory. An entry is a short summary of what a stage
verified: no prompts, responses, raw logs, secrets, documents or free-form
nested data. The schema is closed and flat; appending writes exactly one compact
JSON line and never rewrites earlier bytes.
"""
import datetime
import json
import re
from pathlib import Path

SCHEMA_VERSION = 1
RESULTS = {"development", "passed", "failed", "denied"}
ENTRY_KEYS = {
    "version", "run_id", "created_utc", "stage", "route", "case_set",
    "case_hash", "calls", "tokens", "result", "summary", "commit",
}
FORBIDDEN_KEYS = {
    "prompt", "prompts", "response", "responses", "raw", "raw_log",
    "raw_logs", "log", "logs", "text", "texts", "message", "messages",
    "secret", "secrets", "password", "passwords", "document", "documents",
    "doc", "docs", "answer", "answers", "completion", "completions",
    "content", "contents", "history", "transcript", "transcripts",
}
_RUN_ID_RE = re.compile(r"[a-z0-9][a-z0-9._-]{2,79}\Z")
_ROUTE_RE = re.compile(r"(?:none|[a-z0-9_]{3,64})\Z")
_HASH_RE = re.compile(r"[0-9a-f]{64}\Z")
_COMMIT_RE = re.compile(r"[0-9a-f]{7,40}\Z")
_UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z\Z")
_MAX_COUNT = 1_000_000_000
_CONTROL = set("\r\n\t\x0b\x0c")


def default_index_path():
    """Return the repository ``runs/index.jsonl`` path without touching it."""
    return Path(__file__).resolve().parent.parent / "runs" / "index.jsonl"


def _text(value, field, limit):
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a string")
    if not value or len(value) > limit:
        raise ValueError(f"{field} must be 1..{limit} characters")
    if value != value.strip():
        raise ValueError(f"{field} must not have outer whitespace")
    if any(char in _CONTROL or ord(char) < 32 for char in value):
        raise ValueError(f"{field} must be a single line of printable text")
    return value


def _count(value, field):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be an integer")
    if not 0 <= value <= _MAX_COUNT:
        raise ValueError(f"{field} must be 0..{_MAX_COUNT}")
    return value


def _utc(value):
    if not isinstance(value, str) or not _UTC_RE.match(value):
        raise ValueError("created_utc must look like 2026-12-08T12:38:00Z")
    try:
        datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError as exc:
        raise ValueError("created_utc must be a real UTC timestamp") from exc
    return value


def validate_entry(entry):
    """Validate one ledger entry and return an independent copy.

    Rejects unknown top-level keys, any key or value that looks like a raw log
    or secret field, non-scalar values, out-of-range counts and malformed
    identifiers. No entry may carry tool, plan or permission data either.
    """
    if not isinstance(entry, dict):
        raise ValueError("Ledger entry must be an object")
    forbidden = {key for key in entry
                 if isinstance(key, str) and key.casefold() in FORBIDDEN_KEYS}
    if forbidden:
        raise ValueError(f"Ledger entry may not store {sorted(forbidden)}")
    missing = ENTRY_KEYS - set(entry)
    extra = set(entry) - ENTRY_KEYS
    if missing or extra:
        raise ValueError(
            f"Ledger entry fields mismatch: missing={sorted(missing)} extra={sorted(extra)}"
        )
    for key in ENTRY_KEYS:
        value = entry[key]
        if isinstance(value, (dict, list, tuple, set)):
            raise ValueError(f"{key} must be a scalar value")

    if entry["version"] != SCHEMA_VERSION or isinstance(entry["version"], bool):
        raise ValueError(f"version must be {SCHEMA_VERSION}")
    run_id = entry["run_id"]
    if not isinstance(run_id, str) or not _RUN_ID_RE.match(run_id):
        raise ValueError(
            "run_id must be 3..80 lowercase letters, digits, dots, dashes or underscores"
        )
    _utc(entry["created_utc"])
    if not isinstance(entry["route"], str) or not _ROUTE_RE.match(entry["route"]):
        raise ValueError("route must be 'none' or 3..64 lowercase letters, digits or underscores")
    _text(entry["stage"], "stage", 120)
    _text(entry["case_set"], "case_set", 80)
    case_hash = entry["case_hash"]
    if case_hash is not None:
        if not isinstance(case_hash, str) or not _HASH_RE.match(case_hash):
            raise ValueError("case_hash must be null or 64 lowercase hex characters")
    _count(entry["calls"], "calls")
    _count(entry["tokens"], "tokens")
    if entry["result"] not in RESULTS:
        raise ValueError(f"result must be one of {sorted(RESULTS)}")
    _text(entry["summary"], "summary", 240)
    commit = entry["commit"]
    if commit is not None:
        if not isinstance(commit, str) or not _COMMIT_RE.match(commit):
            raise ValueError("commit must be null or 7..40 lowercase hex characters")
    return json.loads(json.dumps(entry, ensure_ascii=False))


def read_index(path=None):
    """Validate and return every ledger line in file order.

    A missing file is an empty ledger. Blank lines, malformed JSON, invalid
    entries and duplicate run ids raise ``ValueError`` instead of being skipped.
    """
    path = Path(path) if path is not None else default_index_path()
    if not path.exists():
        return []
    entries = []
    seen = set()
    try:
        handle = path.open("r", encoding="utf-8", newline="")
    except OSError as exc:
        raise ValueError(f"Cannot read ledger {path}: {exc}") from exc
    with handle:
        for number, raw in enumerate(handle, 1):
            line = raw.rstrip("\r\n")
            if not line:
                raise ValueError(f"Blank ledger line at {path}:{number}")
            try:
                payload = json.loads(line)
            except ValueError as exc:
                raise ValueError(f"Invalid ledger line at {path}:{number}: {exc}") from exc
            entry = validate_entry(payload)
            if entry["run_id"] in seen:
                raise ValueError(f"Duplicate run_id {entry['run_id']!r} at {path}:{number}")
            seen.add(entry["run_id"])
            entries.append(entry)
    return entries


def append_entry(entry, path=None):
    """Validate and append one entry as a single compact JSON line.

    Existing bytes are never rewritten. A duplicate ``run_id`` or an already
    malformed ledger is rejected before anything is written. Returns the path.
    """
    path = Path(path) if path is not None else default_index_path()
    validated = validate_entry(entry)
    existing = read_index(path) if path.exists() else []
    if any(stored["run_id"] == validated["run_id"] for stored in existing):
        raise ValueError(f"Duplicate run_id: {validated['run_id']}")
    line = json.dumps(
        validated, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
    except OSError as exc:
        raise ValueError(f"Cannot append to ledger {path}: {exc}") from exc
    return path
