"""Restricted tools for the interactive agent; authorization belongs to the CLI."""
from pathlib import Path, PureWindowsPath
import os
import re
import stat
import subprocess
import threading
import uuid

MAX_BYTES = 64 * 1024
MAX_OUTPUT = 16 * 1024
TOOLS = {
    "list_files": "List up to 200 immediate visible entries. Args: {path?: relative directory, default '.'}.",
    "read_file": "Read a UTF-8 file up to 64 KiB. Args: {path: relative file}.",
    "write_file": "Write up to 64 KiB of UTF-8, backing up an existing file. Args: {path: relative file, content: string}.",
    "run_python": "Run Python in isolated Docker for up to 30 seconds, without network or project files. Args: {code: Python source string up to 64 KiB}.",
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
    def __init__(self, root: Path, session_dir: Path):
        self.root = Path(root).absolute()
        self.session_dir = Path(session_dir).absolute()
        for base in (self.root, self.session_dir):
            for part in (base, *base.parents):
                if part.exists() and _linked(part):
                    raise ValueError("Workspace and session paths cannot contain links or junctions")
        if not self.root.is_dir():
            raise ValueError("Workspace must be an existing directory")
        self.session_dir.mkdir(parents=True, exist_ok=True)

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
            allowed = {"list_files": {"path"}, "read_file": {"path"}, "write_file": {"path", "content"}, "run_python": {"code"}}[name]
            if set(args) - allowed:
                raise ValueError("Unexpected tool arguments")
            if name == "run_python":
                return self._run_python(args["code"])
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
            data = self._text(content)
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
            return {"ok": False, "error": str(exc)[:2000]}

    @staticmethod
    def _text(value):
        if not isinstance(value, str):
            raise ValueError("Expected text")
        data = value.encode("utf-8")
        if len(data) > MAX_BYTES:
            raise ValueError("Text exceeds 64 KiB limit")
        return data

    def _run_python(self, code):
        data = self._text(code)
        docker = _docker_executable(self.root)
        run = self.session_dir / ("python-" + uuid.uuid4().hex)
        run.mkdir()
        source = run / "main.py"
        source.write_bytes(data)
        container = "qwen-agent-" + uuid.uuid4().hex
        argv = [docker, "run", "--pull=never", "--name", container, "--network=none", "--read-only",
                "--user=65534:65534", "--cap-drop=ALL", "--security-opt=no-new-privileges", "--memory=256m",
                "--cpus=1", "--pids-limit=64", "--ulimit", "fsize=1048576:1048576",
                "--log-driver=none",
                "--tmpfs", "/tmp:rw,noexec,nosuid,size=16m", "--mount", f"type=bind,src={source},dst=/main.py,readonly",
                "python:3.12-alpine", "python", "-I", "-B", "/main.py"]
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
