"""Local completion-driven scheduling for one explicitly selected orchestrator job."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import time
from urllib.request import Request, build_opener, ProxyHandler

BASE = 'http://127.0.0.1:8787'


def save(path, state):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(state, indent=2), encoding='utf-8')
    temporary.replace(path)


@contextmanager
def single_instance(path):
    lock = path.open('a+b')
    try:
        if os.name == 'nt':
            import msvcrt
            if path.stat().st_size == 0:
                lock.write(b'0')
                lock.flush()
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        lock.close()


def observe(state, job, now):
    """Return wait, trigger, or stop, updating only compact scheduler metadata."""
    status = job.get('status')
    run = job.get('lastRun')
    key = [run, status]
    if state.get('observed') != key:
        state['observed'] = key
        state['observed_at'] = now
    if status not in ('idle', 'error', 'interrupted'):
        return 'wait'
    # A previously reserved trigger is not repeated after stale responses or restart.
    if state.get('triggered') == key:
        return 'wait'
    if status == 'idle':
        state['failure_retries'] = 0
        if not run:
            return 'wait'
        return 'trigger'
    retries = state.get('failure_retries', 0)
    if retries >= 3:
        return 'stop'
    if now - state['observed_at'] < 60 * 2 ** retries:
        return 'wait'
    return 'trigger'


def reserve(state):
    state['triggered'] = list(state['observed'])
    if state['observed'][1] in ('error', 'interrupted'):
        state['failure_retries'] = state.get('failure_retries', 0) + 1


def request(path, method='GET'):
    with build_opener(ProxyHandler({})).open(Request(BASE + path, method=method), timeout=10) as response:
        data = response.read()
    return json.loads(data) if data else None


def run(job_id, state_dir):
    state_dir.mkdir(parents=True, exist_ok=True)
    state_path = state_dir / (job_id + '.json')
    log_path = state_dir / (job_id + '.jsonl')

    def log(event):
        # Never record job prompts, responses, credentials, or exception messages.
        with log_path.open('a', encoding='utf-8') as stream:
            stream.write(json.dumps({'time': time.time(), 'event': event}) + '\n')

    with single_instance(state_dir / (job_id + '.lock')):
        state = json.loads(state_path.read_text(encoding='utf-8')) if state_path.exists() else {}
        log('started')
        http_failures = 0
        while True:
            try:
                jobs = request('/api/jobs')
                job = next((item for item in jobs if item.get('id') == job_id), None)
                if job is None:
                    log('job_missing_stopped')
                    return 2
                action = observe(state, job, time.time())
                save(state_path, state)
                if action == 'stop':
                    log('failure_retry_limit_stopped')
                    return 3
                if action == 'trigger':
                    # Persist before POST: an uncertain network outcome must never
                    # submit the same completion twice, even after process restart.
                    reserve(state)
                    save(state_path, state)
                    request('/api/run/' + job_id, 'POST')
                    log('triggered')
                http_failures = 0
                time.sleep(2)
            except (OSError, ValueError, TypeError, KeyError):
                http_failures += 1
                log('request_or_state_error')
                time.sleep(min(300, 60 * 2 ** min(http_failures - 1, 3)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--job', required=True)
    parser.add_argument('--state-dir', required=True, type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]+', args.job):
        parser.error('job must contain only letters, digits, underscores and hyphens')
    try:
        return run(args.job, args.state_dir.resolve())
    except OSError:
        print('Watcher cannot acquire its lock or access its state directory.')
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
