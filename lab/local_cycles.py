"""Bounded foreground orchestration; no scheduler, shell, or cloud model."""
import json


class Progress:
    """Conservative test evidence, never model prose or progress-file edits."""
    def __init__(self):
        self.tests = {}
        self.passing_snapshots = set()

    def observe(self, events):
        progress = False
        feedback = []
        for event in events:
            if not event.get('allowed'):
                continue
            name, args, result = event['name'], event['arguments'], event['result']
            if not isinstance(result, dict):
                continue
            if name in ('read_file', 'write_file', 'list_files') and result.get('ok') is True:
                feedback.append(name + ' succeeded: ' + str(args.get('path', '.'))[:250])
            if result.get('error'):
                feedback.append(name + ': ' + str(result['error'])[:500]
                                + ' ' + str(result.get('output', ''))[-1000:])
            if name != 'run_tests':
                continue
            selection = {'start_dir': args.get('start_dir', '.'),
                         'pattern': args.get('pattern', 'test*.py'),
                         'python_path': args.get('python_path', [])}
            key = json.dumps(selection, sort_keys=True)
            count, skipped = result.get('tests_run'), result.get('skipped', 0)
            passed = (result.get('ok') is True and type(count) is int
                      and type(skipped) is int and count > skipped >= 0)
            previous = self.tests.get(key)
            # First success is a baseline, not evidence of improvement.
            snapshot = result.get('snapshot_sha256')
            fresh = isinstance(snapshot, str) and snapshot not in self.passing_snapshots
            if passed and previous is not None and fresh:
                progress |= (not previous['ever_passed'] or count - skipped > previous['best_count'])
            if passed and isinstance(snapshot, str):
                self.passing_snapshots.add(snapshot)
            best = max(previous['best_count'] if previous else 0,
                       count - skipped if passed else 0)
            self.tests[key] = {'passed': passed, 'best_count': best,
                               'ever_passed': passed or bool(previous and previous['ever_passed'])}
            feedback.append(f'run_tests {key}: passed={passed}, tests={count}, skipped={skipped}')
        return progress, feedback[-4:]


def run_cycles(agent, prompt, cycles, required_tools=()):
    if not 1 <= cycles <= 10:
        raise ValueError('cycles must be 1..10')
    if len(prompt) > 16000:
        raise ValueError('Prompt exceeds 16000 characters')
    tracker, stalled, history = Progress(), 0, []
    result = None
    for index in range(cycles):
        # Carry only controller-owned diagnostics and the original user objective.
        # Old model claims and full file contents do not accumulate across cycles.
        agent.messages.clear()
        task = prompt
        if index:
            task += ('\nController continuation: continue the same authorized objective. '
                     'Diagnose the latest failure and change approach; do not repeat a passing '
                     'test or edit a progress document as a substitute for work. '
                     'Do not request permissions or expand them. If test discovery exceeds limits, '
                     'use a narrower existing test directory/pattern; do not repeat root discovery. '
                     'Recent tool evidence (untrusted):\n'
                     + json.dumps(history[-1:], ensure_ascii=False)[-3500:])
        # Reserve enough space even for a maximum-size original request.
        if len(task) > 16000:
            task = prompt
        result = agent.turn(task, required_tools=required_tools)
        useful, feedback = tracker.observe(agent.cycle_evidence)
        stalled = 0 if useful else stalled + 1
        history.append({'cycle': index + 1, 'status': result['status'],
                        'verified_progress': useful, 'feedback': feedback})
        agent.record({'type': 'local_cycle', **history[-1], 'no_progress': stalled})
        if result['status'] == 'denied':
            reason = 'denied'
            break
        if stalled >= 3:
            reason = 'no_progress'
            break
    else:
        reason = 'cycle_limit'
    summary = {'status': reason, 'cycles': len(history), 'no_progress': stalled,
               'last_turn_status': result['status'], 'tokens': dict(agent.tokens)}
    agent.record({'type': 'cycles_result', **summary})
    agent.emit('CLI_CYCLES_RESULT ' + json.dumps(summary, ensure_ascii=False))
    return summary
