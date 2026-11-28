"""Restore a recorded tool overwrite, never model-supplied replacement content."""
import json
import os
from pathlib import Path
import uuid


def restore(box, relative):
    from .agent_tools import MAX_BYTES, _linked
    target = box._path(relative)
    history = box.session_dir.parent
    if history.is_relative_to(box.root):
        raise ValueError('Recovery history must be outside workspace')
    matches = []
    for session in history.iterdir():
        if not session.is_dir() or _linked(session):
            continue
        journal = session / 'events.jsonl'
        if not journal.is_file() or _linked(journal) or journal.stat().st_nlink != 1:
            continue
        if journal.stat().st_size > 8 * 1024 * 1024:
            raise ValueError('Recovery journal exceeds bounded scan size')
        events = [json.loads(line) for line in journal.read_text(encoding='utf-8').splitlines() if line]
        identity = next((e for e in events if e.get('type') == 'session'), {})
        if Path(identity.get('workspace', '')).absolute() != box.root:
            continue
        for index, event in enumerate(events):
            if event.get('type') != 'tool' or event.get('name') != 'write_file' or event.get('allowed') is not True:
                continue
            result = event.get('result', {})
            args = event.get('arguments', {})
            if result.get('ok') is not True or box._path(args.get('path')) != target:
                continue
            matches.append((session.name, index, session, args, result))
    if not matches:
        raise ValueError('No recorded successful overwrite for this workspace and path')
    for _, _, session, args, receipt in sorted(matches, key=lambda item: item[:2], reverse=True):
        backup = Path(receipt.get('backup') or '')
        if backup.parent != session or not backup.name.startswith('backup-') or _linked(backup) or backup.stat().st_nlink != 1:
            raise ValueError('No valid original backup in the recorded session')
        if backup.stat().st_size > MAX_BYTES:
            raise ValueError('Recovery backup exceeds size limit')
        if backup.read_bytes() != box._text(args.get('content')):
            break
    else:
        raise ValueError('Only unchanged writes found; no meaningful overwrite to restore')
    if not target.is_file() or target.stat().st_size > MAX_BYTES or backup.stat().st_size > MAX_BYTES:
        raise ValueError('Recovery supports regular files up to 64 KiB')
    current = target.read_bytes()
    expected = box._text(args.get('content'))
    original = backup.read_bytes()
    if current == original:
        return {'ok': True, 'already_restored': True, 'path': relative}
    if current != expected:
        raise ValueError('File changed after recorded write; refusing to overwrite newer content')
    preserved = box.session_dir / ('backup-' + uuid.uuid4().hex)
    preserved.write_bytes(current)
    temporary = target.parent / ('.qwen-restore-' + uuid.uuid4().hex)
    with temporary.open('xb') as stream:
        stream.write(original)
        stream.flush()
        os.fsync(stream.fileno())
    if box._path(relative).read_bytes() != current:
        raise ValueError('File changed during recovery; preserved evidence, no replacement')
    os.replace(temporary, target)
    return {'ok': True, 'path': relative, 'restored_bytes': len(original), 'backup': str(preserved),
            'source_session': session.name, 'verified': target.read_bytes() == original}
