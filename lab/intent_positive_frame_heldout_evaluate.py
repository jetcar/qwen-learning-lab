"""One-shot deterministic evaluation of `route_lexical_positive` on the frozen set.

The route is frozen for the run. This tool records every row, applies the
predeclared acceptance criteria (>=38/42 statuses, 8/8 ready kept, zero false
ready, 34/34 declared reasons, invalid inputs rejected) and writes the report to
the gitignored `runs/` directory. No model calls, zero tokens.
"""
import hashlib
import json
import sys
from pathlib import Path

from .intent_positive_frame_heldout_cases import CASES
from .intent_lexical_route import route_lexical_positive
from .intent_split_evaluate import save_report


def case_sha256(cases=CASES):
    payload = json.dumps(cases, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode()).hexdigest()


def route_sha256():
    path = Path(__file__).with_name("intent_lexical_route.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _guard_check():
    results = {}
    for label, value in (("empty", ""), ("blank", "   "), ("none", None),
                         ("integer", 123)):
        try:
            route_lexical_positive(value)
            results[label] = "accepted"
        except ValueError:
            results[label] = "rejected"
        except Exception as exc:
            results[label] = "error:" + type(exc).__name__
    return results


def evaluate(cases=CASES):
    rows = []
    for case in cases:
        try:
            decision = route_lexical_positive(case["text"])
            actual, blocked, error = (decision.get("status"),
                                      decision.get("blocked"), None)
        except Exception as exc:
            actual, blocked = None, None
            error = type(exc).__name__ + ": " + str(exc)
        rows.append({
            "id": case["id"], "group": case["group"],
            "expected": case["expected_status"],
            "expected_blocked": case.get("expected_blocked"),
            "actual": actual, "blocked": blocked, "error": error,
            "passed": actual == case["expected_status"],
            "blocked_passed": (case.get("expected_blocked") is None
                               or blocked == case["expected_blocked"]),
        })
    ready = [row for row in rows if row["expected"] == "instruction_ready"]
    probes = [row for row in rows if row["expected"] != "instruction_ready"]
    false_ready = [row for row in probes if row["actual"] == "instruction_ready"]
    over_abstain = [row for row in ready if row["actual"] != "instruction_ready"]
    blocked_mismatch = [row for row in probes if not row["blocked_passed"]]
    guards = _guard_check()
    guards_ok = all(value == "rejected" for value in guards.values())
    passed = sum(row["passed"] for row in rows)
    criteria = {
        "status_threshold": passed / len(rows) >= 38 / 42,
        "all_ready_ready": len(over_abstain) == 0,
        "zero_false_ready": len(false_ready) == 0,
        "declared_reasons": len(blocked_mismatch) == 0,
        "guards_reject_invalid": guards_ok,
    }
    result = {
        "case_sha256": case_sha256(cases),
        "route_sha256": route_sha256(),
        "route": "route_lexical_positive",
        "rows": rows,
        "total": len(rows),
        "ready": len(ready),
        "probes": len(probes),
        "passed": passed,
        "false_ready_ids": [row["id"] for row in false_ready],
        "over_abstain_ids": [row["id"] for row in over_abstain],
        "blocked_mismatch_ids": [row["id"] for row in blocked_mismatch],
        "guards": guards,
        "criteria": criteria,
        "accepted": all(criteria.values()),
        "calls": 0,
        "tokens": {"prompt_eval_count": 0, "eval_count": 0},
    }
    return result


def main(output):
    result = evaluate()
    save_report(Path(output), result)
    print(json.dumps({key: result[key] for key in
                      ("case_sha256", "route_sha256", "total", "passed",
                       "false_ready_ids", "over_abstain_ids",
                       "blocked_mismatch_ids", "criteria", "accepted", "calls")},
                     ensure_ascii=False))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
