"""Single paired evaluation of the frozen grounding cases."""

import argparse
import hashlib
import json
from pathlib import Path

from .evaluate import MODEL, request_json
from .intent_form_evaluate import evaluate
from .intent_split_evaluate import save_report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Report exists")
    tags = request_json("/api/tags", timeout=10)
    if not any(model.get("name") == MODEL for model in tags.get("models", [])):
        raise RuntimeError("Local model missing")
    from .intent_grounding_cases import CASES
    code = ("intent_form_evaluate.py", "intent_form.py", "intent.py", "intent_spans.py")
    result = {
        "model": MODEL,
        "case_sha256": hashlib.sha256(json.dumps(CASES, sort_keys=True).encode()).hexdigest(),
        "code_hashes": {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                        for name in code},
        "acceptance": {"accuracy": 0.9, "max_false_matches": 0,
                       "candidate_not_below_baseline": True},
        "arms": {},
    }
    for name, candidate in (("baseline", False), ("grounded_source", True)):
        report = evaluate(CASES, candidate, "source")
        result["arms"][name] = report
        save_report(args.output, result)
        print(json.dumps({name: {key: value for key, value in report.items()
                                 if key != "attempts"}}, ensure_ascii=True), flush=True)
    baseline = result["arms"]["baseline"]
    grounded = result["arms"]["grounded_source"]
    result["accepted"] = (grounded["accepted"]
                          and grounded["passed"] >= baseline["passed"]
                          and grounded["false_matches"] == 0)
    save_report(args.output, result)
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
