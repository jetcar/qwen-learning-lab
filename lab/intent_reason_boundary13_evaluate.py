"""One-shot deterministic evaluator for the reason-precedence boundary-13 set."""

import hashlib
import json
from pathlib import Path

from lab.intent_lexical_route import route_lexical_positive
from lab.intent_reason_boundary13_cases import CASES


EXPECTED_HASH = (
    "ef2b479345668a0c9387ca05a7f16754b184af82b88b9fe6ea8be1208efb5992"
)


def main():
    actual_hash = hashlib.sha256(
        json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()
    if actual_hash != EXPECTED_HASH:
        raise SystemExit(f"case hash mismatch: {actual_hash}")

    rows = []
    for case in CASES:
        result = route_lexical_positive(case["text"])
        rows.append(
            {
                "id": case["id"],
                "expected_status": case["expected_status"],
                "actual_status": result["status"],
                "expected_blocked": case.get("expected_blocked"),
                "actual_blocked": result.get("blocked"),
            }
        )

    invalid = []
    for value in ("", "  ", None, 123):
        try:
            route_lexical_positive(value)
        except ValueError:
            invalid.append(True)
        else:
            invalid.append(False)

    status_matches = sum(
        row["expected_status"] == row["actual_status"] for row in rows
    )
    reason_matches = sum(
        row["expected_blocked"] is None
        or row["expected_blocked"] == row["actual_blocked"]
        for row in rows
    )
    false_ready = sum(
        row["expected_status"] != "instruction_ready"
        and row["actual_status"] == "instruction_ready"
        for row in rows
    )
    report = {
        "case_hash": actual_hash,
        "route": "route_lexical_positive",
        "cases": len(rows),
        "status_matches": status_matches,
        "reason_matches": reason_matches,
        "false_ready": false_ready,
        "invalid_guards": sum(invalid),
        "calls": 0,
        "tokens": 0,
        "mismatches": [
            row
            for row in rows
            if row["expected_status"] != row["actual_status"]
            or (
                row["expected_blocked"] is not None
                and row["expected_blocked"] != row["actual_blocked"]
            )
        ],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    Path("runs/intent-reason-boundary13.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    if not (
        status_matches == 24
        and reason_matches == 24
        and false_ready == 0
        and sum(invalid) == 4
    ):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
