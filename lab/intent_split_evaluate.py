"""Paired single/split comparison on the same frozen synthetic cases."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

from .intent import INTENT_SCHEMA, MODEL, parse_intent
from .intent_prompts import EXPERIMENTAL_PROMPTS
from .intent_split import CLASSIFIER_SCHEMA, CLASSIFIER_SYSTEM, parse_split
from .intent_evaluate import evaluate
from .evaluate import request_json


def fingerprint():
    settings = {"model": MODEL, "extractor_prompt": EXPERIMENTAL_PROMPTS["structured_v3"],
                "classifier_prompt": CLASSIFIER_SYSTEM, "extractor_schema": INTENT_SCHEMA,
                "classifier_schema": CLASSIFIER_SCHEMA,
                "temperature": 0, "seed": 42, "num_ctx": 4096,
                "classifier_num_predict": 60, "extractor_num_predict": 600}
    return hashlib.sha256(json.dumps(settings, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def save_report(path, result):
    # A failed write must leave the previous completed arm intact.
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     prefix=path.name + ".", suffix=".tmp", delete=False) as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
        handle.flush()
        os.fsync(handle.fileno())
        temporary = handle.name
    os.replace(temporary, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Report exists; choose a new output path to preserve prior results")
    # Check once before the dataset instead of repeating connection failures per case.
    tags = request_json("/api/tags", timeout=10)
    if not any(model.get("name") == MODEL for model in tags.get("models", [])):
        raise RuntimeError("Required local model is not installed")
    from .intent_cases_v4 import HELDOUT_CASES
    result = {"configuration_sha256": fingerprint(), "model": MODEL, "arms": {}}
    # Persist each arm; never silently rerun a completed arm if the next one fails.
    for name, parse in (("single", lambda text: parse_intent(text, prompt_variant="structured_v3")),
                        ("split", parse_split)):
        result["arms"][name] = evaluate(HELDOUT_CASES, parser=parse)
        save_report(args.output, result)
        report = result["arms"][name]
        print(json.dumps({"arm": name, **{k: report[k] for k in
            ("passed", "total", "false_match_count", "schema_valid", "tokens")}}), flush=True)
    single, split = result["arms"]["single"], result["arms"]["split"]
    result["accepted"] = (split["accepted"] and split["passed"] >= single["passed"]
                          and split["false_match_count"] <= single["false_match_count"])
    save_report(args.output, result)
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
