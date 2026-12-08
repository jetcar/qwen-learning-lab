"""Deterministic wave-3 promotion review for `route_lexical_guarded`.

Runs the frozen route once on the coordinator-authored wave-3 adversarial suite
and records every row. It grants promotion only when all predeclared criteria
hold: every ready case stays ready, no must-abstain case becomes ready, every
regression control returns its expected reason, and invalid inputs raise
`ValueError`. No model calls are made and no route code is changed.
"""
import json
import sys
from pathlib import Path

from .intent_lexical_guarded_promotion_review import evaluate as _evaluate
from .intent_lexical_guarded_wave3_promotion_cases import CASES
from .intent_split_evaluate import save_report


def evaluate(cases=CASES):
    return _evaluate(cases)


def main(output):
    result = evaluate()
    save_report(Path(output), result)
    print(json.dumps({key: result[key] for key in
                      ("total", "passed", "false_ready_ids", "over_abstain_ids",
                       "blocked_mismatch_ids", "promotion", "calls")},
                     ensure_ascii=False))
    return 0 if result["promotion"] == "granted" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
