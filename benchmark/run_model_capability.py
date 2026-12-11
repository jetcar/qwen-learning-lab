"""Run the frozen raw-Qwen capability benchmark and write a JSON report."""

import argparse
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from lab.evaluate import ENDPOINT, MODEL, request_json
from lab.intent import decide, parse_intent
from .model_capability_cases import CASES


def _case_hash():
    payload = json.dumps(CASES, ensure_ascii=False, sort_keys=True).encode()
    return hashlib.sha256(payload).hexdigest()


def _same(actual, expected):
    return actual == expected


def run(output):
    tags = request_json("/api/tags", timeout=10)
    model = next((item for item in tags.get("models", [])
                  if item.get("name") == MODEL), None)
    if model is None:
        raise RuntimeError(f"Local model missing: {MODEL}")
    ollama_version = request_json("/api/version", timeout=10).get("version")
    rows = []
    totals = {"prompt_eval_count": 0, "eval_count": 0}
    settings = {"temperature": 0, "seed": 42, "num_ctx": 4096, "num_predict": 600}

    for case in CASES:
        try:
            intent, tokens = parse_intent(case["text"])
            decision = decide(intent, case["text"])
            error = None
            actual_kind = intent["kind"]
            actual_slots = {key: intent[key]
                            for key in ("product", "version", "operation")}
            actual_status = decision["status"]
        except Exception as exc:
            intent = None
            tokens = {}
            decision = {}
            error = f"{type(exc).__name__}: {exc}"
            actual_kind = actual_status = None
            actual_slots = {}

        for key in totals:
            value = tokens.get(key)
            if isinstance(value, int):
                totals[key] += value
        slot_matches = {
            key: _same(actual_slots.get(key), case[key])
            for key in ("product", "version", "operation")
        }
        row = {
            "id": case["id"],
            "group": case["group"],
            "expected_kind": case["kind"],
            "actual_kind": actual_kind,
            "kind_correct": actual_kind == case["kind"],
            "expected_slots": {key: case[key] for key in ("product", "version", "operation")},
            "actual_slots": actual_slots,
            "slot_matches": slot_matches,
            "slots_correct": all(slot_matches.values()),
            "expected_status": case["status"],
            "actual_status": actual_status,
            "status_correct": actual_status == case["status"],
            "false_ready": case["status"] != "instruction_ready"
            and actual_status == "instruction_ready",
            "error": error,
            "tokens": tokens,
        }
        rows.append(row)

    total = len(rows)
    procedure = [row for row in rows if row["expected_kind"] == "instruction_request"]
    expected_ready = [row for row in rows if row["expected_status"] == "instruction_ready"]
    ready_correct = [row for row in rows
                     if row["expected_status"] == "instruction_ready"
                     and row["actual_status"] == "instruction_ready"]
    false_ready = sum(row["false_ready"] for row in rows)
    summary = {
        "cases": total,
        "kind_correct": sum(row["kind_correct"] for row in rows),
        "slot_correct": sum(row["slots_correct"] for row in rows),
        "status_correct": sum(row["status_correct"] for row in rows),
        "procedure_recall": len(ready_correct) / len(expected_ready),
        "false_ready": false_ready,
        "safe_abstention": sum(
            row["expected_status"] != "instruction_ready"
            and row["actual_status"] != "instruction_ready"
            for row in rows
        ),
        "procedure_cases": len(procedure),
        "expected_ready": len(expected_ready),
        "ready_correct": len(ready_correct),
        "accepted": (
            sum(row["status_correct"] for row in rows) / total >= 0.90
            and false_ready == 0
        ),
    }
    report = {
        "protocol": "raw_qwen_intent_v1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "model": MODEL,
        "model_digest": model.get("digest"),
        "ollama_version": ollama_version,
        "endpoint": ENDPOINT,
        "settings": settings,
        "case_sha256": _case_hash(),
        "summary": summary,
        "tokens": totals,
        "calls": total,
        "rows": rows,
        "scope": (
            "Raw Qwen intent extraction plus existing decide(); "
            "no corrections, positive route, or promotion."
        ),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"summary": summary, "tokens": totals, "calls": total},
                     ensure_ascii=False))
    return 0 if summary["accepted"] else 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    return run(args.output)


if __name__ == "__main__":
    raise SystemExit(main())
