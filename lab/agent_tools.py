"""Restricted tools for the interactive agent; authorization belongs to the CLI."""
from pathlib import Path, PureWindowsPath
import json
import os
import re
import stat
import subprocess
import threading
import tempfile
import shutil
import uuid
import ast

MAX_BYTES = 64 * 1024
MAX_OUTPUT = 16 * 1024
TOOLS = {
    "restore_file": "Undo the latest recorded CLI overwrite using its saved backup, including protected files. Refuses newer changes. Args: {path: relative file}. No replacement content accepted.",
    "list_files": "List up to 200 immediate visible entries. Args: {path?: relative directory, default '.'}.",
    "read_file": "Read a UTF-8 file up to 64 KiB. Args: {path: relative file}.",
    "write_file": "Write up to 64 KiB of UTF-8, backing up an existing file. Args: {path: relative file, content: string}.",
    "run_python": "Run Python in isolated Docker for up to 30 seconds, without network or project files. Args: {code: Python source string up to 64 KiB}.",
    "run_tests": "Run Python unittest discovery against a readonly snapshot of project Python files in isolated Docker, without network or installed dependencies. Requires at least one test. Args: {start_dir?: relative directory default '.', pattern?: filename pattern default 'test*.py', python_path?: list of up to 8 relative import directories}.",
}


def _linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def _safe_component(part):
    name = part.casefold()
    return not (name in {".git", ".qwen-agent", ".ssh", ".aws", ".secrets", "secrets"}
                or name.startswith(".env") or name.endswith((".pem", ".key", ".pfx", ".p12"))
                or name in {"credentials", "credentials.json", "id_rsa", "id_ed25519"}
                or part.endswith((" ", ".")) or re.match(r"^(con|prn|aux|nul|com[0-9¹²³]|lpt[0-9¹²³])(?:\.|$)", name)
                or any(ord(c) < 32 or c in ':*?"<>|' for c in part))


def _docker_executable(root):
    """Resolve PATH explicitly without Windows' implicit current-directory lookup."""
    root = root.resolve()
    for directory in os.get_exec_path():
        base = Path(directory)
        if not base.is_absolute():
            continue
        candidate = base / ("docker.exe" if os.name == "nt" else "docker")
        if candidate.resolve().is_relative_to(root):
            continue
        try:
            if any(_linked(part) for part in (candidate, *candidate.parents)):
                continue
            if candidate.is_file() and os.access(candidate, os.X_OK):
                return str(candidate)
        except OSError:
            continue
    raise ValueError("Docker executable was not found on absolute PATH entries outside the workspace")


def _capture(argv, timeout):
    """Drain output continuously, retaining only a bounded prefix."""
    process = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               cwd=str(Path(argv[0]).parent))
    output = bytearray()
    truncated = [False]

    def drain():
        while True:
            chunk = process.stdout.read(4096)
            if not chunk:
                break
            available = max(0, MAX_OUTPUT - len(output))
            output.extend(chunk[:available])
            truncated[0] |= len(chunk) > available

    reader = threading.Thread(target=drain, daemon=True)
    reader.start()
    try:
        process.wait(timeout=timeout)
    except (subprocess.TimeoutExpired, KeyboardInterrupt):
        process.kill()
        process.wait()
        reader.join(timeout=2)
        if not reader.is_alive():
            process.stdout.close()
        raise
    reader.join(timeout=2)
    if not reader.is_alive():
        process.stdout.close()
    return {"exit_code": process.returncode, "output": output.decode("utf-8", errors="replace"),
            "truncated": truncated[0]}


class ToolBox:
    def __init__(self, root: Path, session_dir: Path, test_runtime='stdlib', protected_paths=(), test_python_path=()):
        self.test_image = {'stdlib': 'python:3.12-alpine', 'web': 'qwen-test-web:5'}[test_runtime]
        self.root = Path(root).absolute()
        self.session_dir = Path(session_dir).absolute()
        for base in (self.root, self.session_dir):
            for part in (base, *base.parents):
                if part.exists() and _linked(part):
                    raise ValueError("Workspace and session paths cannot contain links or junctions")
        if not self.root.is_dir():
            raise ValueError("Workspace must be an existing directory")
        self.session_dir.mkdir(parents=True, exist_ok=True)
        self.protected_paths = tuple(self._path(p) for p in protected_paths)
        self.test_python_path = list(test_python_path)
        if len(self.test_python_path) > 8:
            raise ValueError('At most 8 default test import directories are permitted')
        for entry in self.test_python_path:
            if not self._path(entry).is_dir():
                raise ValueError('Default test import directories must exist inside workspace')

    def _path(self, value):
        if not isinstance(value, str) or not value or len(value) > 1024:
            raise ValueError("Expected a nonempty relative path up to 1024 characters")
        win = PureWindowsPath(value)
        if win.drive or win.root or value.startswith(("/", "\\")):
            raise ValueError("Absolute paths are forbidden")
        parts = value.replace("\\", "/").split("/")
        if any(p == ".." or (p not in {"", "."} and not _safe_component(p)) for p in parts):
            raise ValueError("Forbidden path: traversal, secrets, metadata or reserved name")
        current = self.root
        for part in parts:
            if part in {"", "."}:
                continue
            current = current / part
            try:
                current.lstat()
            except FileNotFoundError:
                pass
            else:
                if _linked(current):
                    raise ValueError("Links and junctions are forbidden")
                if current.is_file() and current.stat().st_nlink > 1:
                    raise ValueError("Hard-linked files are forbidden")
        resolved = current.resolve()
        if not resolved.is_relative_to(self.root.resolve()) or resolved.is_relative_to(self.session_dir.resolve()):
            raise ValueError("Path is outside permitted project files")
        return current

    def execute(self, name, args):
        try:
            if name not in TOOLS or not isinstance(args, dict):
                raise ValueError("Unknown tool or invalid arguments")
            allowed = {"restore_file": {"path"}, "list_files": {"path"}, "read_file": {"path"}, "write_file": {"path", "content"}, "run_python": {"code"}, "run_tests": {"start_dir", "pattern", "python_path"}}[name]
            if set(args) - allowed:
                raise ValueError("Unexpected tool arguments")
            if name == 'restore_file':
                from .agent_recovery import restore
                return restore(self, args['path'])
            if name == "run_python":
                return self._run_python(args["code"])
            if name == "run_tests":
                return self._run_tests(args)
            path = self._path(args.get("path", ".") if name == "list_files" else args["path"])
            if name == "list_files":
                entries = []
                truncated = False
                with os.scandir(path) as children:
                    for child in children:
                        try:
                            candidate = self._path(str(Path(child.path).relative_to(self.root)))
                        except ValueError:
                            continue
                        if len(entries) >= 200:
                            truncated = True
                            break
                        entries.append({"name": child.name, "type": "directory" if candidate.is_dir() else "file"})
                return {"ok": True, "entries": sorted(entries, key=lambda x: x["name"]), "truncated": truncated}
            if name == "read_file":
                if not stat.S_ISREG(path.stat().st_mode):
                    raise ValueError("Target must be a regular file")
                with path.open("rb") as source:
                    data = source.read(MAX_BYTES + 1)
                if len(data) > MAX_BYTES:
                    raise ValueError("File exceeds 64 KiB limit")
                return {"ok": True, "content": data.decode("utf-8")}
            content = args["content"]
            if any(path == protected or path.is_relative_to(protected) for protected in self.protected_paths):
                raise ValueError('Permission denied: path is protected by the CLI owner')
            data = self._text(content)
            if path.suffix.lower() == '.py':
                try:
                    ast.parse(content)
                except SyntaxError as exc:
                    return {'ok': False, 'error': f'Python syntax rejected before writing: {exc.msg}, line {exc.lineno}, column {exc.offset}. File unchanged.',
                            'recovery': 'Correct the source before retrying. For a newline inside a quoted string use an escaped backslash-n in Python source (double-escaped in JSON), or chr(10). Do not repeat identical content.'}
            if path.exists() and (not path.is_file() or path.stat().st_size > MAX_BYTES):
                raise ValueError("Existing target must be a regular file up to 64 KiB")
            backup = None
            if path.exists():
                backup = self.session_dir / ("backup-" + uuid.uuid4().hex)
                backup.write_bytes(path.read_bytes())
            path.parent.mkdir(parents=True, exist_ok=True)
            temporary = path.parent / (".qwen-write-" + uuid.uuid4().hex)
            with temporary.open("xb") as output:
                output.write(data)
                output.flush()
                os.fsync(output.fileno())
            os.replace(temporary, path)
            return {"ok": True, "path": str(path.relative_to(self.root)), "bytes": len(data), "backup": str(backup) if backup else None}
        except (ValueError, OSError, KeyError, TypeError, UnicodeError, subprocess.SubprocessError) as exc:
            result = {"ok": False, "error": str(exc)[:2000]}
            if name in ('list_files', 'read_file', 'write_file') and isinstance(exc, (FileNotFoundError, NotADirectoryError)):
                result['error_code'] = 'path_not_found'
                result['recovery'] = 'Use list_files starting at . and discover existing paths. Do not guess paths or ask the user to locate project files.'
            return result

    @staticmethod
    def _text(value):
        if not isinstance(value, str):
            raise ValueError("Expected text")
        data = value.encode("utf-8")
        if len(data) > MAX_BYTES:
            raise ValueError("Text exceeds 64 KiB limit")
        return data

    def _run_tests(self, args):
        start = self._path(args.get("start_dir", "."))
        if not start.is_dir():
            raise ValueError("Test start_dir must be an existing directory")
        import_dirs = args.get("python_path", self.test_python_path)
        if not isinstance(import_dirs, list) or len(import_dirs) > 8:
            raise ValueError("python_path must be a list of up to 8 relative directories")
        import_paths = []
        snapshot_roots = [start]
        for entry in import_dirs:
            directory = self._path(entry)
            if not directory.is_dir():
                raise ValueError("python_path entries must be existing directories")
            import_paths.append("/project/" + directory.relative_to(self.root).as_posix())
            snapshot_roots.append(directory)
        pattern = args.get("pattern", "test*.py")
        if (not isinstance(pattern, str) or len(pattern) > 128
                or not re.fullmatch(r"[A-Za-z0-9_.*?\[\]-]+\.py", pattern)):
            raise ValueError("Test pattern must be a Python filename glob without directories")
        snapshot = self.session_dir / ("tests-" + uuid.uuid4().hex)
        project = snapshot / "project"
        project.mkdir(parents=True)
        count = total = visited = 0
        excluded = {".venv", "venv", "node_modules", "__pycache__", "sessions"}
        roots = []
        for directory in sorted(set(snapshot_roots), key=lambda path: len(path.parts)):
            if not any(directory.is_relative_to(parent) for parent in roots):
                roots.append(directory)
        walks = (entry for root in roots for entry in os.walk(root, followlinks=False))
        for directory, dirs, files in walks:
            allowed_dirs = []
            for name in dirs:
                visited += 1
                if visited > 5000:
                    raise ValueError("Project snapshot traversal exceeds 5000 entries")
                if name.casefold() in excluded:
                    continue
                try:
                    self._path(str((Path(directory) / name).relative_to(self.root)))
                except ValueError:
                    continue
                allowed_dirs.append(name)
            dirs[:] = allowed_dirs
            for name in files:
                visited += 1
                if visited > 5000:
                    raise ValueError("Project snapshot traversal exceeds 5000 entries")
                if Path(name).suffix.lower() not in {".py", ".html"}:
                    continue
                relative = (Path(directory) / name).relative_to(self.root)
                try:
                    source = self._path(str(relative))
                except ValueError:
                    continue
                if not stat.S_ISREG(source.stat().st_mode):
                    continue
                count += 1
                if count > 200:
                    raise ValueError("Project snapshot exceeds 200 Python/HTML files")
                with source.open("rb") as stream:
                    data = stream.read(8 * 1024 * 1024 - total + 1)
                total += len(data)
                if total > 8 * 1024 * 1024:
                    raise ValueError("Project snapshot exceeds 8 MiB")
                target = project / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
        relative_start = start.relative_to(self.root).as_posix()
        if not (project / relative_start).is_dir():
            raise ValueError("Test start_dir contains no included Python files")
        discovery_parent = ("." if relative_start == "."
                            else start.parent.relative_to(self.root).as_posix())
        discovery_import = ("/project" if discovery_parent == "."
                            else "/project/" + discovery_parent)
        test_import_paths = list(dict.fromkeys(["/project", discovery_import, *import_paths]))
        nonce = uuid.uuid4().hex
        marker = "QWEN_TEST_RECEIPT_" + nonce + ":"
        code = (
            "import sys, unittest, json\n"
            f"sys.path[:0] = {test_import_paths!r}\n"
            f"suite = unittest.defaultTestLoader.discover({relative_start!r}, pattern={pattern!r})\n"
            "result = unittest.TextTestRunner(verbosity=2).run(suite)\n"
            f"print({marker!r} + json.dumps({{'tests_run': result.testsRun, 'skipped': len(result.skipped), 'successful': result.wasSuccessful()}}), flush=True)\n"
            "sys.exit(0 if result.testsRun > len(result.skipped) and result.wasSuccessful() else 1)\n"
        )
        result = self._run_python(code, project=project)
        receipts = re.findall(re.escape(marker) + r"([^\r\n]+)", result.get("output", ""))
        receipt = None
        if len(receipts) == 1:
            try:
                receipt = json.loads(receipts[0])
            except ValueError:
                pass
        valid = (isinstance(receipt, dict) and type(receipt.get("tests_run")) is int
                 and type(receipt.get("skipped")) is int
                 and receipt["tests_run"] > receipt["skipped"] >= 0 and receipt.get("successful") is True)
        result["ok"] = bool(result.get("ok") and valid)
        result["tests_run"] = receipt.get("tests_run") if isinstance(receipt, dict) else None
        result["skipped"] = receipt.get("skipped") if isinstance(receipt, dict) else None
        result["snapshot_files"] = count
        result["snapshot_bytes"] = total
        if not valid and "error" not in result:
            result["error"] = "No successful positive test-count receipt; inspect test output"
        return result

    def _run_python(self, code, project=None):
        data = self._text(code)
        docker = _docker_executable(self.root)
        run = self.session_dir / ("python-" + uuid.uuid4().hex)
        run.mkdir()
        source = run / "main.py"
        source.write_bytes(data)
        # Docker Desktop may not expose the application-data session directory.
        # Retain original evidence and mount a short, private temporary snapshot.
        staging = Path(tempfile.mkdtemp(prefix='qwen-sandbox-'))
        mount_source = staging / 'main.py'
        mount_source.write_bytes(data)
        if project is not None:
            shutil.copytree(project, staging / 'project')
            project = staging / 'project'
        (run / 'staging.json').write_text(json.dumps({'path': str(staging)}), encoding='utf-8')
        container = "qwen-agent-" + uuid.uuid4().hex
        argv = [docker, "run", "--pull=never", "--name", container, "--network=none", "--read-only",
                "--user=65534:65534", "--cap-drop=ALL", "--security-opt=no-new-privileges", "--memory=256m",
                "--cpus=1", "--pids-limit=64", "--ulimit", "fsize=1048576:1048576",
                "--log-driver=none",
                "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m", "--mount", f"type=bind,src={mount_source},dst=/main.py,readonly",
                ]
        if project is not None:
            argv.extend(["--mount", f"type=bind,src={project},dst=/project,readonly", "--workdir=/project"])
        argv.extend([self.test_image if project is not None else "python:3.12-alpine", "python", "-I", "-B", "/main.py"])
        try:
            result = _capture(argv, 30)
        except KeyboardInterrupt:
            # The CLI interruption must not leave model code running in Docker.
            try:
                stopped = _capture([docker, "kill", container], 10)
            except (OSError, subprocess.SubprocessError) as exc:
                raise RuntimeError(f"Interrupted; could not stop container {container}: {exc}") from exc
            if stopped["exit_code"] != 0:
                raise RuntimeError(f"Interrupted; could not confirm stopping container {container}: {stopped['output']}")
            raise
        except subprocess.TimeoutExpired:
            stopped = _capture([docker, "kill", container], 10)
            return {"ok": False, "error": "Python exceeded 30-second timeout", "container": container,
                    "stop_exit_code": stopped["exit_code"]}
        return {"ok": result["exit_code"] == 0, "container": container, **result}
