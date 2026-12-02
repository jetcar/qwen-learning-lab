"""Bounded paired experiment; no changes to production intent parsing."""
import argparse
import json
from pathlib import Path
from .intent_classification_evaluate import evaluate
from .intent_semantic_evaluate import fingerprint
from .intent_semantic import classify_kind
from .intent_split import classify_intent
from .intent_split_evaluate import save_report
from .evaluate import MODEL, request_json


def agreement(binary, semantic):
    left = binary['attempts']
    right = semantic['attempts']
    if len(left) != len(right):
        raise ValueError('Different row counts')
    rows = []
    for a, b in zip(left, right):
        if (a['id'], a['expected']) != (b['id'], b['expected']):
            raise ValueError('Mismatched paired cases')
        actual = None if a['actual'] is None or b['actual'] is None else (
            'instruction_request' if a['actual'] == b['actual'] == 'instruction_request' else 'other')
        rows.append(dict(id=a['id'], expected=a['expected'], actual=actual,
                         passed=actual == a['expected']))
    passed = sum(r['passed'] for r in rows)
    false_help = sum(r['expected'] == 'other' and r['actual'] == 'instruction_request' for r in rows)
    return dict(total=len(rows), passed=passed, false_help=false_help,
                accepted=bool(rows) and passed / len(rows) >= .9 and false_help == 0,
                attempts=rows, additional_model_tokens=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--regression', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Report exists')
    old = json.loads(args.regression.read_text(encoding='utf-8'))
    if old['configuration_sha256'] != fingerprint():
        raise ValueError('Regression configuration changed')
    regression = agreement(old['arms']['binary'], old['arms']['semantic'])
    tags = request_json('/api/tags', timeout=10)
    if not any(m.get('name') == MODEL for m in tags.get('models', [])):
        raise RuntimeError('Local model missing')
    from .intent_agreement_cases import CASES
    result = dict(configuration_sha256=fingerprint(), rule='both_must_request_information',
                  regression=regression, arms={})
    for name, classify in (('binary', classify_intent), ('semantic', classify_kind)):
        report = evaluate(CASES, classify)
        result['arms'][name] = report
        save_report(args.output, result)
        print(json.dumps({name: {k: report[k] for k in ('passed', 'total', 'tokens', 'confusion')}}), flush=True)
    combined = agreement(result['arms']['binary'], result['arms']['semantic'])
    result['agreement'] = combined
    result['accepted'] = (combined['accepted'] and regression['accepted']
        and combined['passed'] >= result['arms']['semantic']['passed']
        and regression['passed'] >= old['arms']['semantic']['passed'])
    save_report(args.output, result)
    print(json.dumps(dict(accepted=result['accepted'], fresh=combined['passed'], regression=regression['passed'])))
    return 0 if result['accepted'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
