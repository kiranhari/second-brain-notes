#!/usr/bin/env bash
# Hook 5 of 5 — Stop ("the closer")
# Fires on: every time Claude finishes responding (no matcher — always fires).
# Checks whether today's daily note already has logged "## Vault Activity"
# entries (written by Hook 3, PostToolUse). Only if activity exists does it
# inject the Session Closing directive — so read-only Q&A turns exit silently.
# Source: Chapter 6, "Five Hooks That Make CLAUDE.md Stick"
set -euo pipefail
VAULT="${CLAUDE_PROJECT_DIR:-.}"
TODAY=$(date +%Y-%m-%d)
DAILY="$VAULT/daily/${TODAY}.md"
[[ -f "$DAILY" ]] || exit 0
ACTIVITY=$(awk '/^## Vault Activity/{f=1;next} /^## /{f=0} f' "$DAILY" \
  | grep -c '^- ' || echo 0)
[[ "$ACTIVITY" -eq 0 ]] && exit 0
DIRECTIVE="Session ending. Apply the Session Closing rules from CLAUDE.md:
1. Append any decisions made to daily/${TODAY}.md under ## Decisions
2. Update active project READMEs if next actions changed
3. Update people/ logs if anyone was discussed
4. Note any _inbox/ items that got processed
Do this now without asking. If nothing of substance happened, exit silently."
jq -n --arg ctx "$DIRECTIVE" \
  '{hookSpecificOutput: {hookEventName: "Stop", additionalContext: $ctx}}'
