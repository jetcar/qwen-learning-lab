"""Frozen outcome/actor comparison on independent data and old regressions."""
import argparse
import hashlib
import json
from pathlib import Path
from .evaluate import MODEL, request_json
from .intent_actor import SYSTEM, SCHEMA, extract
from .intent_semantic import classify_kind
from .intent_classification_evaluate import evaluate
from .intent_split_evaluate import save_report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--case-set', choices=('v1', 'v2'), default='v1')
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Report exists')
    tags = request_json('/api/tags', timeout=10)
    if not any(m.get('name') == MODEL for m in tags.get('models', [])):
        raise RuntimeError('Local model missing')
    config = dict(model=MODEL, system=SYSTEM, schema=SCHEMA, temperature=0, seed=42, num_ctx=4096, num_predict=60)
    result = dict(configuration=config, configuration_sha256=hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest(), arms={})
    from .intent_agreement_cases import CASES as REGRESSION
    if args.case_set == 'v2':
        from .intent_actor_cases_v2 import CASES
    else:
        from .intent_actor_cases import CASES
    result['case_set'] = args.case_set
    for name, cases in (('regression', REGRESSION), ('fresh', CASES)):
        outputs = []
        def actor(text):
            fields, usage = extract(text)
            outputs.append(fields)
            return ('instruction_request' if fields['outcome'] == 'explanation' else 'other'), usage
        report = evaluate(cases, actor)
        report['extracted_fields_successes'] = outputs
        result['arms'][name] = report
        save_report(args.output, result)
        print(json.dumps({name: {k: report[k] for k in ('passed', 'total', 'confusion', 'tokens')}}), flush=True)
    baseline = evaluate(CASES, classify_kind)
    result['arms']['semantic'] = baseline
    fresh, reg = result['arms']['fresh'], result['arms']['regression']
    result['accepted'] = fresh['accepted'] and fresh['passed'] >= baseline['passed'] and reg['passed'] >= 14 and reg['confusion']['other']['instruction_request'] == 0
    save_report(args.output, result)
    print(json.dumps(dict(accepted=result['accepted'], baseline=baseline['passed'], tokens=baseline['tokens'])))
    return 0 if result['accepted'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
