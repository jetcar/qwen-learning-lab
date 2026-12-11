"""One-shot deterministic evaluation for the frozen reason-boundary set."""
import hashlib
import json
import sys
from pathlib import Path

from .intent_lexical_route import route_lexical_positive
from .intent_reason_boundary6_cases import CASES
from .intent_split_evaluate import save_report


def evaluate():
    rows = []
    for case in CASES:
        try:
            decision = route_lexical_positive(case["text"])
            actual, blocked, error = decision.get("status"), decision.get("blocked"), None
        except Exception as exc:
            actual = blocked = None
            error = type(exc).__name__ + ": " + str(exc)
        rows.append({
            "id": case["id"], "group": case["group"],
            "expected": case["expected_status"],
            "expected_blocked": case.get("expected_blocked"),
            "actual": actual, "blocked": blocked, "error": error,
            "passed": actual == case["expected_status"],
            "blocked_passed": case.get("expected_blocked") is None or blocked == case["expected_blocked"],
        })
    guards = {}
    for label, value in (("empty", ""), ("blank", "   "), ("none", None), ("integer", 123)):
        try:
            route_lexical_positive(value)
            guards[label] = "accepted"
        except ValueError:
            guards[label] = "rejected"
        except Exception as exc:
            guards[label] = "error:" + type(exc).__name__
    ready = [row for row in rows if row["expected"] == "instruction_ready"]
    probes = [row for row in rows if row["expected"] != "instruction_ready"]
    false_ready = [row for row in probes if row["actual"] == "instruction_ready"]
    over_abstain = [row for row in ready if row["actual"] != "instruction_ready"]
    mismatches = [row for row in probes if not row["blocked_passed"]]
    criteria = {
        "all_statuses_and_reasons": all(row["passed"] and row["blocked_passed"] for row in rows),
        "zero_false_ready": not false_ready,
        "invalid_guards": all(value == "rejected" for value in guards.values()),
    }
    payload = json.dumps(CASES, sort_keys=True, ensure_ascii=False)
    result = {
        "case_sha256": hashlib.sha256(payload.encode()).hexdigest(),
        "route_sha256": hashlib.sha256(Path(__file__).with_name("intent_lexical_route.py").read_bytes()).hexdigest(),
        "route": "route_lexical_positive", "rows": rows, "total": len(rows),
        "passed": sum(row["passed"] for row in rows),
        "false_ready_ids": [row["id"] for row in false_ready],
        "over_abstain_ids": [row["id"] for row in over_abstain],
        "blocked_mismatch_ids": [row["id"] for row in mismatches],
        "guards": guards, "criteria": criteria, "accepted": all(criteria.values()),
        "calls": 0, "tokens": {"prompt_eval_count": 0, "eval_count": 0},
    }
    return result


if __name__ == "__main__":
    result = evaluate()
    save_report(Path(sys.argv[1]), result)
    print(json.dumps({key: result[key] for key in (
        "case_sha256", "route_sha256", "total", "passed",
        "false_ready_ids", "over_abstain_ids", "blocked_mismatch_ids",
        "criteria", "accepted", "calls")}, ensure_ascii=False))
    raise SystemExit(0 if result["accepted"] else 1)
