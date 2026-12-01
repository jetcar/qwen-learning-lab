"""Measure classifier errors separately from extraction and controller errors."""
import argparse
import hashlib
import json
from pathlib import Path

from .evaluate import MODEL, request_json
from .intent_split import CLASSIFIER_SYSTEM, CLASSIFIER_SCHEMA, classify_intent, TOKEN_KEYS
from .intent_split_evaluate import save_report


def evaluate(cases, classify=classify_intent):
    rows = []
    totals = dict.fromkeys(TOKEN_KEYS, 0)
    unavailable = dict.fromkeys(TOKEN_KEYS, 0)
    for case in cases:
        row = {"id": case["id"], "group": case["group"], "expected": case["expected_kind"],
               "actual": None, "error": None, "error_category": None}
        usage = {}
        try:
            row["actual"], usage = classify(case["text"])
            if row["actual"] not in ("instruction_request", "other"):
                raise ValueError("Invalid class")
        except ValueError as exc:
            row.update(error=str(exc), error_category="parse_or_schema", actual=None)
            usage = getattr(exc, "tokens", usage)
        except (RuntimeError, OSError) as exc:
            row.update(error=str(exc), error_category="infrastructure", actual=None)
            usage = getattr(exc, "tokens", usage)
        for key in TOKEN_KEYS:
            value = usage.get(key)
            if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                totals[key] += value
            else:
                unavailable[key] += 1
        row["passed"] = row["actual"] == row["expected"]
        rows.append(row)
    confusion = {expected: {actual: sum(r["expected"] == expected and r["actual"] == actual for r in rows)
                           for actual in ("instruction_request", "other", None)}
                 for expected in ("instruction_request", "other")}
    passed = sum(r["passed"] for r in rows)
    false_help = confusion["other"]["instruction_request"]
    return {"total": len(rows), "passed": passed, "confusion": confusion,
            "accepted": bool(rows) and passed / len(rows) >= .9 and false_help == 0,
            "threshold": {"accuracy": .9, "max_false_help": 0},
            "tokens": totals, "token_counts_unavailable": unavailable, "attempts": rows,
            "case_set_sha256": hashlib.sha256(json.dumps(cases, ensure_ascii=False, sort_keys=True).encode()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Report exists; choose a fresh path")
    tags = request_json("/api/tags", timeout=10)
    if not any(m.get("name") == MODEL for m in tags.get("models", [])):
        raise RuntimeError("Local model missing")
    from .intent_classification_cases import CASES
    result = evaluate(CASES)
    result["configuration"] = {"model": MODEL, "prompt_sha256": hashlib.sha256(CLASSIFIER_SYSTEM.encode()).hexdigest(),
        "schema": CLASSIFIER_SCHEMA, "temperature": 0, "seed": 42, "num_ctx": 4096, "num_predict": 60}
    save_report(args.output, result)
    print(json.dumps({k: v for k, v in result.items() if k not in ("attempts", "configuration")}))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
