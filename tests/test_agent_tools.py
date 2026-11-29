from pathlib import Path
import os
import json
import hashlib
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch, Mock

from lab.agent_tools import ToolBox, MAX_BYTES, _capture, _docker_executable


class AgentToolsTests(unittest.TestCase):
    def test_git_source_root_must_exist(self):
        with self.assertRaisesRegex(ValueError, "Git source root must be an existing directory"):
            ToolBox(self.root, self.session, git_source_root=self.root / 'missing')
        with self.assertRaisesRegex(ValueError, "Git source root must be an absolute path"):
            ToolBox(self.root, self.session, git_source_root='relative-source')

    @unittest.skipUnless(shutil.which('git'), "Git unavailable")
    def test_explicit_git_source_restores_only_into_workspace_target(self):
        source_root = Path(self.temp.name) / 'source-repo'
        (source_root / 'candidate').mkdir(parents=True)
        source = source_root / 'candidate' / 'module.py'
        source.write_text("value = 'trusted source'\n")
        git = shutil.which('git')
        subprocess.run([git, '-C', str(source_root), 'init', '-q'], check=True, capture_output=True)
        subprocess.run([git, '-C', str(source_root), 'add', '--', 'candidate/module.py'],
                       check=True, capture_output=True)
        subprocess.run([git, '-C', str(source_root), '-c', 'user.name=Harness Test',
                        '-c', 'user.email=harness@example.invalid', 'commit', '-qm', 'source version'],
                       check=True, capture_output=True)
        commit = subprocess.run([git, '-C', str(source_root), 'rev-parse', 'HEAD'], check=True,
                                capture_output=True, text=True).stdout.strip()

        (self.root / 'candidate').mkdir()
        target = self.root / 'candidate' / 'module.py'
        target.write_text("value = 'current workspace copy'\n")
        box = ToolBox(self.root, self.session, git_source_root=source_root)
        history = box.execute('git_file_history', {'path': 'candidate/module.py'})
        self.assertTrue(history['ok'], history)
        self.assertEqual(history['commits'][0]['commit'], commit)
        restored = box.execute('restore_git_file', {
            'path': 'candidate/module.py', 'commit': commit,
            'expected_current_sha256': history['current_sha256'],
        })
        self.assertTrue(restored['ok'], restored)
        self.assertEqual(target.read_text(), "value = 'trusted source'\n")
        self.assertEqual(Path(restored['backup']).read_text(), "value = 'current workspace copy'\n")
        self.assertEqual(source.read_text(), "value = 'trusted source'\n")

    @unittest.skipUnless(shutil.which('git'), "Git unavailable")
    def test_git_file_history_reads_and_restores_one_exact_candidate_file(self):
        repo = self.root
        (repo / 'candidate').mkdir()
        target = repo / 'candidate' / 'assemble_login.py'
        other = repo / 'candidate' / 'unrelated.py'
        original = b"def assemble_login():\n    return 'original'\n"
        target.write_bytes(original)
        other.write_text("value = 'committed'\n")
        git = shutil.which('git')
        subprocess.run([git, '-C', str(repo), 'init', '-q'], check=True, capture_output=True)
        subprocess.run([git, '-C', str(repo), 'add', '--', 'candidate/assemble_login.py', 'candidate/unrelated.py'],
                       check=True, capture_output=True)
        subprocess.run([git, '-C', str(repo), '-c', 'user.name=Harness Test',
                        '-c', 'user.email=harness@example.invalid', 'commit', '-qm', 'baseline sources'],
                       check=True, capture_output=True)
        commit = subprocess.run([git, '-C', str(repo), 'rev-parse', 'HEAD'], check=True,
                                capture_output=True, text=True).stdout.strip()
        other.write_text("value = 'unrelated committed change'\n")
        subprocess.run([git, '-C', str(repo), 'add', '--', 'candidate/unrelated.py'],
                       check=True, capture_output=True)
        subprocess.run([git, '-C', str(repo), '-c', 'user.name=Harness Test',
                        '-c', 'user.email=harness@example.invalid', 'commit', '-qm', 'unrelated change'],
                       check=True, capture_output=True)
        unrelated_commit = subprocess.run([git, '-C', str(repo), 'rev-parse', 'HEAD'], check=True,
                                          capture_output=True, text=True).stdout.strip()
        target.write_bytes(b"# erroneous replacement\n")
        other.write_text("value = 'uncommitted unrelated change'\n")

        history = self.box.execute('git_file_history', {'path': 'candidate/assemble_login.py'})
        self.assertTrue(history['ok'], history)
        self.assertTrue(history['tracked'])
        self.assertEqual(history['commits'][0]['commit'], commit)
        self.assertIn('candidate/assemble_login.py', history['worktree_status'])
        self.assertEqual(history['current_sha256'], hashlib.sha256(target.read_bytes()).hexdigest())

        source = self.box.execute('read_git_file', {'path': 'candidate/assemble_login.py', 'commit': commit})
        self.assertTrue(source['ok'], source)
        self.assertEqual(source['content'].encode(), original)
        self.assertEqual(source['sha256'], hashlib.sha256(original).hexdigest())
        unrelated_version = self.box.execute('read_git_file', {
            'path': 'candidate/assemble_login.py', 'commit': unrelated_commit,
        })
        self.assertFalse(unrelated_version['ok'])
        self.assertIn("not in the selected file's Git history", unrelated_version['error'])

        restored = self.box.execute('restore_git_file', {
            'path': 'candidate/assemble_login.py', 'commit': commit,
            'expected_current_sha256': history['current_sha256'],
        })
        self.assertTrue(restored['ok'], restored)
        self.assertTrue(restored['verified'])
        self.assertEqual(target.read_bytes(), original)
        self.assertEqual(Path(restored['backup']).read_bytes(), b"# erroneous replacement\n")
        provenance = json.loads(Path(restored['backup_manifest']).read_text())
        self.assertEqual(provenance['path'], 'candidate/assemble_login.py')
        self.assertEqual(provenance['restored_commit'], commit)
        self.assertEqual(other.read_text(), "value = 'uncommitted unrelated change'\n")
        status = subprocess.run([git, '-C', str(repo), 'status', '--short'], check=True,
                                capture_output=True, text=True).stdout
        self.assertIn('candidate/unrelated.py', status)
        self.assertNotIn('candidate/assemble_login.py', status)

    @unittest.skipUnless(shutil.which('git'), "Git unavailable")
    def test_git_restore_rejects_stale_inspection_and_non_candidate_paths(self):
        repo = self.root
        (repo / 'candidate').mkdir()
        target = repo / 'candidate' / 'source.py'
        target.write_text("value = 'original'\n")
        git = shutil.which('git')
        subprocess.run([git, '-C', str(repo), 'init', '-q'], check=True, capture_output=True)
        subprocess.run([git, '-C', str(repo), 'add', '--', 'candidate/source.py'], check=True, capture_output=True)
        subprocess.run([git, '-C', str(repo), '-c', 'user.name=Harness Test',
                        '-c', 'user.email=harness@example.invalid', 'commit', '-qm', 'baseline'],
                       check=True, capture_output=True)
        commit = subprocess.run([git, '-C', str(repo), 'rev-parse', 'HEAD'], check=True,
                                capture_output=True, text=True).stdout.strip()
        history = self.box.execute('git_file_history', {'path': 'candidate/source.py'})
        target.write_text("value = 'changed after inspection'\n")
        before = target.read_bytes()
        stale = self.box.execute('restore_git_file', {
            'path': 'candidate/source.py', 'commit': commit,
            'expected_current_sha256': history['current_sha256'],
        })
        self.assertFalse(stale['ok'])
        self.assertIn('changed after inspection', stale['error'])
        self.assertEqual(target.read_bytes(), before)
        self.assertFalse(self.box.execute('git_file_history', {'path': 'reference/secret.py'})['ok'])
        self.assertFalse(self.box.execute('read_git_file', {
            'path': 'candidate/source.py', 'commit': '../HEAD',
        })['ok'])

    @patch('lab.agent_tools._capture')
    def test_default_import_roots_are_snapshotted_and_can_be_overridden(self, capture):
        (self.root/'candidate').mkdir()
        (self.root/'candidate/app.py').write_text('value=1')
        (self.root/'checks').mkdir()
        (self.root/'checks/test_app.py').write_text('import unittest\n')
        box = ToolBox(self.root, self.session, test_python_path=['candidate'])
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv)
        self.assertTrue(box.execute('run_tests', {'start_dir':'checks'})['ok'])
        self.assertIn("'/project/candidate'", next(self.session.glob('python-*/main.py')).read_text())
        self.assertTrue(next(self.session.glob('tests-*/project/candidate/app.py')).is_file())
        with self.assertRaises(ValueError):
            ToolBox(self.root, self.session, test_python_path=['../outside'])
        other = ToolBox(self.root, self.session/'override', test_python_path=['candidate'])
        capture.side_effect = None
        capture.return_value = {'exit_code':1,'output':'no receipt','truncated':False}
        other.execute('run_tests', {'start_dir':'checks', 'python_path':[]})
        self.assertNotIn('/project/candidate', next(other.session_dir.glob('python-*/main.py')).read_text())

    def test_invalid_python_write_preserves_existing_file(self):
        target = self.root / 'module.py'
        target.write_text('value = 1\n')
        result = self.box.execute('write_file', {'path':'module.py', 'content':"value = 'line\nbreak'"})
        self.assertFalse(result['ok'])
        self.assertIn('syntax rejected', result['error'])
        self.assertEqual(target.read_text(), 'value = 1\n')
        self.assertEqual(list(self.session.glob('backup-*')), [])
        self.assertTrue(self.box.execute('write_file', {'path':'module.py', 'content':'value = chr(10)'})['ok'])

    def test_protected_reference_is_readable_but_never_writable(self):
        (self.root / 'reference').mkdir()
        original = self.root / 'reference' / 'requirements.txt'
        original.write_text('original')
        box = ToolBox(self.root, self.session, protected_paths=['reference'])
        self.assertTrue(box.execute('read_file', {'path':'reference/requirements.txt'})['ok'])
        for path in ('reference/requirements.txt', 'reference/new.py', 'reference/sub/new.py'):
            result = box.execute('write_file', {'path':path, 'content':'changed'})
            self.assertFalse(result['ok'])
            self.assertIn('Permission denied', result['error'])
        self.assertEqual(original.read_text(), 'original')
        self.assertFalse((self.root / 'reference/sub').exists())
        self.assertTrue(box.execute('write_file', {'path':'candidate/new.py','content':'pass'})['ok'])

    @patch('lab.agent_tools._capture')
    def test_web_runtime_applies_only_to_tests(self, capture):
        self.box = ToolBox(self.root, self.session, test_runtime='web')
        (self.root / 'test_web.py').write_text('import unittest\n')
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv)
        self.box.execute('run_tests', {})
        self.assertIn('qwen-test-web:5', capture.call_args.args[0])
        self.assertIn('--network=none', capture.call_args.args[0])
        capture.side_effect = None
        capture.return_value = {'exit_code': 0, 'output': '1', 'truncated': False}
        self.box.execute('run_python', {'code':'print(1)'})
        self.assertIn('python:3.12-alpine', capture.call_args.args[0])
        self.assertNotIn('qwen-test-web:5', capture.call_args.args[0])

    def test_web_test_image_includes_sqlalchemy_dependency(self):
        dockerfile = Path(__file__).parents[1] / 'sandbox' / 'web' / 'Dockerfile'
        requirements = dockerfile.read_text(encoding='utf-8')
        self.assertIn('mcp==2.3.0', requirements)
        self.assertIn("SQLAlchemy[asyncio]==2.1.9", requirements)

    def test_missing_path_has_recovery_code(self):
        for tool in ('list_files', 'read_file'):
            result = self.box.execute(tool, {'path':'nonexistent'})
            self.assertFalse(result['ok'])
            self.assertEqual(result['error_code'], 'path_not_found')
            self.assertIn('list_files', result['recovery'])

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "project"
        self.root.mkdir()
        self.session = Path(self.temp.name) / "session"
        self.box = ToolBox(self.root, self.session)
        self.docker = str(Path(self.temp.name) / "trusted" / "docker.exe")
        patcher = patch("lab.agent_tools._docker_executable", return_value=self.docker)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_read_write_backup_and_no_delete(self):
        result = self.box.execute("write_file", {"path": "sub/a.py", "content": "original"})
        self.assertTrue(result["ok"])
        result = self.box.execute("write_file", {"path": "sub/a.py", "content": "replacement"})
        self.assertEqual(Path(result["backup"]).read_text(), "original")
        self.assertEqual(self.box.execute("read_file", {"path": "sub/a.py"})["content"], "replacement")
        self.assertFalse(self.box.execute("delete_file", {"path": "sub/a.py"})["ok"])

    def test_escape_secrets_windows_names_rejected(self):
        for path in ("../out", "a/../../out", "/tmp/out", "C:/out", "C:out", "\\\\server\\share",
                     "\\\\?\\C:\\out", "a:stream", "a/../b", ".git/config", ".env", ".env.local",
                     ".qwen-agent/config.json", "folder/NUL.txt", "CON", "COM1.py", "LPT².log", "a. /x",
                     "x.", "secrets/password", "cert.pem", "bad\x00name"):
            with self.subTest(path=path):
                self.assertFalse(self.box.execute("write_file", {"path": path, "content": "x"})["ok"])
        self.assertEqual(list(self.root.iterdir()), [])

    def test_session_not_exposed_and_listing_filters_secrets(self):
        box = ToolBox(self.root, self.root / ".qwen-agent" / "session")
        (self.root / ".env").write_text("secret")
        (self.root / "public.py").write_text("pass")
        self.assertEqual(box.execute("list_files", {})["entries"], [{"name": "public.py", "type": "file"}])
        self.assertFalse(box.execute("read_file", {"path": ".qwen-agent/session/x"})["ok"])

    def test_limits_and_arguments(self):
        (self.root / "large").write_bytes(b"x" * (MAX_BYTES + 1))
        self.assertFalse(self.box.execute("read_file", {"path": "large"})["ok"])
        self.assertFalse(self.box.execute("write_file", {"path": "x", "content": "x" * (MAX_BYTES + 1)})["ok"])
        self.assertFalse(self.box.execute("run_python", {"code": "x", "shell": True})["ok"])
        self.assertFalse(self.box.execute("read_file", {})["ok"])

    def test_symlink_escape(self):
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        try:
            (self.root / "link").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Symlink creation unavailable")
        self.assertFalse(self.box.execute("write_file", {"path": "link/x", "content": "x"})["ok"])
        self.assertEqual(list(outside.iterdir()), [])

    def test_hardlink_escape(self):
        outside = Path(self.temp.name) / "outside"
        outside.write_text("original")
        os.link(outside, self.root / "link")
        self.assertFalse(self.box.execute("write_file", {"path": "link", "content": "x"})["ok"])
        self.assertFalse(self.box.execute("read_file", {"path": "link"})["ok"])
        self.assertEqual(outside.read_text(), "original")

    @patch("lab.agent_tools._capture")
    def test_python_docker_isolation(self, capture):
        capture.return_value = {"exit_code": 0, "output": "2\n", "truncated": False}
        result = self.box.execute("run_python", {"code": "print(1+1)"})
        self.assertTrue(result["ok"])
        argv, timeout = capture.call_args.args
        self.assertEqual(argv[0], self.docker)
        self.assertTrue(Path(argv[0]).is_absolute())
        self.assertFalse(Path(argv[0]).is_relative_to(self.root))
        self.assertEqual(timeout, 30)
        for flag in ("--network=none", "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
                     "--pull=never", "--memory=256m", "--pids-limit=64"):
            self.assertIn(flag, argv)
        self.assertNotIn("--rm", argv)
        self.assertIn("--log-driver=none", argv)
        self.assertNotIn("--log-opt", argv)
        mount = argv[argv.index("--mount") + 1]
        self.assertIn('qwen-sandbox-', mount)
        self.assertNotIn(str(self.root), mount)
        self.assertTrue(mount.endswith(",dst=/main.py,readonly"))
        self.assertEqual(list(self.session.glob("python-*/main.py"))[0].read_text(), "print(1+1)")

    def _test_receipt(self, argv, count=1, exit_code=0, skipped=0):
        source = next(self.session.glob("python-*/main.py")).read_text()
        marker = re.search(r"QWEN_TEST_RECEIPT_[a-f0-9]+:", source).group()
        return {"exit_code": exit_code, "output": marker + json.dumps({"tests_run": count, "skipped": skipped, "successful": True}), "truncated": False}

    @patch("lab.agent_tools._capture")
    def test_run_tests_snapshot_filters_and_sandbox(self, capture):
        (self.root / "test_example.py").write_text("import unittest\n")
        (self.root / "candidate").mkdir()
        (self.root / "candidate" / "app.py").write_text("VALUE=2\n")
        for folder in (".secrets", ".git", "sessions", ".venv"):
            (self.root / folder).mkdir()
            (self.root / folder / "private.py").write_text("SECRET='no'\n")
        (self.root / ".env.py").write_text("SECRET='no'\n")
        (self.root / "data.json").write_text("sensitive")
        outside = Path(self.temp.name) / "private.py"
        outside.write_text("SECRET='no'\n")
        os.link(outside, self.root / "hardlinked.py")
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv)
        result = self.box.execute("run_tests", {"python_path": ["candidate"]})
        self.assertTrue(result["ok"])
        self.assertEqual(result["tests_run"], 1)
        snapshot = next(self.session.glob("tests-*/project"))
        self.assertEqual(sorted(p.relative_to(snapshot).as_posix() for p in snapshot.rglob("*.py")),
                         ["candidate/app.py", "test_example.py"])
        argv, timeout = capture.call_args.args
        self.assertEqual(argv[0], self.docker)
        self.assertEqual(timeout, 30)
        for flag in ("--network=none", "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
                     "--memory=256m", "--pids-limit=64", "--pull=never", "--workdir=/project"):
            self.assertIn(flag, argv)
        staging = Path(json.loads(next(self.session.glob("python-*/staging.json")).read_text())["path"])
        staged_project = staging / "project"
        self.assertIn(f"type=bind,src={staged_project},dst=/project,readonly", argv)
        self.assertEqual(sorted(p.relative_to(staged_project).as_posix() for p in staged_project.rglob("*")),
                         sorted(p.relative_to(snapshot).as_posix() for p in snapshot.rglob("*")))
        for source in snapshot.rglob("*.py"):
            self.assertEqual(source.read_bytes(), (staged_project / source.relative_to(snapshot)).read_bytes())
        self.assertIn("'/project/candidate'", next(self.session.glob("python-*/main.py")).read_text())

    @patch("lab.agent_tools._capture")
    def test_run_tests_zero_or_missing_receipt_never_passes(self, capture):
        (self.root / "test_empty.py").write_text("pass\n")
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv, count=0)
        result = self.box.execute("run_tests", {})
        self.assertFalse(result["ok"])
        self.assertEqual(result["tests_run"], 0)
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv, count=2, skipped=2)
        self.assertFalse(self.box.execute("run_tests", {})["ok"])
        capture.side_effect = None
        capture.return_value = {"exit_code": 0, "output": "all fine", "truncated": False}
        self.assertFalse(self.box.execute("run_tests", {})["ok"])

    @patch("lab.agent_tools._capture")
    def test_run_tests_bounds_and_paths_fail_before_execution(self, capture):
        for args in ({"start_dir": "../other"}, {"pattern": "../test*.py"},
                     {"python_path": ["../other"]}, {"python_path": "."}):
            self.assertFalse(self.box.execute("run_tests", args)["ok"])
        for index in range(201):
            (self.root / f"module_{index}.py").write_text("pass\n")
        self.assertIn("200 Python/HTML files", self.box.execute("run_tests", {})["error"])
        capture.assert_not_called()

    @patch("lab.agent_tools._capture")
    def test_explicit_test_and_import_roots_exclude_history(self, capture):
        for name in ("checks", "candidate", "history"):
            (self.root / name).mkdir()
        (self.root / "checks/test_app.py").write_text("pass\n")
        (self.root / "candidate/app.py").write_text("VALUE=1\n")
        for index in range(201):
            (self.root / "history" / f"old_{index}.py").write_text("pass\n")
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv)
        result = self.box.execute("run_tests", {"start_dir": "checks", "python_path": ["candidate", "candidate"]})
        self.assertTrue(result["ok"])
        self.assertEqual(result["snapshot_files"], 2)
        snapshot = next(self.session.glob("tests-*/project"))
        self.assertFalse((snapshot / "history").exists())

    @patch("lab.agent_tools._capture")
    def test_run_tests_adds_discovery_parent_for_sibling_test_package_imports(self, capture):
        (self.root / "checks" / "tests").mkdir(parents=True)
        (self.root / "checks" / "tests" / "__init__.py").write_text("")
        (self.root / "checks" / "tests" / "test_helper.py").write_text("VALUE = 1\n")
        (self.root / "checks" / "tests" / "test_contract.py").write_text(
            "from tests.test_helper import VALUE\n"
        )
        (self.root / "candidate").mkdir()
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv)
        result = ToolBox(self.root, self.session, test_python_path=["candidate"]).execute(
            "run_tests",
            {"start_dir": "checks/tests", "pattern": "test_contract.py"},
        )
        self.assertTrue(result["ok"])
        generated = next(self.session.glob("python-*/main.py")).read_text()
        self.assertIn("sys.path[:0] = ['/project', '/project/checks', '/project/candidate']", generated)

    @patch("lab.agent_tools._capture")
    def test_snapshot_preserves_html_but_excludes_private_and_other_files(self, capture):
        (self.root / "test_template.py").write_text("pass\n")
        (self.root / "templates").mkdir()
        (self.root / "templates/login.html").write_text("<h1>Sign in</h1>")
        (self.root / ".secrets").mkdir()
        (self.root / ".secrets/private.html").write_text("private")
        (self.root / "data.db").write_bytes(b"private")
        capture.side_effect = lambda argv, timeout: self._test_receipt(argv)
        result = self.box.execute("run_tests", {})
        self.assertTrue(result["ok"])
        snapshot = next(self.session.glob("tests-*/project"))
        self.assertEqual((snapshot / "templates/login.html").read_text(), "<h1>Sign in</h1>")
        self.assertFalse((snapshot / ".secrets/private.html").exists())
        self.assertFalse((snapshot / "data.db").exists())
        self.assertEqual(result["snapshot_files"], 2)

    @patch("lab.agent_tools._capture")
    def test_timeout_stops_exact_container_without_removing(self, capture):
        capture.side_effect = [subprocess.TimeoutExpired("docker", 30), {"exit_code": 0, "output": "", "truncated": False}]
        result = self.box.execute("run_python", {"code": "while True: pass"})
        self.assertFalse(result["ok"])
        self.assertEqual(capture.call_args.args[0], [self.docker, "kill", result["container"]])

    @patch("lab.agent_tools._capture")
    def test_interruption_stops_owned_container_and_propagates(self, capture):
        capture.side_effect = [KeyboardInterrupt(), {"exit_code": 0, "output": "", "truncated": False}]
        with self.assertRaises(KeyboardInterrupt):
            self.box.execute("run_python", {"code": "while True: pass"})
        launch = capture.call_args_list[0].args[0]
        container = launch[launch.index("--name") + 1]
        self.assertEqual(capture.call_args_list[1].args[0], [self.docker, "kill", container])

    def test_docker_resolution_skips_workspace_and_relative_path_entries(self):
        trusted = Path(self.temp.name) / "trusted"
        trusted.mkdir()
        filename = "docker.exe" if os.name == "nt" else "docker"
        for folder in (trusted, self.root):
            target = folder / filename
            target.write_text("test")
            target.chmod(0o700)
        with patch("lab.agent_tools.os.get_exec_path", return_value=["", ".", str(self.root), str(trusted)]):
            self.assertEqual(_docker_executable(self.root), str(trusted / filename))
        with patch("lab.agent_tools.os.get_exec_path", return_value=["", ".", str(self.root)]):
            with self.assertRaises(ValueError):
                _docker_executable(self.root)

    @patch("lab.agent_tools.subprocess.Popen")
    def test_capture_interrupt_kills_client_process(self, popen):
        process = Mock()
        process.stdout.read.return_value = b""
        process.wait.side_effect = [KeyboardInterrupt(), 0]
        popen.return_value = process
        with self.assertRaises(KeyboardInterrupt):
            _capture(["docker", "run"], 30)
        process.kill.assert_called_once_with()
        process.stdout.close.assert_called_once_with()

    @patch("lab.agent_tools._capture")
    def test_interrupted_container_stop_failure_is_reported(self, capture):
        capture.side_effect = [KeyboardInterrupt(), {"exit_code": 1, "output": "daemon unavailable", "truncated": False}]
        with self.assertRaisesRegex(RuntimeError, "could not confirm stopping container qwen-agent-.*daemon unavailable"):
            self.box.execute("run_python", {"code": "while True: pass"})

    @patch("lab.agent_tools.os.replace", side_effect=OSError("replace failed"))
    def test_failed_atomic_replace_preserves_original(self, replace):
        (self.root / "a.py").write_text("original")
        result = self.box.execute("write_file", {"path": "a.py", "content": "new"})
        self.assertFalse(result["ok"])
        self.assertEqual((self.root / "a.py").read_text(), "original")
        self.assertEqual(next(self.session.glob("backup-*")).read_text(), "original")

    @unittest.skipUnless(hasattr(os, "mkfifo"), "FIFO unavailable on Windows")
    def test_fifo_read_is_rejected_before_open(self):
        os.mkfifo(self.root / "pipe")
        self.assertFalse(self.box.execute("read_file", {"path": "pipe"})["ok"])


if __name__ == "__main__":
    unittest.main()
