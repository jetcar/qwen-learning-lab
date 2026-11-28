import json
from pathlib import Path
import tempfile
import unittest
from lab.agent_tools import ToolBox


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.root = base / 'project'
        (self.root / 'reference').mkdir(parents=True)
        self.target = self.root / 'reference' / 'requirements.txt'
        self.target.write_text('original dependencies')
        old = ToolBox(self.root, base / 'sessions' / '20260101-old')
        args = {'path': 'reference/requirements.txt', 'content': 'accidental overwrite'}
        receipt = old.execute('write_file', args)
        self.assertTrue(receipt['ok'])
        events = [{'type':'session', 'workspace': str(self.root)},
                  {'type':'tool','name':'write_file','allowed':True,'arguments':args,'result':receipt}]
        (old.session_dir / 'events.jsonl').write_text('\n'.join(json.dumps(e) for e in events))
        self.box = ToolBox(self.root, base / 'sessions' / '20260102-new', protected_paths=['reference'])

    def test_restore_protected_preimage_and_keep_both_backups(self):
        result = self.box.execute('restore_file', {'path':'reference/requirements.txt'})
        self.assertTrue(result['ok'], result)
        self.assertTrue(result['verified'])
        self.assertEqual(self.target.read_text(), 'original dependencies')
        self.assertEqual(Path(result['backup']).read_text(), 'accidental overwrite')
        self.assertTrue(self.box.execute('restore_file', {'path':'reference/requirements.txt'})['already_restored'])
        self.assertFalse(self.box.execute('write_file', {'path':'reference/requirements.txt','content':'bad'})['ok'])

    def test_newer_changes_are_preserved(self):
        self.target.write_text('newer user content')
        self.assertFalse(self.box.execute('restore_file', {'path':'reference/requirements.txt'})['ok'])
        self.assertEqual(self.target.read_text(), 'newer user content')

    def test_later_noop_write_does_not_hide_original_backup(self):
        session = self.box.session_dir.parent / '20260101-repeat'
        writer = ToolBox(self.root, session)
        args = {'path':'reference/requirements.txt','content':'accidental overwrite'}
        receipt = writer.execute('write_file', args)
        events = [{'type':'session','workspace':str(self.root)},
                  {'type':'tool','name':'write_file','allowed':True,'arguments':args,'result':receipt}]
        (session/'events.jsonl').write_text('\n'.join(json.dumps(e) for e in events))
        result = self.box.execute('restore_file', {'path':'reference/requirements.txt'})
        self.assertTrue(result['ok'], result)
        self.assertEqual(self.target.read_text(), 'original dependencies')

    def test_model_cannot_supply_content_or_backup_source(self):
        self.assertFalse(self.box.execute('restore_file', {'path':'reference/requirements.txt','content':'bad'})['ok'])
        self.assertFalse(self.box.execute('restore_file', {'path':'../outside'})['ok'])
        self.assertFalse(self.box.execute('restore_file', {'path':'unknown'})['ok'])
