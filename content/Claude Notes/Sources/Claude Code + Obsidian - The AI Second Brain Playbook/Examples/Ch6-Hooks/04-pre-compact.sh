#!/usr/bin/env bash
# Hook 4 of 5 — PreCompact ("the snapshotter")
# Fires on: just before context compaction, manual (/compact) or auto
# (matcher "manual|auto" covers both sources).
# Does NOT write the daily note itself — it injects a directive asking
# Claude to extract decisions from the about-to-be-condensed conversation
# before the detail is lost to summarization.
# Source: Chapter 6, "Five Hooks That Make CLAUDE.md Stick"
set -euo pipefail
TODAY=$(date +%Y-%m-%d)
DIRECTIVE="Before compacting, scan this session for decisions made (per the
Decision Log Pointer rule in CLAUDE.md). For each decision, append a bullet
to daily/${TODAY}.md under a ## Decisions heading. Format:
'- HH:MM Decision: <one-line summary>. Reasoning: <one sentence>.'
If no decisions were made in this session, do nothing. Do not ask
permission; just write the file."
jq -n --arg ctx "$DIRECTIVE" \
  '{hookSpecificOutput: {hookEventName: "PreCompact", additionalContext: $ctx}}'
