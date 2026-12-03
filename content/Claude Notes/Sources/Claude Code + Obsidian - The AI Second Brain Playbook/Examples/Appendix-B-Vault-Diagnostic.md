# Appendix B — The 20-Minute Vault Diagnostic (Working Checklist)

This is the real, usable copy-paste checklist from Appendix B of *Claude Code + Obsidian: The AI Second Brain Playbook*. Work through it top to bottom. It should take about 20 minutes once `scripts/link-check.sh` exists.

Relationship to Chapter 11: Chapter 11's "BUILD STEP" (see [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]] and `Examples/Ch11-Troubleshooting-Checklist.md`) introduces the same five-question diagnostic in narrative form, as the reader's first encounter with it. This file is the fuller, canonical, copy-paste version Appendix B promises: it adds the exact threshold table, the folder-mapping worksheet (B2), the full `link-check.sh` script (B3), and the quick-reference card (B4) that Chapter 11 does not include.

Full narrative walkthrough and source quotes: [[Appendix B - The 20-Minute Vault Diagnostic]].

---

## B1. The Five-Question Diagnostic

Run this monthly. Print as a single page. Each question has a numeric threshold. Crossing the threshold means "fix this now"; staying under means "monitor and address at next weekly review."

- [ ] **Q1 — Dead wikilinks.** Run `bash scripts/link-check.sh` (or your link-checker script). How many dead `[[wikilinks]]` are there?
  - Threshold: more than 5
  - [ ] If crossed: Run cross-linker subagent (or your link-checker script) with reverse mode; apply suggested fixes
- [ ] **Q2 — Inbox staleness.** List `_inbox/`. How many items were created more than 7 days ago?
  - Threshold: more than 3
  - [ ] If crossed: Process inbox now; route to real folders or `_archive/`
- [ ] **Q3 — Stale projects.** List `projects/` subfolders. How many haven't been touched in 30 days?
  - Threshold: more than 2
  - [ ] If crossed: Move stale projects to `_archive/projects/<name>/`
- [ ] **Q4 — Cross-link gaps.** Run cross-linker subagent. How many missing-link suggestions does it produce?
  - Threshold: more than 10
  - [ ] If crossed: Spend an hour reviewing and applying high-confidence ones
- [ ] **Q5 — CLAUDE.md freshness.** Check the modification date of `CLAUDE.md`. When was it last touched?
  - Threshold: more than 90 days
  - [ ] If crossed: Update Active Projects, audit schema, refresh

- [ ] Write the output of the diagnostic as a one-page fix plan to `_archive/diagnostics/<today>.md` (as a checklist)
- [ ] Act on the items at your next session
- [ ] If all five came in under threshold: note that the vault is in good shape — the diagnostic still has value as a periodic baseline; run it again next month

---

## B2. Folder-Mapping Worksheet

Use this when migrating a pile of existing notes into the five-folder schema (see [[Chapter 2 - Why Your Vault Becomes a Junk Drawer]]). For each note in your sample, decide which single folder it belongs in. If a note seems to fit two folders, pick one — ambiguous notes that have two homes always end up in neither.

| Folder | What goes here | What does NOT go here |
|---|---|---|
| `_inbox/` | Quick captures you haven't classified yet. Anything you'll process within 7 days. | Project notes you've already routed. Reference material. |
| `projects/<name>/` | Active project work. README + decisions.md + notes.md per project. | Dormant projects (move to `_archive/`). One-off captures. |
| `daily/<date>.md` | Standups, meeting notes, scratch thinking, end-of-day brain-dumps. ISO-dated. | Long-form project notes (those go in `projects/`). |
| `people/<name>/` | Profile, meetings folder, open asks for each recurring contact. | One-off contacts you'll never see again. |
| `_archive/` | Dormant projects, processed daily notes from prior periods, anything moved out of active use. | New material (start in `_inbox/`). |

- [ ] For each note in your migration sample, write the title in column A of a worksheet and the destination folder in column B
- [ ] Don't agonize over edge cases — the discipline is to decide

---

## B3. Link-Check Script

- [ ] Save the script below as `scripts/link-check.sh` at the vault root
- [ ] `chmod +x scripts/link-check.sh`
- [ ] Run it as part of the monthly diagnostic (Q1 above)

```bash
#!/usr/bin/env bash
# scripts/link-check.sh - find dead links in the vault
set -euo pipefail
cd "$(dirname "$0")/.."

echo "=== Dead wikilinks ==="
grep -rEoh '\[\[([^]|]+)(\|[^]]+)?\]\]' --include='*.md' . \
  | sed -E 's/\[\[([^]|]+).*\]\]/\1/' \
  | sort -u \
  | while read -r target; do
      found="$(find . -name "${target}.md" -not -path "./.obsidian/*" -not -path "./_archive/*" | head -1)"
      if [[ -z "$found" ]]; then
        echo "  $target"
      fi
    done

echo "=== Dead path links ==="
grep -rEohn '\]\([^)]+\.md\)' --include='*.md' . \
  | sed -E 's/.*\]\(([^)]+\.md)\).*/\1/' \
  | sort -u \
  | while read -r path; do
      if [[ ! -f "$path" ]]; then
        echo "  $path"
      fi
    done
```

Notes on what the script does:

- [ ] First pass walks every `[[wikilink]]` reference and checks whether a matching `.md` file exists outside `_archive/`; anything missing prints under `=== Dead wikilinks ===`
- [ ] Second pass walks every relative markdown link of the form `[text](path/to/file.md)` and checks whether the referenced path exists; missing ones print under `=== Dead path links ===`
- [ ] Remember: wikilinks with display text (`[[Note Name|Display Text]]`) have their target extracted before the `|` — the display text doesn't matter for the check
- [ ] Remember: paths inside `_archive/` are skipped by default (archived notes are allowed to reference each other and the rest of the live vault without bidirectional integrity) — remove the `-not -path "./_archive/*"` exclusion if you want to scan archive too

Cadence and thresholds for this script specifically:

- [ ] Run quarterly
- [ ] If dead-link count is over 20 → schedule a 30-minute cleanup
- [ ] If dead-link count is over 5 but under 20 → fold the fixes into the next weekly review
- [ ] Consider running the cross-linker subagent ([[Chapter 8 - Three Subagents That Pay Rent]]) to propose link replacements for the most common dead-link cases

---

## B4. Quick Reference Card

Print and pin near your terminal. Every file path the book touches, in one card.

- [ ] Confirm vault structure matches:

```
~/vault/
├── CLAUDE.md (Chapter 5)
├── _inbox/ (Chapter 2)
│   └── README.md
├── projects/ (Chapter 2)
│   ├── README.md
│   └── <slug>/
│       └── README.md
├── daily/ (Chapter 2)
│   ├── README.md
│   └── YYYY-MM-DD.md
├── people/ (Chapter 2)
│   ├── README.md
│   └── <name>/
│       ├── profile.md
│       └── meetings/
├── _archive/ (Chapter 2)
│   └── README.md
├── scripts/
│   └── link-check.sh (Appendix B3)
└── .claude/
    ├── settings.json (Chapter 6 / Appendix A2)
    ├── hooks/ (Chapter 6)
    │   ├── session-start.sh
    │   ├── user-prompt-submit.sh
    │   ├── post-tool-use.py
    │   ├── pre-compact.sh
    │   └── stop.sh
    ├── commands/ (Chapters 7 + 9)
    │   ├── capture.md
    │   ├── daily.md
    │   ├── plan.md
    │   ├── process-inbox.md
    │   ├── weekly-review.md
    │   └── weekly-review-<role>.md
    └── agents/ (Chapter 8)
        ├── brag-spotter.md
        ├── slack-archaeologist.md
        └── cross-linker.md
```

Key CLI commands:

- [ ] Setup: `curl -fsSL https://claude.ai/install.sh | bash` (Claude Code, macOS/Linux/WSL)
- [ ] Setup: `ollama pull nomic-embed-text` (embedding model, Chapter 10)
- [ ] Daily use: `cd ~/vault && claude` (start Claude Code in vault)
- [ ] Daily use: `claude agents` (list registered subagents)
- [ ] Daily use: `claude mcp` (manage MCP servers)
- [ ] Diagnostic: `bash scripts/link-check.sh` (monthly dead-link scan)

Key slash commands:

- [ ] `/capture <thought>` — drop into `_inbox/` with timestamp
- [ ] `/daily` — scaffold today's daily note
- [ ] `/plan` — review active projects, propose priorities
- [ ] `/process-inbox` — sort `_inbox/` into target folders
- [ ] `/weekly-review` — generic Friday review
- [ ] `/weekly-review-<role>` — role-specific Friday review (pm | founder | freelancer | kw)
- [ ] `/agents` — open the subagent UI inside Claude Code

Recovery commands when things stall:

- [ ] `chmod +x .claude/hooks/*.sh` — fixes "hooks not firing" failures
- [ ] `which jq || brew install jq` — fixes "SessionStart silent" failures (SessionStart's handler needs `jq`)
- [ ] `echo '{"session_id":"t","cwd":"'"$PWD"'","hook_event_name":"SessionStart","source":"startup"}' | .claude/hooks/session-start.sh` — test SessionStart directly from the terminal
- [ ] `claude agents` — verify subagent registration

Environment variables:

- [ ] `OLLAMA_ORIGINS=app://obsidian.md*` — required for Obsidian to talk to a local Ollama instance (Chapter 10)
- [ ] `CLAUDE_PROJECT_DIR` — set automatically by Claude Code; available inside hooks

> [!quote] Closing line of the appendix (and the book's main body)
> "That is the entire surface area of the system. Two dozen files. A handful of commands. Nothing exotic. The compounding value comes from using it daily, not from configuring it cleverly."

---

Related: [[Appendix B - The 20-Minute Vault Diagnostic]] · [[Appendix A - The Copy-Paste Artifacts Pack]] · [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
