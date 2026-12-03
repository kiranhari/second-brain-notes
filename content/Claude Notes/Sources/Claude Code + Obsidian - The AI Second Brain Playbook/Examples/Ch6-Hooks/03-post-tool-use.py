#!/usr/bin/env python3
# Hook 3 of 5 -- PostToolUse ("the logger")
# Fires on: every successful tool call matching "Edit|Write" (Bash and Read
# are deliberately excluded -- too noisy / would log every file Claude opens).
# Appends a one-line HH:MM TOOL: path entry to today's daily note under a
# "## Vault Activity" heading.
# Source: Chapter 6, "Five Hooks That Make CLAUDE.md Stick"
import json, sys, datetime, pathlib, os
event = json.load(sys.stdin)
tool = event.get("tool_name", "?")
file_path = event.get("tool_input", {}).get("file_path") \
    or event.get("tool_input", {}).get("path", "?")
vault = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd", "."))
day_file = vault / "daily" / f"{datetime.date.today().isoformat()}.md"
day_file.parent.mkdir(exist_ok=True)
if not day_file.exists():
    day_file.write_text(f"# {datetime.date.today().isoformat()}\n\n## Vault Activity\n")
elif "## Vault Activity" not in day_file.read_text():
    with day_file.open("a") as f:
        f.write("\n## Vault Activity\n")
ts = datetime.datetime.now().strftime("%H:%M")
rel = str(file_path).removeprefix(str(vault) + "/")
with day_file.open("a") as f:
    f.write(f"- {ts} {tool}: `{rel}`\n")
