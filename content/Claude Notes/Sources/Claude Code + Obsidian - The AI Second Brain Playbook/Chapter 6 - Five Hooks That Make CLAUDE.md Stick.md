---
title: "Chapter 6 — Five Hooks That Make CLAUDE.md Stick"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 6
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 6 — Five Hooks That Make CLAUDE.md Stick

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 6: "Five Hooks That Make CLAUDE.md Stick." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> CLAUDE.md is policy a model can ignore mid-session; five lifecycle hooks (SessionStart, UserPromptSubmit, PostToolUse, PreCompact, Stop) are automatic event triggers configured in `.claude/settings.json` that force the vault to load itself, validate itself, log itself, snapshot itself, and archive itself, whether or not Claude feels like reading the briefing.

## Why this matters
Chapter 5 built a CLAUDE.md short enough to survive long sessions. But a markdown file is still just text sitting in context — "policy is a soft suggestion." Nothing forces Claude to re-read it fifty turns into a session, and nothing forces Claude to write anything back to disk unless explicitly asked. Hooks close that gap. They are lifecycle event handlers the Claude Code runtime fires automatically — on session start, on every prompt, after every tool call, before compaction, and when a turn ends — regardless of what Claude is "paying attention" to. This chapter is what turns the vault from a folder Claude reads when reminded into a system that loads itself, validates itself, logs itself, and archives itself without the user typing a thing. It directly closes the "goldfish" problem named in Chapter 1.

## Direct quotes from the source

> [!quote] On what a hook actually is
> "A hook in Claude Code is not a script that lives in some specific folder. A hook is an event trigger configured in .claude/settings.json."

> [!quote] On the convention vs. the requirement
> "The directory .claude/hooks/ is convention. It's a clean place to keep handler scripts so they're co-located with the settings file that references them. But the script could live anywhere your settings file points it at. The Anthropic docs are explicit: hooks live in settings, not in a folder."

> [!quote] On why PreCompact can't be a plain script
> "Compaction is destructive. Claude Code compresses the conversation history to free tokens, and the compressed version often loses fine-grained reasoning chains. PreCompact does not write the daily note itself; it injects a directive that asks Claude to do the extraction before the destruction. Only Claude knows what counted as a decision in the current session's context. A pure shell script could not."

> [!quote] On progressive disclosure
> "The five hooks are exactly the progressive-disclosure mechanism the question asks for. SessionStart loads the active project file, not the whole vault. UserPromptSubmit looks up the slice relevant to the current prompt and injects only that. PostToolUse writes only the action that just happened. The loop is read-the-slice, write-the-slice, read-the-slice. At no point does Claude hold the whole vault in context."

> [!quote] On manual vs. automated
> "There is no 'manual hook' category in Claude Code. Hooks are lifecycle event handlers. They fire automatically when the runtime detects the event. You don't trigger a hook by typing a slash command; the slash command IS a different mechanism."

## The chapter in full (so you never need to go back to the source)

### What a hook actually is
A hook is a lifecycle event trigger configured in `.claude/settings.json` — not a special folder the runtime scans. The config has three parts: a lifecycle event name (`SessionStart`, `PostToolUse`, etc.), an optional matcher (a regex deciding which tool calls or subevents it fires on), and a handler. The handler is typically `type: command` (a shell command), but `mcp_tool` (call an MCP tool), `prompt` (inject a literal prompt), and `agent` (invoke a subagent) also exist, plus HTTP endpoints. The handler script receives a JSON payload on stdin describing the event, and for hook types that support it, whatever the script writes to stdout gets fed back into Claude's context. The minimal example given in the text:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          { "type": "command", "command": ".claude/hooks/lint-check.sh" }
        ]
      }
    ]
  }
}
```

`.claude/hooks/` is pure convention for co-locating handler scripts next to the settings file that references them — the runtime doesn't scan that directory; it only follows whatever path the settings file points at.

Every hook handler gets `CLAUDE_PROJECT_DIR` exported into its environment, pointing at the directory you launched `claude` from. All the scripts in this chapter default to `.` if that variable is unset, which keeps them runnable from a plain terminal for testing. None of the five handlers depend on anything beyond bash, `jq`, and the Python standard library.

### The five hooks, at a glance
| Hook | When it fires | Matchers | Cadence |
|---|---|---|---|
| SessionStart | Session begins or resumes | `startup`, `resume`, `clear`, `compact` | Once per session |
| UserPromptSubmit | User submits a prompt, before processing | None (always) | Once per turn |
| PostToolUse | After a tool call succeeds | Tool name regex (e.g. `Edit\|Write`) | Every tool call |
| PreCompact | Before context compaction | `manual`, `auto` | When compaction triggers |
| Stop | Claude finishes responding | None (always) | Once per turn |

SessionStart is the **loader**: reads CLAUDE.md and the active-project file and injects both before the first prompt. UserPromptSubmit is the **validator**: re-injects the folder schema and active project on every single prompt so nothing drifts. PostToolUse is the **logger**: appends a line to today's daily file after every Edit/Write. PreCompact is the **snapshotter**: catches decisions before they get compressed into a lossy summary. Stop is the **archiver**: files open questions and session-closing updates when a turn ends. Together: load on start, validate on submit, log on tool use, snapshot before compaction, archive on stop.

### Hook 1 — SessionStart, the loader
Configuration:
```json
"SessionStart": [
  {
    "matcher": "startup|resume",
    "hooks": [
      { "type": "command", "command": ".claude/hooks/session-start.sh" }
    ]
  }
]
```
The matcher `startup|resume` deliberately skips `clear` (a clean slate was just requested) and `compact` (PreCompact already owns that moment).

Handler (`.claude/hooks/session-start.sh`):
```bash
#!/usr/bin/env bash
set -euo pipefail
VAULT="${CLAUDE_PROJECT_DIR:-.}"
CLAUDE_MD=$(cat "$VAULT/CLAUDE.md" 2>/dev/null || echo "")
CONTEXT=$(printf "Vault context loaded.\n\n=== CLAUDE.md ===\n%s" "$CLAUDE_MD")
jq -n --arg ctx "$CONTEXT" \
  '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $ctx}}'
```
The exact verified payload the runtime sends to the script's stdin:
```json
{
  "session_id": "abc123",
  "transcript_path": "/Users/you/.claude/projects/.../<id>.jsonl",
  "cwd": "/Users/you/vault",
  "hook_event_name": "SessionStart",
  "source": "startup",
  "model": "claude-sonnet-4-6"
}
```
And the shape it must emit back on stdout:
```json
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "Active project: exports-api-bug. Last decision: fix in join layer. Open: 3 of 7 tasks."
  }
}
```
That `additionalContext` string lands in Claude's context window before the first user prompt — so Claude already knows the active project, the last decision, and the open-task count before the user types anything.

Gotchas: `jq` must be installed (`brew install jq` / `apt install jq` / `winget install jqlang.jq`); hand-emitting JSON without it is fragile. The script must be executable (`chmod +x`) — forgetting this is called out as "the first failure mode for almost every reader." SessionStart only supports `command` and `mcp_tool` handler types — don't try a `prompt` handler here. If CLAUDE.md doesn't exist yet, the script falls through silently and emits an empty context block; the session still loads, just without schema preloaded.

### Hook 2 — UserPromptSubmit, the validator
Configuration (note: **no matcher** — the docs explicitly say matchers aren't supported on this event, and it always fires):
```json
"UserPromptSubmit": [
  {
    "hooks": [
      { "type": "command", "command": ".claude/hooks/user-prompt-submit.sh" }
    ]
  }
]
```
Handler (`.claude/hooks/user-prompt-submit.sh`) uses an `awk` pipeline to pull the first project slug listed under `## Active Projects` in CLAUDE.md, then emits a 5-line reminder: the 5 allowed folder names, the active project, the default destination (`_inbox/` if uncertain), a rule to read the active project README first, and a rule against inventing new top-level folders. This reminder fires before every prompt, so Claude does not drift even fifty turns into a session.

Gotchas: keep the reminder short — 5 lines is the sweet spot; 20 lines recreates the CLAUDE.md-ceiling problem at smaller scale. The script re-reads CLAUDE.md on every single prompt, which costs sub-millisecond time on a sub-200-line file (if yours is bigger, fix CLAUDE.md, not the hook). The matcher field is omitted on purpose per the docs. To also validate prompt content itself (e.g. flag a prompt referencing a project not under `projects/`), add `PROMPT=$(jq -r '.prompt')` plus grep checks before the JSON output.

### Hook 3 — PostToolUse, the logger
Configuration:
```json
"PostToolUse": [
  {
    "matcher": "Edit|Write",
    "hooks": [
      { "type": "command", "command": ".claude/hooks/post-tool-use.py" }
    ]
  }
]
```
`Bash` is skipped (too noisy — many bash commands are read-only) and `Read` is skipped (would log every file Claude opens). Handler (`.claude/hooks/post-tool-use.py`, Python) reads the JSON event from stdin, pulls `tool_name` and the edited file path (checking both `tool_input.file_path` and `tool_input.path` as a fallback), and appends a `- HH:MM TOOL: \`relative/path\`` line under a `## Vault Activity` heading in today's `daily/<date>.md` file, creating the file and heading if needed.

Gotchas: the `file_path`/`path` fallback handles field-name differences across tools — add `MultiEdit`'s shape to the chain if you start using it. PostToolUse handlers slower than ~1 second noticeably slow the session down; this one just writes a line and exits. The script intentionally returns nothing on stdout — PostToolUse *can* return JSON to steer Claude's next action, but a passive logger doesn't need that. A noisy activity log from many edits in a short window is described as "the point" — the audit value is in the volume.

### Hook 4 — PreCompact, the snapshotter
Configuration:
```json
"PreCompact": [
  {
    "matcher": "manual|auto",
    "hooks": [
      { "type": "command", "command": ".claude/hooks/pre-compact.sh" }
    ]
  }
]
```
`manual|auto` covers both a user-triggered `/compact` and the runtime's own auto-compaction. Handler (`.claude/hooks/pre-compact.sh`) does **not** write the daily note itself. It injects a directive telling Claude to scan the session for decisions made (per the "Decision Log Pointer" rule in CLAUDE.md) and append each one, as a one-line bullet with a reasoning sentence, to `daily/<today>.md` under a `## Decisions` heading — without asking permission, and doing nothing if no decisions were made. The reasoning: only Claude has visibility into what counted as a "decision" in the current session's live context; a plain shell script has no such visibility, so the extraction has to be delegated to the model itself, right before the history that holds the answer gets compressed away.

Gotchas: the directive executes inside the compaction flow itself. Resist widening the ask to open questions, action items, or every TODO — the wider the net, the more the daily note fills with low-value entries; decisions are the only thing worth preserving here. Many sessions never trigger compaction at all, so don't be alarmed if the daily file doesn't change after a short session — PreCompact only fires when compaction actually runs. Optionally, the same handler can also copy CLAUDE.md to `_archive/snapshots/claude-md-<timestamp>.md` before compaction, keeping both behaviors in one script.

### Hook 5 — Stop, the closer
Configuration (no matcher, always fires):
```json
"Stop": [
  {
    "hooks": [
      { "type": "command", "command": ".claude/hooks/stop.sh" }
    ]
  }
]
```
Handler (`.claude/hooks/stop.sh`) checks today's `daily/<date>.md` for any lines logged under `## Vault Activity` (the heading written by Hook 3). If there's no daily file, or the activity count is zero, it exits silently (code 0, no output). Only if at least one activity line exists does it inject a directive: apply the "Session Closing" rules from CLAUDE.md — append decisions under `## Decisions`, update active-project READMEs if next actions changed, update `people/` logs if anyone was discussed, and note any `_inbox/` items that got processed — all without asking, and exit silently if nothing of substance happened.

Gotchas: the directive names the "Session Closing rules" section of CLAUDE.md explicitly (Chapter 5, Section 6) — if that section doesn't exist in your CLAUDE.md, the directive becomes a confused instruction pointing at nothing, so author that section first. The activity count depends entirely on Hook 3 having run first — if PostToolUse isn't wired up, Stop will always see zero activity and silently do nothing; "the hooks are ordered for a reason." The chapter also flags that newer Claude Code versions ship a dedicated `SessionEnd` hook that fires only at true session end (not after every turn) — for a stricter closer, switch to that, but Stop-with-an-activity-check is described as sufficient and works on every released version at time of writing.

### u/gawein's 285-line operating manual
The chapter cites a real example: u/gawein on r/ClaudeAI shared a 285-line operating-manual approach in a post that reportedly pulled 112 upvotes and 24 comments. The supporting vault repo is named as `github.com/breferrari/obsidian-mind`, MIT-licensed, cited in the book at "around 2,000 stars." (My own verification during this build confirmed the repo is real and public, but found its star count is now considerably higher than the book's figure — see the community-perspective section below for the discrepancy and what I could not independently confirm.) The chapter notes u/gawein (Reddit handle) and breferrari / Brenno Ferrari (GitHub owner) appear to be the same person, since the Reddit post links the repo — but recommends citing each by the correct handle for its platform. The repo demonstrates the same three patterns used in this chapter (SessionStart injecting project state, PostToolUse logging into a daily log, Stop filing open questions into `_inbox/`); its exact scripts aren't required, just the patterns. The book argues for a tighter CLAUDE.md (80-150 lines, per Chapter 5) plus separate concise hook scripts, versus the 285-line combined manual — both are presented as workable, left to the reader to test over a couple of weeks.

### Manual vs. automated hooks: the misconception
A direct Reddit question ("manual triggers or automated?") gets corrected: there is no "manual hook" category. Hooks are always-on, automatically-fired lifecycle handlers — you cannot trigger one by typing a slash command; a slash command is a categorically different mechanism (covered in Chapter 7). What some people call a "manual hook" is actually a skill or slash command doing similar work on demand — e.g. a `/load-context` skill that dumps CLAUDE.md and the active project into chat when invoked, versus a SessionStart hook doing the same thing automatically every time. The book uses both in their proper layer: hooks for lifecycle automation, skills for intentional, re-triggerable workflows.

### Progressive disclosure (the Q&A answer)
A reader objection (paraphrased as "doc-based context solutions all suffer from getting too big to consume at once and need progressive disclosure") is affirmed as correct. The five hooks are presented as exactly that mechanism: SessionStart loads only the active project file, not the whole vault; UserPromptSubmit injects only the slice relevant to the current prompt; PostToolUse writes only the action that just happened. The resulting loop — read-the-slice, write-the-slice, read-the-slice — means Claude never holds the entire vault in context, only the relevant slice for the current operation. A related, more skeptical question asks whether hooks solve the context-window-blowout problem or whether the Obsidian structure still degrades over a long session. The honest answer given: hooks handle the start and end of a session; structured prompts and slice-based reads handle the middle; a three-hour session that piles up new context will still degrade, because that is "how attention budgets work in long-context models." Hooks help; they don't make the problem disappear — full mitigation at vault scale (2,000+ notes) is deferred to Chapter 10.

### When hooks earn their keep
A concrete anecdote: the PostToolUse logger ran quietly for a week, appending a line per Edit to the daily file. On a Friday, while writing a planning doc, the author asked Claude to find recent edits touching the billing module; Claude grepped the daily files and surfaced two forgotten edits (one from Tuesday, one from Wednesday morning), both in projects already moved on from — and the Tuesday edit contained a subtle, previously unnoticed bug. Without the hook, that edit history would have lived only in shell history and editor swap files until they rotated out. With the hook, it was plain markdown Claude could grep across days.

### Build step (reader instructions from the chapter)
1. Install `jq` if missing (`brew install jq` macOS / `apt install jq` Debian-Ubuntu / `winget install jqlang.jq` Windows).
2. Create `mkdir -p .claude/hooks` inside the vault root.
3. Save the five handler bodies as `session-start.sh`, `user-prompt-submit.sh`, `post-tool-use.py`, `pre-compact.sh`, `stop.sh`.
4. `chmod +x` all five.
5. Create or merge `.claude/settings.json` with all five hook blocks (full assembled file is in the book's Appendix A).
6. Quit and restart Claude Code (`cd ~/vault && claude`) so it picks up the new settings.
7. Without preamble, ask "What's the next action on my active project?" — Claude should name the active project from CLAUDE.md's `## Active Projects` section before being told.
8. Ask Claude to create `_inbox/hook-test.md` with content "testing hooks," then open `daily/<today>.md` in Obsidian and confirm a `## Vault Activity` line was appended.

**Checkpoint**: a fresh session identifies the active project unprompted, and edits appear in the daily note automatically.

**Debugging SessionStart** if it doesn't fire: run the handler manually —
```bash
echo '{"session_id":"test","cwd":"'"$PWD"'","hook_event_name":"SessionStart","source":"startup"}' \
  | .claude/hooks/session-start.sh
```
If you get populated JSON but Claude still doesn't reference the active project, the `.claude/settings.json` registration is likely wrong. If you get an error, the script is broken. If you get nothing, `jq` probably isn't installed.

**Deliverable**: five working hook scripts in `.claude/hooks/`, wired up in `.claude/settings.json`, firing automatically, with a daily note populating in real time.

## Core concepts (quick-scan version)
| Hook name | Trigger event | What it does | Why it helps |
|---|---|---|---|
| SessionStart | Session startup or resume (`startup\|resume` matcher; skips `clear`/`compact`) | Reads CLAUDE.md, emits `additionalContext` injected before the first prompt | Claude opens every session already knowing the active project and schema — no goldfish restart |
| UserPromptSubmit | Every submitted prompt, before processing (no matcher supported) | Re-injects a 5-line folder/active-project reminder on every turn | Prevents schema drift across long sessions without bloating CLAUDE.md itself |
| PostToolUse | After every successful tool call matching `Edit\|Write` | Appends a timestamped log line to today's `daily/` file under `## Vault Activity` | Builds a plain-markdown, greppable audit trail of every edit, catching forgotten/buggy changes later |
| PreCompact | Before compaction (`manual\|auto`) | Injects a directive asking Claude to extract decisions into `## Decisions` before history is compressed | Saves fine-grained reasoning that would otherwise be lost to lossy summarization |
| Stop | Every time Claude finishes responding (no matcher) | Checks for logged activity; if any exists, injects the Session Closing directive (decisions, README updates, people logs, inbox processing) | Turns session end into an automatic archive step instead of relying on the user to remember to ask for it |

Other named items to retain: `.claude/settings.json` is where hooks live (not a special folder); `CLAUDE_PROJECT_DIR` env var exported into every handler; handler types `command`, `mcp_tool`, `prompt`, `agent`, plus HTTP endpoints; matcher = regex on tool name or subevent; u/gawein's 285-line manual (112 upvotes, 24 comments) and `github.com/breferrari/obsidian-mind` (MIT, book cites ~2,000 stars); the book's own target of 80-150 lines for CLAUDE.md (from Chapter 5); `SessionEnd` as a newer, stricter alternative to Stop; the "progressive disclosure" framing (read-the-slice, write-the-slice, read-the-slice).

## Explain it simply (the Feynman test)
Imagine you hired a brilliant assistant with a problem: every morning they wake up having forgotten everything, and partway through a long meeting their attention starts to wander even when they haven't "forgotten" anything. You could hand them a notebook of instructions (that's CLAUDE.md) and hope they reread it — but hoping isn't a system.

So instead you set up five tripwires around their day. One rings the moment they walk in the door and hands them a one-page briefing before they say hello (SessionStart). One rings every single time you ask them a question, quietly whispering "remember, don't put files in the wrong drawer" in their ear before they answer (UserPromptSubmit). One rings every time they file a piece of paper, logging exactly what they filed and when in a logbook (PostToolUse). One rings right before their memory gets compressed into a summary at the end of a long meeting, telling them to jot down the important decisions first, because summaries lose detail (PreCompact). And one rings when they're about to leave for the day, but only if the logbook shows they actually did something — reminding them to update the project files and tell you what happened before they go (Stop).

None of these tripwires require the assistant to remember to set them off. They're wired into the building, not into the assistant's willpower. That's the entire difference between a hook and a sentence in CLAUDE.md: a sentence can be skimmed or forgotten mid-task; a tripwire fires whether or not anyone's thinking about it.

## First-principles breakdown
The chapter's central claim: a static instruction file degrades in effectiveness over a long session because attention to any one part of a large context window is finite and recency-biased, while an event-triggered hook does not degrade, because it re-fires at a fixed point in the lifecycle regardless of how much context has accumulated. Decomposed into ground truths: (1) Reinforcement beats one-time instruction — behavior that's cued repeatedly at the moment it's needed (UserPromptSubmit on every prompt) resists drift better than behavior cued once at the start. (2) Some information only exists in the model's live reasoning, not on disk — the PreCompact rationale that "only Claude knows what counted as a decision" is a structural argument, not an anecdote: a shell script has no access to the model's internal sense of what mattered, so extraction must be delegated to the model itself, at the one moment before that context is destroyed. (3) The runtime's hook system is a strict event-interception layer — it does not "ask" Claude to run scripts; it mechanically fires them at defined lifecycle boundaries (session start, pre-tool/post-tool, pre-compaction, end-of-turn) and optionally splices the script's output into context, which is why hooks work "whether Claude is paying attention or not."

What's empirically grounded vs. anecdotal: the mechanics (event names, payload shapes, config format) are verifiable against Anthropic's own documentation (confirmed in this build — see Community Perspective below). The "it works" anecdote (the Friday billing-module bug catch) is a single first-person story, not a study — useful as an illustration of what plain-markdown audit logs make possible, but not evidence of typical outcomes. The claim that "hooks handle the start and end, not the middle" of long-session degradation is presented candidly as an admission the authors did not oversell, and matches the general, well-documented behavior of long-context attention budgets — though no citation or benchmark is given for that specific framing, so treat it as reasoned inference rather than a measured result.

Boundary conditions: hooks can't fix a CLAUDE.md that's already too long (fix the file, not the hook, as the chapter says about UserPromptSubmit's own read cost); PreCompact only fires when compaction actually happens, so short sessions never exercise it; Stop's activity-aware behavior is entirely dependent on PostToolUse already being wired up — remove one hook and a second, seemingly independent hook silently stops working, which is a hidden coupling worth remembering before you disable any single hook in isolation.

## Visual representation
No genuine embedded figure was found for this chapter. I checked the chapter's extracted text for figure references and found none (the chapter's only visual elements are code blocks and the hook summary table, both reproduced as text above); no PDF file was available in this build environment to re-check pages 64-83 directly for embedded images, so I could not run a pypdf/pdfplumber image extraction pass. Treat "no figure" as the best available answer, not a confirmed absence.

```mermaid
sequenceDiagram
    participant U as User
    participant CC as Claude Code Runtime
    participant V as Vault (.claude/hooks/, daily/, CLAUDE.md)

    Note over U,CC: Session begins
    CC->>V: SessionStart hook fires (startup|resume)
    V-->>CC: additionalContext (CLAUDE.md + active project)
    U->>CC: Types a prompt
    CC->>V: UserPromptSubmit hook fires (always)
    V-->>CC: additionalContext (5-line folder/active-project reminder)
    CC->>CC: Claude processes prompt, calls a tool (e.g. Edit)
    CC->>V: PostToolUse hook fires (matcher: Edit|Write)
    V-->>V: Appends line to daily/<date>.md ## Vault Activity
    opt Compaction triggers (manual or auto)
        CC->>V: PreCompact hook fires (manual|auto)
        V-->>CC: Directive: extract decisions before compaction
        CC->>V: Writes ## Decisions to daily note
    end
    CC->>CC: Claude finishes responding
    CC->>V: Stop hook fires (always)
    alt Vault Activity has entries
        V-->>CC: Directive: apply Session Closing rules
        CC->>V: Updates READMEs, people/ logs, _inbox/
    else No activity logged
        V-->>CC: (exits silently)
    end
```

## Worked example — built directly in your vault
Five real, runnable hook handler files plus an assembled settings file were built under `../Examples/Ch6-Hooks/` in this vault, reproducing the chapter's exact scripts:

- `../Examples/Ch6-Hooks/01-session-start.sh` — SessionStart handler. Reads `$CLAUDE_PROJECT_DIR/CLAUDE.md`, builds a context block, emits the `hookSpecificOutput.additionalContext` JSON shape via `jq`. Tested manually in this build by piping a synthetic SessionStart payload into it — it correctly produced valid JSON output.
- `../Examples/Ch6-Hooks/02-user-prompt-submit.sh` — UserPromptSubmit handler. Uses `awk` to extract the first project slug under `## Active Projects` in CLAUDE.md and emits the 5-line VAULT REMINDER block.
- `../Examples/Ch6-Hooks/03-post-tool-use.py` — PostToolUse handler (Python). Parses the tool-call JSON from stdin, resolves the edited file's path, and appends a timestamped line to today's `daily/<date>.md` under `## Vault Activity`, creating the file/heading if missing.
- `../Examples/Ch6-Hooks/04-pre-compact.sh` — PreCompact handler. Emits a directive (not a direct file write) instructing Claude to extract decisions into `## Decisions` in today's daily note before compaction proceeds.
- `../Examples/Ch6-Hooks/05-stop.sh` — Stop handler. Checks today's daily note for `## Vault Activity` entries; exits silently if none exist, otherwise emits the Session Closing directive.
- `../Examples/Ch6-Hooks/settings.json` — the assembled `hooks` block for `.claude/settings.json`, combining all five event configurations (matchers included) into the single file a reader would merge into their vault's real settings.

All five shell/Python files were made executable (`chmod +x`) as the chapter instructs, since "forgetting this is the first failure mode for almost every reader."

## Real-world implementation guide
1. Confirm `jq` is installed: `jq --version`. If missing, install via `brew install jq` (macOS), `apt install jq` (Debian/Ubuntu), or `winget install jqlang.jq` (Windows).
2. In your vault root, run `mkdir -p .claude/hooks`.
3. Copy the five files from `../Examples/Ch6-Hooks/` (`01-session-start.sh` through `05-stop.sh`) into `.claude/hooks/`, renaming them to drop the numeric prefixes to match the chapter's naming (`session-start.sh`, `user-prompt-submit.sh`, `post-tool-use.py`, `pre-compact.sh`, `stop.sh`).
4. Run `chmod +x .claude/hooks/session-start.sh .claude/hooks/user-prompt-submit.sh .claude/hooks/post-tool-use.py .claude/hooks/pre-compact.sh .claude/hooks/stop.sh`.
5. Merge the `hooks` object from `../Examples/Ch6-Hooks/settings.json` into your vault's `.claude/settings.json` (create the file if it doesn't exist).
6. Make sure your CLAUDE.md actually has a `## Active Projects` section and a "Session Closing" section (Chapter 5's structure) — both hooks reference these by name and will behave oddly if they're missing or renamed.
7. Quit any running Claude Code session, then start fresh: `cd ~/your-vault && claude`.
8. Test SessionStart without typing preamble: ask "What's the next action on my active project?" and confirm Claude names it unprompted.
9. Test PostToolUse: ask Claude to create a test file in `_inbox/`, then check that `daily/<today>.md` gained a `## Vault Activity` line.
10. If something doesn't fire, run the handler manually with a synthetic JSON payload piped via `echo ... | .claude/hooks/<script>` to isolate whether the script or the settings registration is broken.

Checklist:
- [ ] `jq` installed and on PATH
- [ ] All five handler scripts present in `.claude/hooks/` and executable
- [ ] `.claude/settings.json` has all five hook blocks with the correct matchers
- [ ] CLAUDE.md has `## Active Projects` and a Session Closing section the hooks can reference
- [ ] Fresh session correctly names the active project without being told
- [ ] A test Edit/Write produces a `## Vault Activity` line in today's daily note

## What the source doesn't tell you — community perspective (web research, 2026)
I ran real web searches to check the chapter's technical claims against Anthropic's current documentation and the wider community. Anthropic's official hooks documentation lives at **code.claude.com/docs/en/hooks** and confirms hooks are configured via the `hooks` key in `settings.json`, and that all five event names used in this chapter (SessionStart, UserPromptSubmit, PostToolUse, PreCompact, Stop) are real, currently-documented events, with PreCompact's `auto`/`manual` matcher confirmed as described. One thing the book doesn't mention: the current docs list a much larger set of lifecycle events than just these five (including SubagentStart/Stop, PostToolBatch, Setup, and Notification, among others) — the book's five are a deliberately curated subset for this vault pattern, not the full list available to you. I was not able to independently re-verify, from search-engine summaries alone, the specific claim that SessionStart supports only `command` and `mcp_tool` handler types — treat that detail as asserted by the book and plausible, but not independently confirmed in this pass. A useful community resource found during research: [disler/claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery) on GitHub, which documents the hook lifecycle with its own diagrams and worked examples.

On the book's own cited example: `github.com/breferrari/obsidian-mind` is a real, public GitHub repository (MIT-licensed, as the book states), but its star count has grown well past the book's cited "~2,000 stars" figure — a third-party listing found during this research puts it noticeably higher as of mid-2026, which is a reminder that star counts in any book go stale fast. I was not able to find the specific Reddit post by u/gawein ("285-line operating manual," 112 upvotes, 24 comments) through direct searches — I could not confirm that post's existence or its stated engagement numbers, so treat that specific claim as unverified rather than confirmed, even though the linked GitHub repo itself is real.

Two real videos turned up in search and appear genuinely on-topic, though I only verified them by title/description rather than watching in full: "Claude Code Hooks explained in 5 minutes" and a longer "Hooks in Claude Code — Full Theory + Practical Use" video from CampusX (see Video section below for the one I'm citing with highest confidence).

## Deeper commentary — how this applies to your setup specifically
No specific project or role was given for this build, so this stays general: for a knowledge worker or independent builder using Claude Code day to day across multiple projects, the highest-leverage hook here is almost certainly PostToolUse (Hook 3) — it is the one with a concrete, already-told payoff story in the chapter (catching a forgotten buggy edit days later), and it's also the dependency every other "closing" behavior (Stop) silently relies on. If you only wire up one hook before a long session, prioritize that one, then SessionStart. UserPromptSubmit is cheap insurance against drift but only pays off in sessions that run long enough to need the reminder more than once — if your sessions are typically short, you may not notice much difference with or without it. PreCompact is the one hook whose value is invisible until the first time compaction actually triggers mid-session and you're glad a decision got written down instead of summarized away; don't be surprised if weeks go by before it does anything visible. Across all five, the practical risk worth flagging for any builder adopting this pattern is the hidden coupling the chapter itself names: disabling or breaking PostToolUse silently breaks Stop's activity check too, so if you ever "simplify" by removing one hook, check what downstream hook was reading its output first.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Set up `.claude/hooks/` with the five handler scripts and wire them into `.claude/settings.json`
- [ ] Make sure every handler script is executable (`chmod +x`) — this is the most common first failure
- [ ] Keep UserPromptSubmit's reminder to ~5 lines; don't let it balloon back into a second CLAUDE.md
- [ ] Add a "Session Closing" section to CLAUDE.md before relying on the Stop hook's directive
- [ ] Treat PostToolUse's daily activity log as a greppable audit trail, not just a log — search it when debugging "what changed and when"
- [ ] Remember PreCompact only fires when compaction actually happens — don't expect it to act on every session
- [ ] If you disable or edit PostToolUse, re-check whether Stop's activity-check logic still has anything to read

## Questions / things to decide for your own vault
- Do you want a stricter `SessionEnd` hook in addition to, or instead of, Stop, now that Claude Code supports it?
- Should your UserPromptSubmit reminder also validate prompt content (e.g., grep for a project name not under `projects/`), or stay purely informational?
- Is a per-edit activity log too noisy for your working style, or is "the point," as the book argues?
- Should PreCompact's directive also snapshot CLAUDE.md itself to `_archive/snapshots/`, given that's offered as an optional extension?
- At what vault size (number of daily files) does grepping `daily/` for history start to feel slow, and is that the trigger to revisit Chapter 10's larger-scale mitigations?

## Practice
- Exercises: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 6 - Exercises]] · Answers: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 6 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 6 - Quiz]] · Answers: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 6 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 6 - First-Principles Assignments]] · Answers: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 6 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch6` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
["Claude Code Hooks explained in 5 minutes"](https://www.youtube.com/watch?v=6_y3AtkgjqA) — a short walkthrough of the Claude Code hooks mechanism found via web search; verified by title/description only, not watched in full during this build.

## Sources (external, beyond the original material)
- [Claude Code hooks documentation](https://code.claude.com/docs/en/hooks) — Anthropic's official docs, confirming hook event names and `settings.json` config shape
- [breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind) — the book's cited example repo (MIT-licensed; star count has grown past the book's cited figure)
- [disler/claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery) — community repo documenting the full hook lifecycle with its own diagrams
- ["Claude Code Hooks explained in 5 minutes"](https://www.youtube.com/watch?v=6_y3AtkgjqA) — video overview of hooks

## Footnotes
None — the book itself does not cite external sources with URLs in this chapter; all citations above come from independent web research done for this note, not from the book's own footnotes.

## Claude's pick — what I'd flag as most important
- The core mechanical claim — a hook fires on a lifecycle event whether Claude is paying attention or not, versus a CLAUDE.md instruction that can simply be skimmed past — is the single idea worth remembering even if you forget every script.
- PreCompact's design (inject a directive rather than write the file directly) is the most conceptually interesting hook here: it's a clean example of "give the script to the one party that actually has the information," rather than forcing automation to do something only the model can do.
- The hidden coupling between PostToolUse and Stop is the most practically dangerous detail in the chapter — it's the one thing that will silently break your setup if you touch it without reading the whole chapter first.

## Related
- Previous: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]
- Next: [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
