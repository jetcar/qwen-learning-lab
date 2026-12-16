"""Single-pass, exception-safe evaluator for the frozen boundary-49 set."""
import hashlib
import json
from pathlib import Path
import sys

from .intent_lexical_route import route_lexical_positive
from .intent_reason_boundary49_cases import CASES
from .intent_split_evaluate import save_report


def _call(route, value):
    try:
        decision = route(value)
        return decision.get("status"), decision.get("blocked"), None
    except Exception as exc:
        return None, None, f"{type(exc).__name__}: {exc}"


def evaluate(cases=CASES, route=route_lexical_positive):
    rows = []
    for case in cases:
        actual, blocked, error = _call(route, case["text"])
        rows.append({
            "id": case["id"], "group": case["group"],
            "expected": case["expected_status"],
            "expected_blocked": case.get("expected_blocked"),
            "actual": actual, "blocked": blocked, "error": error,
            "passed": actual == case["expected_status"],
            "blocked_passed": blocked == case.get("expected_blocked"),
        })

    guards = {}
    for label, value in (("empty", ""), ("blank", "   "), ("none", None), ("integer", 123)):
        try:
            route(value)
        except ValueError:
            guards[label] = "rejected"
        except Exception as exc:
            guards[label] = "error:" + type(exc).__name__
        else:
            guards[label] = "accepted"

    ready = [row for row in rows if row["expected"] == "instruction_ready"]
    false_ready = [row for row in rows if row["expected"] != "instruction_ready" and row["actual"] == "instruction_ready"]
    result = {
        "case_sha256": hashlib.sha256(json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest(),
        "route_sha256": hashlib.sha256(Path(__file__).with_name("intent_lexical_route.py").read_bytes()).hexdigest(),
        "route": "route_lexical_positive", "rows": rows, "total": len(rows),
        "passed": sum(row["passed"] for row in rows),
        "false_ready_ids": [row["id"] for row in false_ready],
        "over_abstain_ids": [row["id"] for row in ready if row["actual"] != "instruction_ready"],
        "blocked_mismatch_ids": [row["id"] for row in rows if not row["blocked_passed"]],
        "guards": guards, "calls": len(rows) + len(guards),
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


if __name__ == "__main__":
    result = evaluate()
    save_report(Path(sys.argv[1]), result)
    print(json.dumps({
        key: result[key]
        for key in ("case_sha256", "route_sha256", "passed", "false_ready_ids",
                    "over_abstain_ids", "blocked_mismatch_ids", "guards",
                    "criteria", "accepted", "calls")
    }, ensure_ascii=False))
    raise SystemExit(0 if result["accepted"] else 1)
