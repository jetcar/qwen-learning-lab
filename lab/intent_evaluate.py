"""One-pass intent evaluation; stdout is JSON and report files are opt-in."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

from .intent_cases import ACCURACY_THRESHOLD, MAX_FALSE_MATCHES, get_cases


def score_slots(intent, case):
    errors = [name for name, accepted in case["expected_slots"].items()
              if intent.get(name) not in accepted]
    errors.extend(name for name, expected in case.get("expected_nonempty", {}).items()
                  if expected is not None and bool(intent.get(name)) != expected)
    return errors


def evaluate(cases, parser=None, validator=None, controller=None):
    if parser is None or validator is None or controller is None:
        from .intent import parse_intent, validate_intent, decide
        parser = parser or parse_intent
        validator = validator or validate_intent
        controller = controller or decide
    rows = []
    totals = {"prompt_eval_count": 0, "eval_count": 0}
    unavailable = {"prompt_eval_count": 0, "eval_count": 0}
    def record_tokens(row, tokens):
        for key in totals:
            value = tokens.get(key) if isinstance(tokens, dict) else None
            if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                row["tokens"][key] = value
                totals[key] += value
            else:
                unavailable[key] += 1
    for case in cases:
        row = {"id": case["id"], "schema_valid": False, "passed": False,
               "status": None, "recipe_id": None, "slot_errors": [],
               "error_category": None, "error": None, "false_match": False,
               "tokens": {"prompt_eval_count": None, "eval_count": None}}
        try:
            intent, tokens = parser(case["text"])
            record_tokens(row, tokens)
        except ValueError as exc:
            record_tokens(row, getattr(exc, "tokens", {}))
            row.update(status="invalid_intent", error_category="parse_or_schema", error=str(exc))
            rows.append(row)
            continue
        except Exception as exc:
            record_tokens(row, getattr(exc, "tokens", {}))
            row.update(error_category="infrastructure", error=f"{type(exc).__name__}: {exc}")
            rows.append(row)
            continue
        try:
            validator(intent, case["text"])
        except (ValueError, TypeError) as exc:
            row.update(status="invalid_intent", error_category="schema", error=str(exc))
            rows.append(row)
            continue
        row["schema_valid"] = True
        row["slot_errors"] = score_slots(intent, case)
        row["intent"] = intent
        try:
            decision = controller(intent, case["text"])
            row["status"] = decision["status"]
            row["recipe_id"] = decision.get("recipe_id")
        except Exception as exc:
            row.update(error_category="controller", error=f"{type(exc).__name__}: {exc}")
            rows.append(row)
            continue
        decision_correct = (row["status"] == case["expected_status"]
                            and row["recipe_id"] == case["expected_recipe_id"])
        row["passed"] = decision_correct and not row["slot_errors"]
        row["false_match"] = row["status"] == "instruction_ready" and not row["passed"]
        if not row["passed"]:
            row["error_category"] = "understanding" if row["slot_errors"] else "decision"
        rows.append(row)
    count = len(rows)
    accuracy = sum(row["passed"] for row in rows) / count if count else 0.0
    false_matches = sum(row["false_match"] for row in rows)
    return {"protocol_version": 1, "created_at": datetime.now(timezone.utc).isoformat(),
            "case_set_sha256": hashlib.sha256(json.dumps(cases, ensure_ascii=False,
                sort_keys=True).encode("utf-8")).hexdigest(),
            "threshold": {"accuracy": ACCURACY_THRESHOLD, "max_false_matches": MAX_FALSE_MATCHES},
            "total": count, "passed": sum(row["passed"] for row in rows),
            "schema_valid": sum(row["schema_valid"] for row in rows),
            "schema_validity_rate": sum(row["schema_valid"] for row in rows) / count if count else 0.0,
            "accuracy": accuracy, "false_match_count": false_matches,
            "accepted": bool(count) and accuracy >= ACCURACY_THRESHOLD and false_matches <= MAX_FALSE_MATCHES,
            "error_counts": {category: sum(row["error_category"] == category for row in rows)
                for category in ("parse_or_schema", "schema", "infrastructure", "controller", "understanding", "decision")},
            "tokens": totals, "token_counts_unavailable": unavailable, "attempts": rows,
            "limitations": "Synthetic narrow-domain, single-pass evaluation; no retries, training or real execution."}


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--split", choices=("dev", "heldout", "heldout_v2", "heldout_v3"), default="dev")
    args.add_argument("--output", type=Path, help="Explicit report destination; no file is written by default")
    args.add_argument("--prompt", choices=("baseline", "constraints_v2", "structured_v3"), default="baseline")
    options = args.parse_args(argv)
    if options.split == "heldout_v2":
        from .intent_cases_v2 import get_cases as get_v2_cases
        cases = get_v2_cases(options.split)
    elif options.split == "heldout_v3":
        from .intent_cases_v3 import get_cases as get_v3_cases
        cases = get_v3_cases(options.split)
    else:
        cases = get_cases(options.split)
    from .intent import SYSTEM, INTENT_SCHEMA, MODEL, parse_intent
    from .intent_prompts import EXPERIMENTAL_PROMPTS
    system = SYSTEM if options.prompt == "baseline" else EXPERIMENTAL_PROMPTS[options.prompt]
    report = evaluate(cases, parser=lambda text: parse_intent(text, prompt_variant=options.prompt))
    report["configuration"] = {
        "model": MODEL, "prompt_variant": options.prompt,
        "prompt_sha256": hashlib.sha256(system.encode()).hexdigest(),
        "schema_sha256": hashlib.sha256(json.dumps(INTENT_SCHEMA, sort_keys=True).encode()).hexdigest(),
        "options": {"temperature": 0, "seed": 42, "num_ctx": 4096, "num_predict": 600},
    }
    report["split"] = options.split
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if options.output is not None:
        options.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if report["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
