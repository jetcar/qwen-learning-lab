"""One-shot deterministic second promotion review of `route_lexical_positive`.

The route is frozen for the run. This tool records every row, applies the
predeclared promotion criteria (6/6 ready, zero false ready, 10/10 regression
reasons, invalid inputs rejected) and writes the report to the gitignored
`runs/` directory. Probe family reasons are reported for the next stage but do
not by themselves grant promotion. No model calls, zero tokens.
"""
import hashlib
import json
import sys
from pathlib import Path

from .intent_positive_family_promotion_cases import CASES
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
                               or blocked == case.get("expected_blocked")),
        })
    ready = [row for row in rows if row["expected"] == "instruction_ready"]
    controls = [row for row in rows if row["group"] == "regression"]
    probes = [row for row in rows if row["group"] == "probe"]
    false_ready = [row for row in rows
                   if row["expected"] != "instruction_ready"
                   and row["actual"] == "instruction_ready"]
    over_abstain = [row for row in ready if row["actual"] != "instruction_ready"]
    blocked_mismatch = [row for row in controls if not row["blocked_passed"]]
    frames = {}
    for row in probes:
        reason = row["expected_blocked"]
        frames.setdefault(reason, []).append(
            row["actual"] == "instruction_ready")
    guards = _guard_check()
    guards_ok = all(value == "rejected" for value in guards.values())
    criteria = {
        "all_ready_ready": len(over_abstain) == 0,
        "zero_false_ready": len(false_ready) == 0,
        "regression_reasons": len(blocked_mismatch) == 0,
        "guards_reject_invalid": guards_ok,
    }
    result = {
        "case_sha256": case_sha256(cases),
        "route_sha256": route_sha256(),
        "route": "route_lexical_positive",
        "rows": rows,
        "total": len(rows),
        "ready": len(ready),
        "regression_controls": len(controls),
        "probes": len(probes),
        "passed": sum(row["passed"] for row in rows),
        "false_ready_ids": [row["id"] for row in false_ready],
        "over_abstain_ids": [row["id"] for row in over_abstain],
        "blocked_mismatch_ids": [row["id"] for row in blocked_mismatch],
        "probe_frames": frames,
        "guards": guards,
        "criteria": criteria,
        "promotion": "granted" if all(criteria.values()) else "denied",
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
                       "blocked_mismatch_ids", "promotion", "calls")},
                     ensure_ascii=False))
    return 0 if result["promotion"] == "granted" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
