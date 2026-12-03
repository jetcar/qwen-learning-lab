"""Evaluate fresh outcome/actor extraction against the semantic baseline."""
import hashlib
import json
from pathlib import Path

from .intent_actor import extract
from .intent_actor_controller import classify_fields
from .intent_classification_evaluate import evaluate
from .intent_semantic import classify_kind
from .intent_split_evaluate import save_report


def main(output):
    from .intent_actor_cases_v3 import CASES
    output = Path(output)
    baseline = json.loads(output.read_text(encoding="utf-8"))["arms"]["semantic"] if output.exists() else evaluate(CASES, classify_kind)
    captured = []

    def candidate(text):
        fields, usage = extract(text)
        captured.append(fields)
        return ("instruction_request" if classify_fields(fields)["catalog_eligible"] else "other"), usage

    actor = evaluate(CASES, candidate)
    result = {"case_sha256": hashlib.sha256(json.dumps(CASES, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
              "arms": {"semantic": baseline, "outcome_actor": actor},
              "extracted_fields": captured,
              "accepted": actor["accepted"] and actor["passed"] >= baseline["passed"]}
    save_report(output, result)
    print(json.dumps({"baseline": baseline["passed"], "outcome_actor": actor["passed"],
                      "false_help": actor["confusion"]["other"]["instruction_request"],
                      "tokens": actor["tokens"], "accepted": result["accepted"]}, ensure_ascii=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1]))
