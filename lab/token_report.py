"""Read explicit Codex sessions and saved Ollama runs; never export message text."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ('input_tokens', 'cached_input_tokens', 'output_tokens',
          'reasoning_output_tokens', 'total_tokens')


def codex_usage(path):
    previous = dict.fromkeys(FIELDS, 0)
    totals = dict(previous)
    turns = []
    current = None
    resets = skipped = 0
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            skipped += 1  # An actively written final line may be incomplete.
            continue
        if event.get('type') != 'event_msg':
            continue
        payload = event.get('payload', {})
        if payload.get('type') == 'task_started':
            current = {'started': event.get('timestamp'), **dict.fromkeys(FIELDS, 0)}
            turns.append(current)
        if payload.get('type') != 'token_count':
            continue
        usage = (payload.get('info') or {}).get('total_token_usage')
        if not usage:
            continue
        now = {key: usage.get(key, 0) for key in FIELDS}
        if now['total_tokens'] < previous['total_tokens']:
            previous = dict.fromkeys(FIELDS, 0)
            resets += 1
        if current is None:
            current = {'started': event.get('timestamp'), **dict.fromkeys(FIELDS, 0)}
            turns.append(current)
        for key in FIELDS:
            delta = max(0, now[key] - previous[key])
            totals[key] += delta
            current[key] += delta
        previous = now
    totals['uncached_input_tokens'] = totals['input_tokens'] - totals['cached_input_tokens']
    return {'tokens': totals, 'turns': turns, 'counter_resets': resets,
            'malformed_lines': skipped}


def ollama_usage(root):
    totals = {'calls': 0, 'input_tokens': 0, 'output_tokens': 0, 'seconds': 0.0}
    for path in Path(root).rglob('*.json'):
        try:
            record = json.loads(path.read_text(encoding='utf-8'))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        result = record.get('result') if isinstance(record, dict) else None
        # Harness preserves the raw Ollama response once per attempt.
        if (path.name == 'response.json' and isinstance(record, dict)
                and isinstance(record.get('message'), dict)):
            result = record
        if not isinstance(result, dict) or 'eval_count' not in result:
            continue
        totals['calls'] += 1
        totals['input_tokens'] += result.get('prompt_eval_count', 0)
        totals['output_tokens'] += result['eval_count']
        totals['seconds'] += record.get('seconds', result.get('total_duration', 0) / 1_000_000_000)
    return totals


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('--codex-session', type=Path, action='append', default=[])
    parser.add_argument('--ollama-runs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    # Resolve paths to avoid counting the same session argument twice.
    sessions = [codex_usage(p) for p in dict.fromkeys(p.resolve() for p in args.codex_session)]
    report = {'generated_utc': datetime.now(timezone.utc).isoformat(),
              'scope': 'Only explicitly selected sessions and saved Ollama responses. Not full project billing.',
              'notes': ['Cached input is a subset of input; reasoning is a subset of output.',
                        'Turns are Codex task boundaries, not necessarily scheduler runs.',
                        'Tokenizers differ. Token counts do not establish work share, price or quota.',
                        'Counter resets are summed as new segments; inspect resets before interpreting totals.'],
              'codex': {'sessions': sessions, 'tokens': {
                  key: sum(s['tokens'][key] for s in sessions)
                  for key in (*FIELDS, 'uncached_input_tokens')}},
              'ollama': ollama_usage(args.ollama_runs)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps({'codex': report['codex']['tokens'], 'ollama': report['ollama']}))


if __name__ == '__main__':
    main()
