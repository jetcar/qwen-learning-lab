"""Paired classifier comparison; extraction and execution are not measured."""
import argparse
import hashlib
import json
from pathlib import Path
from .evaluate import MODEL, request_json
from .intent_split import CLASSIFIER_SYSTEM, CLASSIFIER_SCHEMA, classify_intent
from .intent_semantic import SYSTEM, SCHEMA, classify_kind
from .intent_classification_evaluate import evaluate
from .intent_split_evaluate import save_report


def fingerprint():
    settings = {"model": MODEL, "binary": [CLASSIFIER_SYSTEM, CLASSIFIER_SCHEMA],
                "semantic": [SYSTEM, SCHEMA], "temperature": 0, "seed": 42,
                "num_ctx": 4096, "num_predict": 60}
    return hashlib.sha256(json.dumps(settings, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Report exists; choose a fresh path")
    tags = request_json("/api/tags", timeout=10)
    if not any(m.get("name") == MODEL for m in tags.get("models", [])):
        raise RuntimeError("Local model missing")
    from .intent_semantic_cases import CASES
    result = {"configuration_sha256": fingerprint(), "model": MODEL, "arms": {}}
    for name, classify in (("binary", classify_intent), ("semantic", classify_kind)):
        report = evaluate(CASES, classify)
        result["arms"][name] = report
        save_report(args.output, result)
        print(json.dumps({"arm": name, **{k: report[k] for k in ("passed", "total", "confusion", "tokens")}}), flush=True)
    binary, semantic = result["arms"]["binary"], result["arms"]["semantic"]
    result["accepted"] = semantic["accepted"] and semantic["passed"] >= binary["passed"]
    save_report(args.output, result)
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
