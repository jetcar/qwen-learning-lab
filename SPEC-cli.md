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
