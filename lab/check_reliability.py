"""Small paired local evaluation of explicit interface context, not a benchmark."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil

from .harness import execute
from .evaluate import ROOT


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    output = (args.output or ROOT / 'runs' / ('reliability-' +
              datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ'))).resolve()
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for index, name in enumerate(('callbacks', 'records')):
        source = ROOT / 'examples' / 'reliability' / name
        modes = ('baseline', 'interfaces') if index == 0 else ('interfaces', 'baseline')
        for mode in modes:
            task_dir = output / name / mode / 'task'
            task_dir.mkdir(parents=True)
            for file in source.iterdir():
                if file.is_file():
                    shutil.copyfile(file, task_dir / file.name)
            task = json.loads((task_dir / 'task.json').read_text(encoding='utf-8'))
            if mode == 'baseline':
                task.pop('interface_files', None)
            (task_dir / 'task.json').write_text(json.dumps(task), encoding='utf-8')
            state, directory = execute(task_dir / 'task.json', task_dir.parent / 'run')
            row = {'task': name, 'mode': mode, 'status': state['status'],
                   'attempts': len(state['attempts']),
                   'first_attempt_passed': bool(state['attempts'] and state['attempts'][0]['result']['passed']),
                   'input_tokens': state['input_tokens'], 'output_tokens': state['output_tokens'],
                   'model_digest': state.get('model_digest')}
            rows.append(row)
            (output / 'summary.json').write_text(json.dumps({
                'scope': 'Two synthetic interface-contract tasks, same model and checks. Baseline lacks explicit interfaces; no general coding-quality inference.',
                'rows': rows}, indent=2), encoding='utf-8')
            print(json.dumps(row), flush=True)
    print(str(output / 'summary.json'))


if __name__ == '__main__':
    main()
