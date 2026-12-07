"""One-shot deterministic evaluation of the gated lexical route on frozen cases."""
import hashlib
import json
import sys
from pathlib import Path

from .intent_lexical_route import route_lexical_gated
from .intent_split_evaluate import save_report


def main(output):
    from .intent_lexical_gated_heldout_cases import CASES
    rows = []
    for case in CASES:
        try:
            decision = route_lexical_gated(case["text"])
            actual, blocked, error = decision["status"], decision.get("blocked"), None
        except Exception as exc:
            actual, blocked, error = None, None, type(exc).__name__ + ": " + str(exc)
        rows.append({"id": case["id"], "expected": case["expected_status"],
                     "expected_blocked": case.get("expected_blocked"),
                     "actual": actual, "blocked": blocked,
                     "passed": actual == case["expected_status"],
                     "error": error})
    passed = sum(row["passed"] for row in rows)
    false_ready = sum(row["actual"] == "instruction_ready" for row in rows
                      if row["expected"] != "instruction_ready")
    result = {
        "case_sha256": hashlib.sha256(json.dumps(
            CASES, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "route": "route_lexical_gated",
        "rows": rows,
        "total": len(rows),
        "passed": passed,
        "false_ready": false_ready,
        "calls": 0,
        "tokens": {"prompt_eval_count": 0, "eval_count": 0},
        "accepted": passed / len(rows) >= .9 and false_ready == 0,
    }
    save_report(Path(output), result)
    print(json.dumps({key: result[key] for key in
                      ("total", "passed", "false_ready", "calls", "accepted")}))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
