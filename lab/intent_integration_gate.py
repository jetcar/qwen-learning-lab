"""Check whether current intent fields suffice for procedural catalog routing."""
import argparse
import json
from pathlib import Path
from .intent import decide, validate_intent
from .intent_split_evaluate import save_report


def check():
    cases = [
        ('procedure', 'Покажи порядок действий: экспорт в ExampleApp версии 2.', 'ExampleApp', '2', 'instruction_ready'),
        ('cause', 'Почему экспорт в ExampleApp версии 2 работает медленно?', 'ExampleApp', '2', 'knowledge_missing'),
        ('fact', 'Какой формат использует экспорт в ExampleApp версии 2?', 'ExampleApp', '2', 'knowledge_missing'),
        ('unknown_version', 'Покажи порядок действий: экспорт в ExampleApp версии 9.', 'ExampleApp', '9', 'knowledge_missing'),
        ('unknown_product', 'Покажи порядок действий: экспорт в ArborNote версии 2.', 'ArborNote', '2', 'knowledge_missing'),
        ('missing_version', 'Покажи порядок действий: экспорт в ExampleApp.', 'ExampleApp', None, 'needs_information'),
    ]
    rows = []
    for identifier, text, product, version, expected in cases:
        intent = {'kind': 'instruction_request', 'product': product, 'version': version,
                  'operation': 'экспорт', 'constraints': [], 'ambiguities': [],
                  'evidence': {'product': product, 'operation': 'экспорт'}}
        if version is not None:
            intent['evidence']['version'] = version
        validate_intent(intent, text)
        actual = decide(intent, text)
        rows.append(dict(id=identifier, text=text, intent=intent, expected=expected,
                         actual=actual['status'], recipe_id=actual.get('recipe_id'),
                         passed=actual['status'] == expected))
    collision = rows[0]['intent'] == rows[1]['intent'] == rows[2]['intent']
    return dict(accepted=all(r['passed'] for r in rows), total=len(rows),
                passed=sum(r['passed'] for r in rows), identical_intent_collision=collision,
                attempts=rows, model_calls=0, local_tokens=0,
                provenance='Coordinator-authored deterministic contract counterexamples, not model heldout')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Report exists')
    result = check()
    save_report(args.output, result)
    print(json.dumps({k: v for k, v in result.items() if k != 'attempts'}))
    return 0 if result['accepted'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
