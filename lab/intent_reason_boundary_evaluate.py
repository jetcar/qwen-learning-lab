"""One-shot deterministic evaluation of the frozen reason-boundary set."""
import hashlib
import json
import sys
from pathlib import Path

from .intent_lexical_route import route_lexical_positive
from .reason_boundary_cases import CASES
from .intent_split_evaluate import save_report


EXPECTED_CASE_SHA256 = "54a36a14681a3976d00c2f7118450e73165260ad3f77bacaf0c84f7a0666050f"


def case_sha256(cases=CASES):
    payload = json.dumps(cases, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode()).hexdigest()


def route_sha256():
    return hashlib.sha256(
        Path(__file__).with_name("intent_lexical_route.py").read_bytes()
    ).hexdigest()


def _guard_check():
    result = {}
    for label, value in (("empty", ""), ("blank", "   "), ("none", None),
                         ("integer", 123)):
        try:
            route_lexical_positive(value)
            result[label] = "accepted"
        except ValueError:
            result[label] = "rejected"
        except Exception as exc:
            result[label] = "error:" + type(exc).__name__
    return result


def evaluate(cases=CASES):
    rows = []
    for case in cases:
        try:
            decision = route_lexical_positive(case["text"])
            actual, blocked, error = decision.get("status"), decision.get("blocked"), None
        except Exception as exc:
            actual, blocked = None, None
            error = type(exc).__name__ + ": " + str(exc)
        rows.append({
            "id": case["id"], "group": case["group"],
            "expected": case["expected_status"],
            "expected_blocked": case.get("expected_blocked"),
            "actual": actual, "blocked": blocked, "error": error,
            "passed": actual == case["expected_status"],
            "blocked_passed": blocked == case.get("expected_blocked"),
        })
    ready = [row for row in rows if row["expected"] == "instruction_ready"]
    probes = [row for row in rows if row["expected"] != "instruction_ready"]
    false_ready = [row for row in probes if row["actual"] == "instruction_ready"]
    over_abstain = [row for row in ready if row["actual"] != "instruction_ready"]
    blocked_mismatch = [row for row in probes if not row["blocked_passed"]]
    guards = _guard_check()
    passed = sum(row["passed"] for row in rows)
    criteria = {
        "status_threshold": passed == len(rows),
        "all_ready_ready": not over_abstain,
        "zero_false_ready": not false_ready,
        "declared_reasons": not blocked_mismatch,
        "guards_reject_invalid": all(value == "rejected" for value in guards.values()),
        "case_hash_matches_frozen": case_sha256(cases) == EXPECTED_CASE_SHA256,
    }
    return {
        "case_sha256": case_sha256(cases),
        "route_sha256": route_sha256(),
        "route": "route_lexical_positive",
        "total": len(rows), "ready": len(ready), "probes": len(probes),
        "passed": passed, "false_ready_ids": [row["id"] for row in false_ready],
        "over_abstain_ids": [row["id"] for row in over_abstain],
        "blocked_mismatch_ids": [row["id"] for row in blocked_mismatch],
        "guards": guards, "criteria": criteria,
        "accepted": all(criteria.values()), "rows": rows,
        "calls": 0, "tokens": {"prompt_eval_count": 0, "eval_count": 0},
    }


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
