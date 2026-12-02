"""Paired end-to-end synthetic catalog experiment, with frozen cases."""
import argparse
import hashlib
import json
from pathlib import Path
from .intent import parse_intent, decide
from .intent_form import route, SYSTEM, SCHEMA
from .intent_split_evaluate import save_report
from .intent_split import TOKEN_KEYS


def evaluate(cases, candidate):
    rows, totals = [], dict.fromkeys(TOKEN_KEYS, 0)
    unknown = dict.fromkeys(TOKEN_KEYS, 0)
    for case in cases:
        row = dict(id=case['id'], passed=False, false_match=False, form=None, slot_errors=[], error=None)
        usage = {}
        try:
            if candidate:
                result, usage = route(case['text'])
                intent, decision = result['intent'], result['decision']
                row['form'] = result['form']
            else:
                intent, usage = parse_intent(case['text'])
                decision = decide(intent, case['text'])
            row.update(intent=intent, decision=decision)
            row['slot_errors'] = [k for k, values in case['expected_slots'].items()
                                  if intent is None or intent.get(k) not in values]
            row['routing_correct'] = (decision['status'] == case['expected_status']
                                      and decision.get('recipe_id') == case['expected_recipe_id'])
            row['passed'] = row['routing_correct'] and not row['slot_errors']
            row['false_match'] = decision['status'] == 'instruction_ready' and not row['routing_correct']
        except (ValueError, RuntimeError, OSError) as exc:
            usage = getattr(exc, 'tokens', usage)
            row['form'] = getattr(exc, 'form', row['form'])
            row['error'] = type(exc).__name__ + ': ' + str(exc)
        row['tokens'] = usage
        for k in TOKEN_KEYS:
            v = usage.get(k)
            if isinstance(v, int) and not isinstance(v, bool) and v >= 0:
                totals[k] += v
            else:
                unknown[k] += 1
        rows.append(row)
    passed = sum(r['passed'] for r in rows)
    false = sum(r['false_match'] for r in rows)
    return dict(total=len(rows), passed=passed, false_matches=false,
        accepted=bool(rows) and passed/len(rows) >= .9 and false == 0,
        form_correct=sum(r['form'] is not None and r['form']['form'] == c['expected_form'] for r,c in zip(rows,cases)) if candidate else None,
        tokens=totals, unknown_token_counts=unknown, attempts=rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    if args.output.exists():
        p.error('Report exists')
    from .intent_form_cases import CASES
    report = dict(case_sha256=hashlib.sha256(json.dumps(CASES,sort_keys=True).encode()).hexdigest(),
                  form_sha256=hashlib.sha256((SYSTEM+json.dumps(SCHEMA,sort_keys=True)).encode()).hexdigest(), arms={})
    for name in ('baseline', 'form'):
        result = evaluate(CASES, name == 'form')
        report['arms'][name] = result
        save_report(args.output, report)
        print(json.dumps({name: {k:v for k,v in result.items() if k != 'attempts'}}), flush=True)
    report['accepted'] = report['arms']['form']['accepted'] and report['arms']['form']['passed'] >= report['arms']['baseline']['passed']
    save_report(args.output, report)
    return 0 if report['accepted'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
