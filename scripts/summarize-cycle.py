"""Render an OpenCode session export as a compact cycle summary."""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def main(export_path, latest_path, history_path=None):
    data = json.loads(Path(export_path).read_text(encoding="utf-8"))
    info = data.get("info", {})
    messages = data.get("messages", [])

    tokens_in = tokens_out = tokens_reasoning = 0
    cost = 0.0
    for message in messages:
        usage = message.get("tokens") or {}
        tokens_in += usage.get("input") or 0
        tokens_out += usage.get("output") or 0
        tokens_reasoning += usage.get("reasoning") or 0
        cost += message.get("cost") or 0

    final = None
    for message in messages:
        if message.get("type") != "assistant":
            continue
        for part in message.get("content", []):
            text = part.get("text")
            if part.get("type") == "text" and isinstance(text, str) and text.strip():
                final = text.strip()

    created = info.get("time", {}).get("created")
    started = (datetime.fromtimestamp(created / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
               if created else "unknown")

    title = info.get("title", "?")
    session = info.get("id", "?")
    body = final or "(no final text captured)"
    lines = [
        "# Qwen cycle summary",
        "",
        f"- Title: {title}",
        f"- Session: {session}",
        f"- Started: {started}",
        f"- Coordinator tokens: input {tokens_in}, output {tokens_out}, reasoning {tokens_reasoning}",
        f"- Cost: ${cost:.6f}",
        "",
        "## Final report",
        "",
        body,
        "",
    ]
    Path(latest_path).write_text("\n".join(lines), encoding="utf-8", newline="\n")

    if history_path:
        first = next((line for line in body.splitlines() if line.strip()), "")
        entry = (f"- {started} | {title} | in {tokens_in} / out {tokens_out} | ${cost:.6f} | {first[:160]}\n")
        path = Path(history_path)
        with path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(entry)
    print(f"summary written: {latest_path}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit("usage: summarize-cycle.py <export.json> <latest.md> [history.md]")
    main(*sys.argv[1:4])
