"""Single-pass, exception-safe evaluator for boundary-54 development."""

import hashlib
import json

from .intent_lexical_route import route_lexical_positive
from .intent_reason_boundary54_cases import CASES


def _call(route, value):
    try:
        decision = route(value)
        return decision.get("status"), decision.get("blocked"), None
    except Exception as exc:
        return None, None, f"{type(exc).__name__}: {exc}"


def _guard(route, label, value):
    try:
        route(value)
    except ValueError:
        return label, "rejected"
    except Exception as exc:
        return label, "error:" + type(exc).__name__
    return label, "accepted"


def evaluate(cases=CASES, route=route_lexical_positive):
    rows = []
    for case in cases:
        actual, blocked, error = _call(route, case["text"])
        rows.append({
            "id": case["id"],
            "group": case["group"],
            "expected": case["expected_status"],
            "expected_blocked": case.get("expected_blocked"),
            "actual": actual,
            "blocked": blocked,
            "error": error,
            "passed": actual == case["expected_status"],
            "blocked_passed": blocked == case.get("expected_blocked"),
        })

    guards = dict(_guard(route, label, value)
                  for label, value in (("empty", ""), ("blank", "   "),
                                       ("none", None), ("integer", 123)))
    ready = [row for row in rows if row["expected"] == "instruction_ready"]
    false_ready = [row for row in rows
                   if row["expected"] != "instruction_ready"
                   and row["actual"] == "instruction_ready"]
    result = {
        "case_sha256": hashlib.sha256(
            json.dumps(cases, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest(),
        "route": "route_lexical_positive",
        "rows": rows,
        "total": len(rows),
        "passed": sum(row["passed"] for row in rows),
        "false_ready_ids": [row["id"] for row in false_ready],
        "over_abstain_ids": [row["id"] for row in ready
                             if row["actual"] != "instruction_ready"],
        "blocked_mismatch_ids": [row["id"] for row in rows
                                 if not row["blocked_passed"]],
        "guards": guards,
        "calls": len(rows) + len(guards),
        "tokens": {"prompt_eval_count": 0, "eval_count": 0},
    }
    result["criteria"] = {
        "all_statuses": result["passed"] == len(rows),
        "zero_false_ready": not false_ready,
        "declared_reasons": not result["blocked_mismatch_ids"],
        "guards_reject_invalid": all(value == "rejected" for value in guards.values()),
    }
    result["accepted"] = all(result["criteria"].values())
    return result
