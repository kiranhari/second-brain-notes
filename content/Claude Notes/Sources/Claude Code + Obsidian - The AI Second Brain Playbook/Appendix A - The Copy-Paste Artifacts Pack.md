---
title: "Appendix A — The Copy-Paste Artifacts Pack"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: "Appendix A"
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Appendix A — The Copy-Paste Artifacts Pack

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Appendix A: "The Copy-Paste Artifacts Pack." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> Every reusable artifact scattered across Chapters 5-9 (the CLAUDE.md template, five hooks, five skills, three subagents, and four role-specific weekly-review variants) is collected here as one complete, literal copy-paste pack, plus a pointer to a companion GitHub repo organized by chapter.

## Why this matters
Across the book, each artifact (the CLAUDE.md file in Chapter 5, the five hooks in Chapter 6, the five skills in Chapter 7, the three subagents in Chapter 8, the four weekly-review variants in Chapter 9) was introduced piece by piece, in the middle of an explanation of why it exists and how it behaves. That is good for learning, but bad for actually building a vault in one sitting: a reader trying to assemble a working `.claude/` folder would otherwise have to flip back through five chapters and reassemble fragments by hand. Appendix A exists to remove that friction. It is the single reference a reader opens when they are ready to stop reading about the system and start running it: every file, in full, with no narrative in between.

## Direct quotes from the source

> [!quote] On the appendix's purpose
> "Every artifact named in the chapters lives here, ready to copy. Replace the placeholder content with your own."

> [!quote] On the CLAUDE.md anti-patterns
> "Do not generate placeholder text in people/<name>/profile.md. If real context is missing, write \"TBD\" rather than inventing."

> [!quote] On the subagents' provenance
> "Adapted from the published obsidian-mind repo at github.com/breferrari/obsidian-mind (MIT-licensed)."

> [!quote] On picking a weekly-review variant
> "Pick one. Author it. Run it on whatever week of daily notes you have. The first run is sparse if you only have a few days of notes; the third week in starts catching real things."

> [!quote] On the companion repository's diagnostic
> "The one command is the diagnostic, and it runs on your vault, not on mine."

## The chapter in full (so you never need to go back to the source)

Appendix A is organized into six labeled sections, A1 through A6. Each is a complete, ready-to-drop-in artifact or set of artifacts.

### A1. CLAUDE.md Template
A single file meant to be saved at the root of the vault as `CLAUDE.md`, 80-150 lines once filled in. It has six H1 sections, each with explicit filled-in-or-not guidance:
- **Identity** — a 2-3 sentence block the reader fills in with their own role, tools, and scope of work. The book gives a worked example sentence about a "freelance backend developer working with three active clients... in Python, TypeScript, and SQL daily" who "bills hourly and tracks time in Toggl."
- **Folder Schema** — restates the fixed five-folder vault layout: `_inbox/` (capture-first, processed weekly), `projects/` (one subfolder per active project, each with README + decisions.md + notes.md), `daily/` (one file per day, ISO format like `2026-04-26.md`), `people/` (one subfolder per recurring contact), `_archive/` (dormant projects and processed daily notes).
- **Active Projects** — a placeholder list in the format `projects/<slug>/ — <one-line goal>`, with three worked examples (an export-endpoint refactor, a quarterly roadmap doc, a blog pipeline).
- **Decision Log Pointer** — tells Claude that every active project has a `decisions.md`, and that "what did I decide about X" should check that file first, falling back to grepping `daily/` by date range.
- **People & Entities** — describes the `people/<name>/` shape (`profile.md`, `meetings/` folder, `open-asks.md`) and instructs Claude to read it before meeting prep.
- **Session-Closer Rules** — the four end-of-session actions: append a summary to today's daily note, write open questions to `_inbox/<today>-questions.md`, update the relevant project's `decisions.md` if a decision was made.
- **Anti-Patterns** — four explicit prohibitions: never create new top-level folders without asking; never write directly into `_archive/`; never generate placeholder text in a person's `profile.md` (write "TBD" instead of inventing); never run `rm` on files inside `_archive/` even if asked to clean up.

### A2. Five Hook Scripts (settings + handlers)
The settings file goes at `.claude/settings.json`; the handler scripts conventionally live at `.claude/hooks/` (the directory name is only a convention — `settings.json` is what actually binds a script to an event). The book gives the complete `settings.json` `"hooks"` block wiring all five events to their handler paths:
- `SessionStart` → matcher `"startup|resume"` → `.claude/hooks/session-start.sh`
- `UserPromptSubmit` (no matcher) → `.claude/hooks/user-prompt-submit.sh`
- `PostToolUse` → matcher `"Edit|Write"` → `.claude/hooks/post-tool-use.py`
- `PreCompact` → matcher `"manual|auto"` → `.claude/hooks/pre-compact.sh`
- `Stop` (no matcher) → `.claude/hooks/stop.sh`

The reader is told to drop all five handler scripts into `.claude/hooks/` and then `chmod +x` every one of them. The five handlers, each reproduced in full in the source:
1. **session-start.sh** — reads `CLAUDE.md` from `${CLAUDE_PROJECT_DIR:-.}`, wraps it in a "Vault context loaded." header, and emits it as `hookSpecificOutput.additionalContext` via `jq`, so the full CLAUDE.md is injected at the start of every session.
2. **user-prompt-submit.sh** — uses `awk` to scrape the first bullet under `## Active Projects` out of CLAUDE.md, then emits a short "VAULT REMINDER" block (the five folders, the active project, the default `_inbox/` destination, "read the README first," "do not invent folders") as `additionalContext` on every single prompt.
3. **post-tool-use.py** — a Python 3 script (matched to `Edit|Write`) that reads the hook event JSON from stdin, extracts the tool name and file path, finds or creates today's `daily/<date>.md`, ensures it has a `## Vault Activity` heading, and appends a timestamped one-line log entry (`- HH:MM ToolName: \`relative/path\``) for every edit or write.
4. **pre-compact.sh** — fires before compaction and emits a directive (not a script action) telling Claude itself to scan the session for decisions and append them to `daily/<today>.md` under a `## Decisions` heading, with a specified bullet format (`- HH:MM Decision: ... Reasoning: ...`), explicitly instructing Claude to just write the file without asking permission, or do nothing if no decisions were made.
5. **stop.sh** — checks whether today's daily file exists and whether its `## Vault Activity` section has any logged entries; if zero activity, it exits silently (`exit 0`). If there was activity, it emits a directive telling Claude to run the four Session-Closer Rules from CLAUDE.md (append decisions, update project READMEs, update people/ logs, note processed inbox items) without asking, or exit silently if nothing of substance happened.

### A3. Five Skill Files
Drop into `.claude/commands/<name>.md`; each file's name becomes a `/<name>` slash command. All five are reproduced in full:
1. **capture.md** — `/capture`, takes `$ARGUMENTS`, generates a 3-5 word kebab-case slug, creates `_inbox/<today>-<slug>.md` with an H1 of the input, a "Captured: <date>" line, and a paragraph repeating the input; replies with one line naming the full path.
2. **daily.md** — `/daily`, computes today's ISO date; if `daily/<today>.md` already exists it replies "Daily note exists" and stops; otherwise it creates the file with an H1 of today's date in long form plus `## Intent` (one bullet), `## Done` (filled through the day), and `## Open` (filled at day's end).
3. **plan.md** — `/plan`, lists every direct subfolder of `projects/`, reads each project's `README.md` and `decisions.md`, and outputs a prioritized markdown list with one-line reasoning per project plus an explicit "what to do first today" recommendation. The instructions explicitly tell Claude to "be opinionated about priority" and "name conflicts directly."
4. **process-inbox.md** — `/process-inbox`, lists and reads every file in `_inbox/`, determines a destination for each (a project, a daily date, a person, or `_archive/`), and outputs a markdown table of current path, recommended destination, and reason. It explicitly does **not** move files automatically — it waits for confirmation, and marks ambiguous cases "needs review."
5. **weekly-review.md** — `/weekly-review`, computes the trailing 7-day date range, reads each day's `daily/<date>.md`, extracts Decisions/Work shipped/Open items (skipping noise), and writes the result to `_archive/weekly-reviews/<this-friday>.md` with three H2 sections, replying with a one-line confirmation and the path.

### A4. Three Subagent Definitions
Drop into `.claude/agents/<name>.md`. The book notes these three are "Adapted from the published obsidian-mind repo at github.com/breferrari/obsidian-mind (MIT-licensed)." Each uses YAML frontmatter (`name`, `description`, `tools`, `model: sonnet`) followed by a system prompt:
1. **brag-spotter.md** — tools `Read, Glob, Grep, Write`. Reads the past 14 days of `daily/` files, identifies genuine wins (shipped deliverables, non-trivial decisions, recognition, skill applied under pressure — explicitly "routine work doesn't count"), and writes `people/me/wins.md` with three H2 sections (Shipped, Decisions, Recognition). If fewer than 3 wins are found it must say so honestly rather than invent wins.
2. **slack-archaeologist.md** — tools `Read, Edit, Write, Glob`. Given a pasted Slack/conversational thread, it computes a slug for each person mentioned, ensures `people/<slug>/profile.md` exists, and appends a dated section covering what they said, role/relationship signal, and open asks. It must only append, never modify existing content, and must ask before guessing an ambiguous name rather than inventing details.
3. **cross-linker.md** — tools `Read, Glob, Grep, Write`. Scans `projects/`, `daily/`, `people/`, `_inbox/` for pairs of notes (A, B) where A mentions a noun matching B's title but lacks a `[[wikilink]]` to B, and proposes additions as a table (source | target | quoted line | suggested replacement) written to `_archive/cross-link-suggestions.md`. It skips ambiguous matches and does not modify source files directly — proposals only.

### A5. Four Role-Specific Weekly-Review Templates
Drop into `.claude/commands/weekly-review-<role>.md`. The reader is told to "pick the one that matches your real work; you only need one" — each is a complete, standalone skill file:
1. **weekly-review-pm.md** (Product Manager) — reads `projects/sprint-*/`, the past 7 days of `daily/`, and `people/<everyone>/meetings/`; extracts sprint deltas (scope changes, blockers, shipped items), 1:1 prep per direct report (their open asks, your open asks of them, recent commitments), and stakeholder updates. Outputs three H2 sections (Sprint, 1:1 Prep, Stakeholders) to `_archive/weekly-reviews/<this-friday>-pm.md`. Explicitly told to run with what's available and say so honestly rather than invent items if the sprint folder or meetings/ subfolders are empty.
2. **weekly-review-founder.md** (Founder) — reads `projects/decisions/`, all project subfolders, and the past 7 days of `daily/`; extracts decisions (summarized as context/decision/expected outcome), shipped work tight enough to "copy-paste into an investor update with light editing," and open questions/risks. Writes three H2 sections (Decisions, Shipped, Open Questions) to `_archive/weekly-reviews/<this-friday>-founder.md`. If `projects/decisions/` doesn't exist, it falls back to scanning `daily/` for `## Decisions` sections, and must not fabricate decisions.
3. **weekly-review-freelancer.md** (Freelancer) — lists active clients (subfolders of `projects/` containing a `scope.md`), and for each reads `scope.md`, `changes.md`, the past 7 days of `meetings/`, and the past 7 days of `daily/` mentions. For each client it reports estimated hours/effort, scope changes since last invoice, and anything that needs written confirmation before invoicing; it flags any client whose recent work doesn't match current scope as "needs scope conversation before invoice." Writes to `_archive/weekly-reviews/<this-friday>-freelancer.md`. Explicitly told to be conservative on hours and say "estimate not derivable from notes" rather than guess.
4. **weekly-review-kw.md** (Knowledge Worker) — reads the past 7 days of `daily/` and `people/<all>/meetings/`; extracts meetings attended (one-line summaries), decisions made or witnessed, asks made of the user not yet acted on, asks the user made of others not yet followed up, and anything flagged "look at this later" still outstanding. Outputs four H2 sections (Meetings, Decisions, My Open Asks, Their Open Asks) to `_archive/weekly-reviews/<this-friday>-kw.md`. The book flags "Their Open Asks" as "load-bearing... the section that catches a request from Tuesday's 1:1 that the user forgot about by Friday," and instructs Claude to be generous about what counts as an open ask.

### A6. The Companion Repository
Everything in Appendix A also exists as a file in a companion repo: `github.com/regardo911/claude-obsidian-second-brain`. It is organized by chapter, not by file type, so the folder a reader opens matches the chapter they're reading:
- `chapters/02-five-folder-schema/` — the folder worksheet from Appendix B2
- `chapters/04-build-the-vault/` — `make-vault.sh` and the five folder READMEs
- `chapters/05-claude-md/` — the A1 CLAUDE.md template plus the worked freelancer example
- `chapters/06-five-hooks/` — the five handlers, the assembled settings block, and offline fixtures
- `chapters/07-five-skills/` — capture, daily, plan, process-inbox, weekly-review
- `chapters/08-three-subagents/` — brag-spotter, slack-archaeologist, cross-linker
- `chapters/09-role-weekly-reviews/` — the four role variants
- `chapters/10-semantic-search/` — the install steps and the CORS gotcha
- `chapters/11-diagnostic/` — `vault-diagnostic.sh` and the link checker
- `chapters/12-thirty-day-plan/` — the plan template

The repo root also has a `README.md`, a `GOTCHAS.md` ("what broke while building it, and what it cost"), a `sample-vault/` (a small working vault so every script has something to read against), and a `tests/run.sh`.

Four things the book flags as worth knowing before cloning it: (1) the one command worth running first is the diagnostic — `./chapters/11-diagnostic/vault-diagnostic.sh ~/your-vault` answers four of the five questions from Appendix B1 by reading the reader's own vault against the same thresholds printed there, and prints a fix plan; (2) question 4 of that diagnostic needs the cross-linker subagent to answer, so the script prints "unknown" for it and tells the reader to run that subagent instead; (3) the diagnostic will never print a count it did not measure — it only reports on what it actually checked, never a fabricated or inferred number; (4) the scripts run with no key and no account, needing only bash, jq, and Python 3.9 or newer (the same floor Chapter 6 sets) — the skills and subagents are the one exception, since they are prompts Claude Code executes rather than standalone scripts, so they need the reader's own Claude Code. The repository ships them as files and states plainly that nothing in it tests what Claude actually does with them; it does not ship a live demo.

(This section was originally cut short by a page-boundary split in the source extraction, which separated "It will never print a count it did" from its continuation "not measure" on the following page — both halves have now been located and reunited above, together with the rest of that paragraph.)

### Overlap with earlier chapters
This appendix does **not** introduce new tooling concepts — it is a consolidation. Comparing it against this vault's own `Examples/` folder:
- **A1 (CLAUDE.md)** is the *blank template* version (placeholder bracketed instructions). It is functionally identical in structure to the filled-in worked example already built at `Examples/Ch5-CLAUDE.md` for Chapter 5 — that file is the "freelance backend developer" example instantiated from this same template. Neither supersedes the other: A1 is the master template to copy from fresh; Ch5's file is what it looks like filled in.
- **A2 (hooks + settings.json)** is byte-for-byte the same hook logic already built at `Examples/Ch6-Hooks/` (numbered `01-`...`05-` + `settings.json`) for Chapter 6. The appendix version uses the hooks' "real" filenames (`session-start.sh`, etc.) without numeric prefixes — this is the more copy-paste-ready, canonical naming, so **Appendix A's copy should be treated as the authoritative one to actually drop into a live vault's `.claude/` folder.**
- **A3 (five skills)** matches `Examples/Ch7-Skills/` exactly (same four files built there: capture, daily, plan, process-inbox — note Chapter 7's example folder is missing `weekly-review.md`, which Appendix A supplies in full). **Appendix A is the complete, authoritative set of five; Chapter 7's example folder is incomplete at four.**
- **A4 (three subagents)** matches `Examples/Ch8-Subagents/` exactly (brag-spotter, slack-archaeologist, cross-linker, all three present already).
- **A5 (four role-specific weekly reviews)** is genuinely new material built for this unit — no `Ch9-*` example folder existed in this vault before this appendix, even though Chapter 9 of the book presumably discusses the four roles narratively. This appendix is the first point at which the four runnable files actually got built in this vault.

## Core concepts (quick-scan version)

| Artifact name | What it's for | Real file path in this vault |
|---|---|---|
| CLAUDE.md template (A1) | Standing instructions: identity, folder schema, active projects, decision-log pointer, people rules, session-closer rules, anti-patterns | `Examples/Appendix-A-Artifacts/CLAUDE.md` |
| settings.json hooks block (A2) | Wires all 5 hook events to their handler scripts | `Examples/Appendix-A-Artifacts/.claude/settings.json` |
| session-start.sh (A2) | Injects full CLAUDE.md as context at session start/resume | `Examples/Appendix-A-Artifacts/.claude/hooks/session-start.sh` |
| user-prompt-submit.sh (A2) | Re-injects a short vault reminder + active project on every prompt | `Examples/Appendix-A-Artifacts/.claude/hooks/user-prompt-submit.sh` |
| post-tool-use.py (A2) | Logs every Edit/Write to today's daily note under `## Vault Activity` | `Examples/Appendix-A-Artifacts/.claude/hooks/post-tool-use.py` |
| pre-compact.sh (A2) | Directs Claude to extract decisions into the daily note before compaction | `Examples/Appendix-A-Artifacts/.claude/hooks/pre-compact.sh` |
| stop.sh (A2) | Runs the Session-Closer Rules if the session had vault activity | `Examples/Appendix-A-Artifacts/.claude/hooks/stop.sh` |
| /capture (A3) | Quick-drop a note into `_inbox/` with slug + date | `Examples/Appendix-A-Artifacts/.claude/commands/capture.md` |
| /daily (A3) | Open or create today's daily note with template | `Examples/Appendix-A-Artifacts/.claude/commands/daily.md` |
| /plan (A3) | Prioritize active projects, name what to do first | `Examples/Appendix-A-Artifacts/.claude/commands/plan.md` |
| /process-inbox (A3) | Propose routing for every inbox file (no auto-move) | `Examples/Appendix-A-Artifacts/.claude/commands/process-inbox.md` |
| /weekly-review (A3) | Generic 7-day summary (Decisions/Shipped/Open) | `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review.md` |
| brag-spotter subagent (A4) | Extracts genuine wins from 14 days of daily notes | `Examples/Appendix-A-Artifacts/.claude/agents/brag-spotter.md` |
| slack-archaeologist subagent (A4) | Extracts people-profile info from a pasted thread | `Examples/Appendix-A-Artifacts/.claude/agents/slack-archaeologist.md` |
| cross-linker subagent (A4) | Finds missing `[[wikilinks]]`, proposes only | `Examples/Appendix-A-Artifacts/.claude/agents/cross-linker.md` |
| /weekly-review-pm (A5) | PM-flavored review: sprint deltas + 1:1 prep | `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-pm.md` |
| /weekly-review-founder (A5) | Founder-flavored review: investor-update-ready bullets | `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-founder.md` |
| /weekly-review-freelancer (A5) | Freelancer-flavored review: per-client scope + hours | `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-freelancer.md` |
| /weekly-review-kw (A5) | Knowledge-worker review: forgotten open asks | `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-kw.md` |
| Companion repo (A6) | Everything above, cloneable, organized by chapter | `github.com/regardo911/claude-obsidian-second-brain` (external) |

## Explain it simply (the Feynman test)
Imagine you just watched someone build a piece of flat-pack furniture over nine separate videos, each one explaining a different part while they build it. Appendix A is the moment at the end where they hand you the actual instruction booklet with every part listed, no commentary, nothing to rewind. You don't need to remember which video showed the shelf bracket; you just open the booklet, find "shelf bracket," and copy it. That's all a "copy-paste artifacts pack" is: a reference page that trades explanation for completeness, so you can build the thing without re-watching anything.

## First-principles breakdown
**Claim:** Pre-built templates and artifacts save meaningful setup time and risk compared to building the same system from a blank file.

**Decomposition into basic truths:**
1. A working example encodes dozens of small decisions already made correctly (file paths, JSON key names, exit codes, frontmatter field names) that a first-time builder would otherwise have to discover one syntax error at a time.
2. Copying removes a whole class of errors — typos in a hook's matcher string, a missing `chmod +x`, a malformed JSON key — because the exact working text is reused rather than retyped from memory.
3. A template still needs customization at the points where it intentionally has placeholders (Identity, Active Projects) — those are marked explicitly, which tells the reader exactly where their judgment is required and where it isn't.

**Empirically grounded vs. anecdotal:** That copying reduces syntax errors is a near-mechanical, almost definitionally true claim (fewer independent keystrokes, fewer error opportunities) — this is grounded in how software authoring works, not a specific claim about this book's artifacts. The stronger claim that these *specific* artifacts (the five hooks, the three subagents) are well-designed for the stated folder schema is less independently verifiable from the text alone; it rests on the book's own worked examples and the companion repo's `GOTCHAS.md`, which is anecdotal (one author's build experience) rather than tested across many vaults.

**Rebuilt in plain language:** Starting from a file that already runs correctly is strictly faster and safer than starting from nothing, as long as you actually read what you're pasting rather than treating it as magic — the placeholders (Identity, Active Projects) are the parts the book is explicit you must fill in with true information, not fabricated text.

**Boundary conditions — when these need real customization vs. working as-is:** The hooks, skill files, and subagent definitions work as-is for any vault that adopts the exact five-folder schema (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`) — they hardcode those folder names in `awk` patterns and prose instructions. A vault with a different folder structure (e.g., PARA, or a Zettelkasten numbering scheme) would need every hook's folder-name references rewritten, not just CLAUDE.md's Identity section. Similarly, the weekly-review role variants assume specific sub-paths (`projects/sprint-*/`, `projects/decisions/`, `scope.md`/`changes.md` per client) that only exist if the reader has actually built those conventions — picking a role variant without that supporting structure in place will produce a mostly-empty review, which several of the prompts explicitly anticipate and tell Claude to handle honestly rather than paper over.

## Visual representation
No genuine embedded figure, diagram, or image was found for this appendix: the available source material is a plain-text extraction of the appendix (pages 161-175) with no accompanying PDF file present in the working environment to inspect for embedded images via `pypdf`/`pdfplumber`, and the extracted text itself contains no figure captions, callouts, or "Figure N" references anywhere in A1-A6. This section is diagram-only.

```mermaid
graph TD
    Root["Vault root"] --> CLAUDEMD["CLAUDE.md (A1)"]
    Root --> DotClaude[".claude/"]
    DotClaude --> Settings["settings.json (A2 — wires all 5 hooks)"]
    DotClaude --> Hooks[".claude/hooks/"]
    DotClaude --> Commands[".claude/commands/"]
    DotClaude --> Agents[".claude/agents/"]

    Hooks --> H1["session-start.sh"]
    Hooks --> H2["user-prompt-submit.sh"]
    Hooks --> H3["post-tool-use.py"]
    Hooks --> H4["pre-compact.sh"]
    Hooks --> H5["stop.sh"]

    Commands --> C1["capture.md (A3)"]
    Commands --> C2["daily.md (A3)"]
    Commands --> C3["plan.md (A3)"]
    Commands --> C4["process-inbox.md (A3)"]
    Commands --> C5["weekly-review.md (A3)"]
    Commands --> C6["weekly-review-pm.md (A5)"]
    Commands --> C7["weekly-review-founder.md (A5)"]
    Commands --> C8["weekly-review-freelancer.md (A5)"]
    Commands --> C9["weekly-review-kw.md (A5)"]

    Agents --> A1a["brag-spotter.md (A4)"]
    Agents --> A2a["slack-archaeologist.md (A4)"]
    Agents --> A3a["cross-linker.md (A4)"]

    Root --> Folders["_inbox/ projects/ daily/ people/ _archive/"]
```

## Worked example — built directly in your vault
Every artifact from A1-A5 was built as a real file under `Examples/Appendix-A-Artifacts/`, laid out as it would actually sit inside a live Claude Code project (a `.claude/` folder at the root alongside `CLAUDE.md`):

- `Examples/Appendix-A-Artifacts/CLAUDE.md` — the A1 template, placeholders intact
- `Examples/Appendix-A-Artifacts/.claude/settings.json` — the A2 hooks-wiring block
- `Examples/Appendix-A-Artifacts/.claude/hooks/session-start.sh`
- `Examples/Appendix-A-Artifacts/.claude/hooks/user-prompt-submit.sh`
- `Examples/Appendix-A-Artifacts/.claude/hooks/post-tool-use.py`
- `Examples/Appendix-A-Artifacts/.claude/hooks/pre-compact.sh`
- `Examples/Appendix-A-Artifacts/.claude/hooks/stop.sh` (all five hook scripts were also `chmod +x`'d, per the book's instruction)
- `Examples/Appendix-A-Artifacts/.claude/commands/capture.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/daily.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/plan.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/process-inbox.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-pm.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-founder.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-freelancer.md`
- `Examples/Appendix-A-Artifacts/.claude/commands/weekly-review-kw.md`
- `Examples/Appendix-A-Artifacts/.claude/agents/brag-spotter.md`
- `Examples/Appendix-A-Artifacts/.claude/agents/slack-archaeologist.md`
- `Examples/Appendix-A-Artifacts/.claude/agents/cross-linker.md`

**Overlap/supersession vs. earlier chapters' Examples/:** as detailed above, this duplicates `Ch5-CLAUDE.md` (template vs. filled example — complementary, not a conflict), `Ch6-Hooks/` (identical logic, cleaner filenames — treat Appendix A's copy as canonical for actual deployment), and `Ch8-Subagents/` (identical, no change). It supersedes `Ch7-Skills/` by adding the missing `weekly-review.md`, and it is the first and only place the four A5 role-review variants exist in this vault.

## Real-world implementation guide
1. Decide whether you are building fresh or already have a `Ch5`/`Ch6`/`Ch7`/`Ch8` setup from earlier chapters — if you already have those, only the four A5 role variants and the corrected `Ch7` `weekly-review.md` are strictly new for you.
2. Copy `Examples/Appendix-A-Artifacts/CLAUDE.md` to your real vault's root, then replace the `[Identity]` and `[Active Projects]` placeholder blocks with your real information — never leave the bracketed placeholder text in a live vault.
3. Copy the whole `.claude/` folder (settings.json, hooks/, commands/, agents/) into your vault root, preserving the relative paths.
4. Run `chmod +x .claude/hooks/*.sh .claude/hooks/*.py` so Claude Code can actually execute the handlers (the book is explicit about this step).
5. Confirm `jq` is installed (every hook handler pipes its output through `jq -n` to build valid JSON) — on macOS, `brew install jq` if missing.
6. Open the vault in Claude Code and start a session; `session-start.sh` should fire and inject CLAUDE.md context automatically — verify this happened before relying on any of the skills or subagents.
7. Pick exactly one of the four A5 role-review templates that matches your real work and keep only that one active as `/weekly-review-<role>` (the book: "Pick one. Author it.") — don't run all four, since each assumes different supporting folder structure (sprint folders, `projects/decisions/`, per-client `scope.md`).
8. Optionally clone the companion repo (`github.com/regardo911/claude-obsidian-second-brain`) if you'd rather diff against its chapter-organized copies, or read its `GOTCHAS.md` for known pitfalls, instead of retyping everything from this vault.

**Checklist**
- [ ] CLAUDE.md copied to vault root with Identity/Active Projects filled in (no bracketed placeholders left)
- [ ] Full `.claude/` tree (settings.json, hooks/, commands/, agents/) copied into vault root
- [ ] All five hook scripts made executable (`chmod +x`)
- [ ] `jq` confirmed installed and on PATH
- [ ] First session confirmed to load CLAUDE.md via `session-start.sh`
- [ ] Exactly one A5 weekly-review role variant chosen and the other three removed or ignored

## What the source doesn't tell you — community perspective (web research, 2026)
Three checks against Anthropic's current official Claude Code documentation (searched November 2026):
- **Hooks schema**: the official Hooks reference at code.claude.com/docs/en/hooks confirms the `hookSpecificOutput.hookEventName` + `additionalContext` pattern these scripts use is still current, and adds detail the book doesn't mention: `SessionStart` output is capped at 10,000 characters, and `PreCompact`'s stdout becomes instructions for the compaction summary itself (not a direct message to Claude), which matters for anyone wondering why `pre-compact.sh`'s directive is phrased the way it is.
- **Custom slash commands**: `.claude/commands/<name>.md` with YAML frontmatter (`description`, optionally `argument-hint`, `model`) and `$ARGUMENTS`/`$1`/`$2` placeholders matches exactly what the book's five A3 and four A5 skill files do. One nuance the book doesn't mention: as of 2026, Claude Code's "skills" system (`.claude/skills/<name>/SKILL.md`) has effectively merged with custom commands — a skill and a command can both create the same `/name`, with the skill taking precedence if both exist, though the legacy `.claude/commands/` files (like this appendix's) continue to work unchanged.
- **Subagent frontmatter**: the official sub-agents docs confirm `name` and `description` are the only strictly required fields, that `tools` is a comma-separated string (not a YAML list) inherited entirely from the parent conversation if omitted, and that `model` can be `sonnet`/`opus`/`haiku`/`inherit` — all consistent with the book's three A4 subagent files. The docs also list several additional optional fields the book doesn't use (`permissionMode`, `maxTurns`, `disallowedTools`, `memory`, `effort`) that a reader could add later without breaking anything already in these files.

## Deeper commentary — how this applies to your setup specifically
No specific user project context was provided for this unit, so this section stays general — for a generic knowledge worker or builder who uses Claude Code day to day, the practical value of this appendix is less about the specific folder names (`_inbox/`, `projects/`, etc.) and more about the pattern each artifact demonstrates: hooks that inject context automatically so you never retype standing instructions, skill files that turn a repeated multi-step task into one slash command, and subagents scoped to a narrow read/write permission set so an "extraction" task can't accidentally rewrite unrelated files. If your own vault or project uses different folder names, the fastest adoption path is not to rename your folders to match the book — it's to take these files as a reference for *how* a hook, skill, or subagent is structured, then substitute your own folder names into the same shapes.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Copy the A1 CLAUDE.md template and fill in only the two bracketed sections (Identity, Active Projects) with real information
- [ ] Deploy all five A2 hooks together, not piecemeal — they're designed to cooperate (session-start loads context, user-prompt-submit reinforces it, post-tool-use logs activity, pre-compact and stop both close out the session)
- [ ] Add the missing `weekly-review.md` generic skill if you only built Chapter 7's four skills earlier
- [ ] Pick exactly one A5 role-specific weekly review variant rather than running all four
- [ ] Verify `jq` is installed before relying on any hook, since every handler depends on it to emit valid JSON

## Questions / things to decide for your own vault
- Does your real vault actually use the exact five-folder schema (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`), or will every hook's `awk`/path logic need rewriting first?
- Which of the four A5 weekly-review roles (PM, Founder, Freelancer, Knowledge Worker) actually matches your work, and do you have the supporting folder structure it assumes (sprint folders, `projects/decisions/`, per-client `scope.md`/`changes.md`)?
- Do you want to clone the companion GitHub repo for diffing/updates, or keep a hand-copied version in this vault as the source of truth?
- Should the cross-linker subagent's proposals feed directly into `/process-inbox`-style manual confirmation, or stay a separate periodic check?

## Practice
- Exercises: [[Appendix A - Exercises]] · Answers: [[Appendix A - Exercises - Answers]]
- Quiz: [[Appendix A - Quiz]] · Answers: [[Appendix A - Quiz - Answers]]
- First-principles assignments: [[Appendix A - First-Principles Assignments]] · Answers: [[Appendix A - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/appa` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
["Obsidian + Claude Code: The Second Brain Setup That Actually Works"](https://www.youtube.com/watch?v=Y2rpFa43jTo) — a YouTube tutorial covering the same general CLAUDE.md + hooks + Obsidian second-brain setup pattern this appendix packages. It is not the book's own companion video (none was found), but it covers the same subject matter and real URL.

## Sources (external, beyond the original material)
- [Hooks reference - Claude Code Docs](https://code.claude.com/docs/en/hooks)
- [Create custom subagents - Claude Code Docs](https://code.claude.com/docs/en/sub-agents)
- [Claude Code Slash-Command Frontmatter Reference](https://devpane.tools/claude-agent/slash-command-frontmatter)
- [regardo911/claude-obsidian-second-brain (DeepWiki documentation)](https://deepwiki.com/regardo911/claude-obsidian-second-brain)
- ["Obsidian + Claude Code: The Second Brain Setup That Actually Works" (YouTube)](https://www.youtube.com/watch?v=Y2rpFa43jTo)

## Footnotes
None verifiable beyond what's cited above — the book itself does not use footnotes in this appendix; its only external citations are the companion repo (`github.com/regardo911/claude-obsidian-second-brain`, confirmed real via search) and the `obsidian-mind` repo the subagents are adapted from (`github.com/breferrari/obsidian-mind`, named in-text but not independently re-verified here).

## Claude's pick — what I'd flag as most important
- The five hooks in A2 are the actual mechanism that makes CLAUDE.md "stick" across a session — without them, CLAUDE.md is just a file Claude might read once; with them, its content and a condensed reminder get re-injected automatically at start, on every prompt, and at session close.
- A2's naming convention (plain `session-start.sh` etc., no numeric prefixes) should be treated as the canonical version to actually deploy, since it's cleaner than the `01-`...`05-` prefixed copies built earlier for Chapter 6.
- The four A5 role-review variants are the one genuinely new deliverable in this appendix — worth building even if you already have everything else from Chapters 5-8, since no earlier chapter's Examples/ folder contained them.

## Related
- Previous: [[Chapter 12 - Ship the Next 30 Days]]
- Next: [[Appendix B - The 20-Minute Vault Diagnostic]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
