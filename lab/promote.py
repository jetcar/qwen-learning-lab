"""Explicitly install one hash-verified, re-tested harness artifact."""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import uuid

from . import harness


def digest(data):
    return hashlib.sha256(data).hexdigest()


def plain_path(path):
    """Reject symlinks and Windows junctions before resolving a path."""
    path = Path(os.path.abspath(path))
    for part in (path, *path.parents):
        if part.is_symlink() or getattr(part, 'is_junction', lambda: False)():
            raise ValueError('Linked paths are not allowed')
    return path.resolve()


@contextmanager
def run_lock(run):
    plain_path(run / 'run.lock')
    with (run / 'run.lock').open('a+b') as lock:
        try:
            if os.name == 'nt':
                import msvcrt
                lock.seek(0)
                lock.write(b'0')
                lock.flush()
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError('Harness run is already locked') from exc
        yield


def promote(run_dir, candidate_root, target):
    run = plain_path(run_dir)
    root = plain_path(candidate_root)
    relative = Path(target)
    if (relative.is_absolute() or relative.drive or '..' in relative.parts
            or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*\.py', relative.name)):
        raise ValueError('Target must be a relative Python path inside candidate root')
    destination = plain_path(root / relative)
    if not destination.is_relative_to(root) or not root.is_dir() or not destination.parent.is_dir():
        raise ValueError('Candidate root and target parent must already exist')
    if destination.is_relative_to(run) or run.is_relative_to(root):
        raise ValueError('Private run and candidate destination must be separate')
    with run_lock(run):
        state = json.loads(plain_path(run / 'state.json').read_text(encoding='utf-8'))
        task = json.loads(plain_path(run / 'task.json').read_text(encoding='utf-8'))
        if digest(json.dumps(task, sort_keys=True).encode()) != state.get('task_sha256'):
            raise ValueError('Saved task or tests changed')
        if state.get('status') != 'passed' or not state.get('attempts'):
            raise ValueError('Run has not passed')
        entry = state['attempts'][-1]
        directory = entry.get('directory', '')
        if not re.fullmatch(r'attempt-[a-f0-9]{12}', directory):
            raise ValueError('Invalid attempt directory')
        filename = task.get('target_file', '')
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*\.py', filename):
            raise ValueError('Invalid saved module filename')
        expected = plain_path(run / directory / 'candidate' / filename)
        artifact = plain_path(state.get('artifact', ''))
        if artifact != expected or not artifact.is_relative_to(run):
            raise ValueError('Artifact is not the final successful attempt')
        result = json.loads(plain_path(run / directory / 'result.json').read_text(encoding='utf-8'))
        sha = state.get('artifact_sha256')
        content = artifact.read_bytes()
        if (not sha or sha != digest(content) or result.get('artifact_sha256') != sha
                or result.get('passed') is not True or entry.get('result') != result):
            raise ValueError('Missing, changed or inconsistent successful artifact receipt')
        before = destination.read_bytes() if destination.exists() else None
        staging = run / ('promotion-' + uuid.uuid4().hex)
        (staging / 'candidate').mkdir(parents=True)
        (staging / 'checks').mkdir()
        staged = staging / 'candidate' / filename
        staged.write_bytes(content)
        (staging / 'checks' / 'test_contract.py').write_text(task['test_source'], encoding='utf-8')
        if task.get('database') is not None:
            task['_database_runtime'] = harness.database_runtime(task['database'])
        checked = harness.docker_test(task, staging)
        harness.save(staging / 'result.json', checked)
        if checked.get('passed') is not True or digest(staged.read_bytes()) != sha:
            raise ValueError('Staged artifact did not pass unchanged')
        if plain_path(root / relative) != destination or artifact.read_bytes() != content:
            raise ValueError('Artifact or destination changed during validation')
        current = destination.read_bytes() if destination.exists() else None
        if current != before:
            raise ValueError('Destination changed during validation; refusing overwrite')
        if before is not None:
            (staging / 'previous.py').write_bytes(before)
        # A sibling temporary file gives atomic replacement even across volumes.
        temporary = destination.with_name('.' + destination.name + '.' + uuid.uuid4().hex + '.pending')
        with temporary.open('xb') as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        if digest(temporary.read_bytes()) != sha:
            raise ValueError('Temporary install artifact changed')
        temporary.replace(destination)
        if digest(destination.read_bytes()) != sha:
            raise RuntimeError('Installed artifact verification failed')
        receipt = {'status': 'promoted', 'artifact_sha256': sha, 'source': str(artifact),
                   'destination': str(destination), 'validation': str(staging / 'result.json'),
                   'backup': str(staging / 'previous.py') if before is not None else None}
        harness.save(staging / 'receipt.json', receipt)
        return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir', required=True)
    parser.add_argument('--candidate-root', required=True)
    parser.add_argument('--target', required=True)
    args = parser.parse_args()
    try:
        receipt = promote(args.run_dir, args.candidate_root, args.target)
    except (OSError, ValueError, RuntimeError, KeyError) as exc:
        parser.exit(2, str(exc) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
