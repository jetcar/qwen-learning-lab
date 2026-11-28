from pathlib import Path
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch, Mock

from lab.agent_tools import ToolBox, MAX_BYTES, _capture, _docker_executable


class AgentToolsTests(unittest.TestCase):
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
        self.assertIn(str(self.session), mount)
        self.assertNotIn(str(self.root), mount)
        self.assertTrue(mount.endswith(",dst=/main.py,readonly"))
        self.assertEqual(list(self.session.glob("python-*/main.py"))[0].read_text(), "print(1+1)")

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
