#!/usr/bin/env bash
# Hook 1 of 5 — SessionStart ("the loader")
# Fires on: session startup or resume (matcher "startup|resume")
# Reads CLAUDE.md and emits additionalContext so Claude has the vault
# schema loaded before the first prompt of the session.
# Source: Chapter 6, "Five Hooks That Make CLAUDE.md Stick"
set -euo pipefail
VAULT="${CLAUDE_PROJECT_DIR:-.}"
CLAUDE_MD=$(cat "$VAULT/CLAUDE.md" 2>/dev/null || echo "")
CONTEXT=$(printf "Vault context loaded.\n\n=== CLAUDE.md ===\n%s" "$CLAUDE_MD")
jq -n --arg ctx "$CONTEXT" \
  '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $ctx}}'
