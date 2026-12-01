# Interactive local CLI

Goal: a ready-to-run terminal application for talking to local Qwen and using
explicit tools with user-controlled access. This is controller development, not
Qwen-generated application code or model training.

Modules: agent_tools (bounded filesystem and Docker operations), agent (chat,
permission gate, session journal), installed qwen entry point. Build tools and
chat independently, then integrate and test.

Commands: `qwen --workspace PATH --profile ask`; `/help`, `/permissions`,
`/mode read-only|ask|edit`, `/tool NAME allow|ask|deny`, `/clear`, `/exit`.
Default ask profile permits reads, asks before writes and isolated execution.
Read-only denies writes/execution. Edit allows writes, asks for execution.
Profiles and per-tool overrides live only in the active session; project files
cannot grant permissions. Unknown tools and noninteractive approvals fail closed.
Show exact tool arguments before approval; backups before overwrites. No deletion,
host shell, outside-root access, arbitrary network or global configuration edits.

Conversation uses existing localhost Ollama transport and selected installed
model, bounded JSON action loop, journal and token counters outside project.
Python snippets execute through isolated Docker, never on the host. Existing
batch harness remains unchanged. No claim of full Codex feature parity.

Acceptance: installed command launches chat; fake and live local conversations
exercise tool round trips; denied actions never reach tools; filesystem escapes
are rejected; overwrites backed up; Docker isolation inspected; offline suite
passes. `python -m unittest discover -s tests -v` is the regression command.

Task execution can require evidence: repeat `--require-tool write_file
--require-tool run_tests` alongside `--prompt`. Required tools must return
`ok: true` before a final message is accepted. Python and HTML writes invalidate earlier
test success. Unsupported completion or blocker claims receive bounded corrective
feedback; a missing progress file is recoverable when writes are allowed.
`CLI_RESULT` records completed, incomplete, blocked or denied, successful/missing
tools and token counters. Non-completed prompt turns exit 2; runtime errors exit 1.
Tool success proves execution only, not application completeness or test adequacy.
Permissions remain authoritative; shorthand tool JSON is normalized before the
same permission and argument checks. No new tool permissions are inferred.

Docker mounts a retained temporary staging copy of the already filtered snapshot,
including Python files and HTML templates within the selected roots. Both count
toward the shared 200-file and 8-MiB limits; private paths remain excluded.
This avoids Desktop session-directory mount failures. The session records its path;
neither staging nor evidence is automatically deleted.

Missing filesystem paths return `error_code: path_not_found` and a discovery hint.
They do not justify ending a required-action turn as blocked: the model should
list existing directories and recover within its existing permissions and step
budget. Exhausting that budget remains incomplete, never successful.

`--test-runtime web` explicitly selects the locally built `qwen-test-web:5`
image for run_tests only. Build with `docker build -t qwen-test-web:5 sandbox/web`.
It provides FastAPI, httpx, itsdangerous, PyJWT, MCP, SQLAlchemy asyncio and asyncpg; other dependencies may still be missing. The
default and run_python keep the standard-library image. Model tool arguments
cannot select an image or install packages. Test isolation and network denial
remain unchanged. Building the trusted image requires network access.

Repeat `--protect-path reference` for owner-defined read-only subtrees. Reads
remain available, but write_file rejects changes before creating directories or
backups. Model instructions and tool arguments cannot remove these restrictions.
This prevents future writes; it does not repair prior unauthorized changes.

`restore_file` is denied in every profile unless explicitly granted with
`--allow-tool restore_file`. It restores the last meaningful recorded CLI
overwrite from the same workspace's saved session backup, including protected
paths. It accepts only a relative path, never replacement content or a backup
location. No-op writes are skipped. Newer differing content is refused; both
versions are retained and restored bytes verified. This recovers a preimage,
not proof that the preimage is the canonical upstream version. Journals remain
private; recovery does not expose arbitrary session files to the model.

Python writes are parsed before modifying the destination. Syntax errors return
line/column feedback and preserve the previous file. Parsing does not execute
model code and is not a substitute for isolated tests. The host Python grammar
is used, so compatibility with the sandbox version still requires testing.

Each model request advertises only currently callable tools. Denied tools and
noninteractive ask-only tools are omitted; interactive ask tools remain visible.
Permission changes refresh the next request. Controller checks still reject any
unavailable tool even if the model invents its name or recalls it from history.

Repeat `--test-python-path candidate` to supply default relative import roots
for run_tests when the model omits python_path. Roots must exist within the
workspace and obey the same snapshot limits and path checks. An explicitly
provided python_path overrides defaults, including an empty list. No host
interpreter path or additional filesystem access is granted.


## Bounded foreground local cycles

`--prompt "objective" --cycles 3` runs up to 3 local Agent turns in the current
foreground process. Range 1..10, default 1 preserves the single-turn behavior.
This is not a scheduler or background watcher; it never calls a cloud model.
Permissions remain unchanged; denied actions stop immediately. Three consecutive
cycles without controller-observed improvement stop with `no_progress`.
Each continuation retains the original objective and at most 3500 characters of
recent tool diagnostics, not accumulated model claims or file contents.

Progress is deliberately conservative: first test success is a baseline; a
previously failing test selection first passing, or a higher passing test count
for the same selection, must also have a previously unseen passing snapshot hash.
Markdown edits and identical test reruns do not count. Failure/pass oscillation
does not count again. This is a test-evidence heuristic, not semantic completeness:
weak tests can mislead and legitimate fixes with unchanged passing counts may
stop conservatively. State is scoped to this invocation, not persisted across
separate invocations. No automatic relaunch is provided.
`CLI_CYCLES_RESULT` reports `cycle_limit`, `no_progress`, or `denied`; all exit 2,
since none establishes completion of the user's whole project. Tool exceptions
exit 1. Existing single-cycle completion semantics are unchanged.

Recovery context: every model request pins the current turn objective within the
18000-character conversation budget. Cycle handoff prioritizes the latest cycle
and includes successful tool paths without file contents. This prevents old
diagnostics from crowding out the most recent evidence; it does not guarantee
that the local model follows the task or fixes the reported defect.

Within a turn, an identical failed tool call is suppressed until a successful
authorized write or restore changes the workspace. The model receives the
original failure and diagnostic guidance instead of repeating the execution.
Suppressed failures cannot count as success, and unresolved repeated tools
prevent a completion claim. The cache resets for the next turn.

For recovery with small local models, separate inspection, one concrete repair,
and verification into narrow objectives when a combined instruction fails.
Record this as teacher assistance, not autonomous success or weight training.
