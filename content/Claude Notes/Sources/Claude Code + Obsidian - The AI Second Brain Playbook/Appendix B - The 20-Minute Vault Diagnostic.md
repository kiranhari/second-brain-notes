---
title: "Appendix B — The 20-Minute Vault Diagnostic"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: "Appendix B"
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Appendix B — The 20-Minute Vault Diagnostic

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Appendix B: "The 20-Minute Vault Diagnostic." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> Appendix B is the canonical, full copy-paste version of the five-question vault diagnostic that Chapter 11 previews in narrative form — plus a folder-mapping worksheet, the complete `link-check.sh` script, and a quick-reference card of every file path and command the book uses.

## Why this matters
Chapter 11 ("When It Breaks, And the 20-Minute Diagnostic") introduces the five-question diagnostic as a "BUILD STEP" inside a longer chapter about failure modes. That version is enough to run the diagnostic once, but it is embedded in prose and does not give you a print-ready table, the worksheet for migrating existing notes into the five-folder schema, or the actual script text. Appendix B exists to be torn out and used: a single page you print monthly, a script you save once and run forever, and a reference card you pin near your terminal so you stop re-deriving file paths from memory. The appendix explicitly frames itself as copy-paste material, consistent with Appendix A (The Copy-Paste Artifacts Pack) immediately before it.

The deeper point under the checklist is that vault rot is slow and silent. Nothing breaks loudly when a wikilink goes dead or a project folder goes stale for a month — the vault keeps opening, keeps looking fine, and keeps quietly losing the property that made it useful in the first place: being a trustworthy map of what you were doing and why. A timed, numeric-threshold diagnostic catches that kind of rot while it is still cheap to fix, instead of waiting for the moment you actually need a piece of information and discover the vault can't give it to you.

## Direct quotes from the source
> [!quote] On running the diagnostic
> "Run this monthly. Print as a single page. Each question has a numeric threshold. Crossing the threshold means "fix this now"; staying under means "monitor and address at next weekly review.""

> [!quote] On what the output is
> "The output of the diagnostic is a one-page fix plan. Write it to _archive/diagnostics/<today>.md as a checklist; act on the items at your next session."

> [!quote] On a clean result still having value
> "If all five came in under threshold, your vault is in good shape. The diagnostic still has value as a periodic baseline; running it monthly keeps the vault honest even when nothing's broken yet."

> [!quote] On the folder-mapping worksheet's discipline
> "Don't agonize over edge cases; the discipline is to decide."

> [!quote] On the link-check script's archive exclusion
> "Paths inside _archive/ are skipped because archived notes are allowed to reference each other and the rest of the live vault without bidirectional integrity."

## The chapter in full (so you never need to go back to the source)

Appendix B is organized into four numbered sections: B1 the Five-Question Diagnostic, B2 the Folder-Mapping Worksheet, B3 the Link-Check Script, and B4 the Quick Reference Card.

### B1. The Five-Question Diagnostic
This is the heart of the appendix: a table of five questions, each with a numeric threshold and a named fix, meant to be run monthly and printed as a single page.

1. **Dead wikilinks.** Run `markdown-link-check` or your own link-checker script (B3 below gives you one). Count how many dead `[[wikilinks]]` it finds. Threshold: more than 5. If crossed, the fix is to run the cross-linker subagent (introduced in Chapter 8) in reverse mode and apply its suggested fixes.
2. **Inbox staleness.** List everything in `_inbox/`. Count how many items were created more than 7 days ago. Threshold: more than 3. If crossed, the fix is to process the inbox now — route items to their real folders or to `_archive/`.
3. **Stale projects.** List the subfolders of `projects/`. Count how many have not been touched in 30 days. Threshold: more than 2. If crossed, the fix is to move stale projects to `_archive/projects/<name>/`.
4. **Cross-link gaps.** Run the cross-linker subagent and count how many missing-link suggestions it produces. Threshold: more than 10. If crossed, the fix is to spend an hour reviewing the suggestions and applying the high-confidence ones.
5. **CLAUDE.md freshness.** Check the file's modification date. Threshold: more than 90 days since last touched. If crossed, the fix is to update the Active Projects section, audit the schema, and refresh the file generally.

The procedure around the five questions matters as much as the questions themselves. The output of a diagnostic run is not just a mental note — it is a written one-page fix plan saved to `_archive/diagnostics/<today>.md`, formatted as a checklist, to be acted on at the next session. This turns the diagnostic into a dated artifact in its own right: a record of vault health you can look back on across months. And the appendix is explicit that an all-clear result is not a wasted 20 minutes — a monthly diagnostic that finds nothing wrong is still doing its job, which is keeping the vault honest as a recurring baseline rather than something you only check when it already feels broken.

### B2. Folder-Mapping Worksheet
This section exists for one specific, practical moment: migrating a pile of pre-existing notes into the five-folder schema from Chapter 2 (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`). The appendix gives a worksheet, not just a rule, because the hard part of migration is not knowing the folder definitions — it is the moment-by-moment decision of where one specific messy note goes.

The worksheet is a table with two columns per folder: what belongs there, and what explicitly does not.

- `_inbox/`: quick, unclassified captures, and anything you intend to process within 7 days. It does NOT hold notes you've already routed, or settled reference material.
- `projects/<name>/`: active project work, specifically a README, a `decisions.md`, and a `notes.md` per project. It does NOT hold dormant projects (those move to `_archive/`) or one-off captures that don't rise to project status.
- `daily/<date>.md`: standups, meeting notes, scratch thinking, end-of-day brain-dumps, ISO-dated. It does NOT hold long-form project notes — those belong in `projects/`.
- `people/<name>/`: a profile, a meetings subfolder, and open asks, for each recurring contact. It does NOT hold one-off contacts you will likely never interact with again.
- `_archive/`: dormant projects, processed daily notes from prior periods, anything moved out of active use. It does NOT hold new material — new material always starts in `_inbox/` first.

The migration procedure itself is simple by design: for each note in your sample, write its title in column A and its destination folder in column B. The appendix flags a specific failure mode directly — if a note seems to fit two folders, you must pick exactly one, because "ambiguous notes that have two homes always end up in neither." In other words, indecision at migration time is itself the bug the worksheet is built to prevent. The appendix tells you not to agonize over edge cases; the discipline the exercise is training is decisiveness, not perfect categorization.

### B3. Link-Check Script
This is the most concrete section: a full, runnable bash script, with exact save instructions. Save it as `scripts/link-check.sh` at the vault root, and run `chmod +x scripts/link-check.sh` so it is executable. It is meant to run as part of the monthly diagnostic (it's the tool that answers Question 1 of B1).

The script does two independent passes over the vault:

- **Pass one — dead wikilinks.** It greps every markdown file for `[[wikilink]]` patterns (including the `[[Note|Display Text]]` form), extracts just the target note name (stripping any `|Display Text` suffix), de-duplicates the list, and for each target checks whether a matching `.md` file exists anywhere in the vault outside `.obsidian/` and `_archive/`. Anything with no match prints under a `=== Dead wikilinks ===` header.
- **Pass two — dead path links.** It greps every markdown file for relative markdown links of the form `[text](path/to/file.md)`, extracts just the path, de-duplicates, and checks whether that path actually exists on disk. Anything missing prints under a `=== Dead path links ===` header.

Two implementation details the appendix calls out explicitly, because they are easy to get wrong if you modify the script:

- Wikilinks with display text have their target extracted *before* the pipe character — the display text itself is irrelevant to whether the link resolves.
- Paths inside `_archive/` are deliberately excluded from the first pass's search space. The reasoning given is that archived notes are allowed to reference each other, and the rest of the live vault, without the same bidirectional-integrity guarantee the active vault holds itself to. If you want the script to also audit the archive, you remove the `-not -path "./_archive/*"` exclusion yourself.

Cadence and thresholds for this specific script are separate from the B1 table: run it quarterly as its own pass (not just as Q1 of the monthly diagnostic), and the fix depends on the count. Over 20 dead links means scheduling a dedicated 30-minute cleanup session. Between 5 and 20 means folding the fixes into your next regular weekly review rather than stopping everything for them. The appendix also notes that the cross-linker subagent from Chapter 8 can propose link replacements for the most common dead-link cases, so the fix doesn't have to be fully manual.

### B4. Quick Reference Card
The final section is explicitly a printable reference, not a procedure: "every file path the book touches, in one card." It has three parts.

First, the full vault directory tree, annotated with which chapter introduced each path: `CLAUDE.md` (Chapter 5), `_inbox/`, `projects/`, `daily/`, `people/`, `_archive/` (all Chapter 2), `scripts/link-check.sh` (this appendix, B3), and the `.claude/` directory with its `settings.json` (Chapter 6 / Appendix A2), five hook scripts (Chapter 6: `session-start.sh`, `user-prompt-submit.sh`, `post-tool-use.py`, `pre-compact.sh`, `stop.sh`), six command files (Chapters 7 and 9), and three subagent files (Chapter 8: `brag-spotter.md`, `slack-archaeologist.md`, `cross-linker.md`).

Second, the key CLI commands grouped by purpose: setup commands (installing Claude Code via `curl -fsSL https://claude.ai/install.sh | bash`, and pulling the embedding model via `ollama pull nomic-embed-text` for Chapter 10's semantic search), daily-use commands (`cd ~/vault && claude` to start a session in the vault, `claude agents` to list registered subagents, `claude mcp` to manage MCP servers), and the one diagnostic command (`bash scripts/link-check.sh` for the monthly dead-link scan).

Third, the key slash commands as a single list: `/capture <thought>`, `/daily`, `/plan`, `/process-inbox`, `/weekly-review`, `/weekly-review-<role>` (with role being pm, founder, freelancer, or kw), and `/agents` to open the subagent UI inside Claude Code.

The card then gives a fourth part, "Recovery commands when things stall," with three entries: `chmod +x .claude/hooks/*.sh` for when hooks are not firing, `which jq || brew install jq` for when SessionStart is silent (SessionStart's handler depends on `jq` being installed), and a manual test command — `echo '{"session_id":"t","cwd":"'"$PWD"'","hook_event_name":"SessionStart","source":"startup"}' | .claude/hooks/session-start.sh` — to test SessionStart directly from the terminal, plus `claude agents` to verify subagent registration.

Fifth and last, two environment variables: `OLLAMA_ORIGINS=app://obsidian.md*`, required for Obsidian to talk to a local Ollama instance (Chapter 10's semantic search), and `CLAUDE_PROJECT_DIR`, which Claude Code sets automatically and which is available inside hooks.

The appendix, and the book's main body, closes on this line: "That is the entire surface area of the system. Two dozen files. A handful of commands. Nothing exotic. The compounding value comes from using it daily, not from configuring it cleverly." (This closing sentence was recovered from the page immediately following this appendix's original extraction range — the chapter-splitting script that prepared the extracted text for this unit cut the appendix one page early, so this last paragraph had been missing until corrected here.)

## Core concepts (quick-scan version)

| Step # | Check | What a pass/fail looks like |
|---|---|---|
| B1-Q1 | Dead wikilink count (via link-checker) | Pass: 5 or fewer. Fail (>5): run cross-linker subagent in reverse mode, apply fixes |
| B1-Q2 | Inbox items older than 7 days | Pass: 3 or fewer. Fail (>3): process inbox now, route to folders or `_archive/` |
| B1-Q3 | Project subfolders untouched 30+ days | Pass: 2 or fewer. Fail (>2): move to `_archive/projects/<name>/` |
| B1-Q4 | Cross-linker missing-link suggestions | Pass: 10 or fewer. Fail (>10): spend an hour applying high-confidence suggestions |
| B1-Q5 | Days since `CLAUDE.md` last modified | Pass: under 90 days. Fail (>90): update Active Projects, audit schema, refresh |
| B2 | Folder-mapping worksheet decision per note | Pass: every sampled note assigned exactly one folder. Fail: any note left "ambiguous" with two candidate homes |
| B3 | `link-check.sh` dead-link count (quarterly run) | Pass: 5 or fewer, no action. Fail (5-20): fold into weekly review. Fail (>20): schedule 30-min cleanup |
| B4 | Quick-reference card paths/commands | Pass: vault structure and hook permissions match the card. Fail: hooks non-executable (`chmod +x .claude/hooks/*.sh`) |

## Explain it simply (the Feynman test)
Think of this appendix as your car's pre-trip inspection checklist, the kind a driving instructor teaches you to run before every long trip: check the tire pressure, check the oil, check the lights, check the mirrors. You don't need a mechanic for any of it, and none of it takes more than a couple of minutes per item — but skip it for a few months and small problems (a slow leak, a dim bulb) turn into a breakdown on the highway at the worst possible time.

The vault diagnostic is the same idea applied to a folder of notes instead of a car. Dead links are like a tire slowly losing air: nothing stops working today, but every week it gets a little worse, and if you never check, you eventually get a flat at a bad moment — in this case, the moment you actually need to find something and the link to it is broken. A pile-up in your inbox is like letting mail accumulate on the passenger seat: each piece is harmless, but the pile itself becomes the obstacle. The worksheet in B2 is like a sorting bin system at a recycling center: every item gets exactly one bin, and the rule "when in doubt, just pick one" exists because a maybe-pile never gets smaller, it just gets more mixed. And the quick-reference card in B4 is the equivalent of the laminated card some drivers keep in the glovebox listing fuse locations and tire pressure numbers, so you're not trying to remember them from scratch under pressure.

## First-principles breakdown
**Claim:** a structured, timed diagnostic catches issues faster than ad-hoc debugging.

**Basic truths underneath it:**
1. Decay in a self-maintained system (a vault, a codebase, a car) is usually gradual and silent, not sudden and loud — so detecting it requires deliberately looking, not waiting to be told.
2. A fixed, small set of numeric thresholds turns a fuzzy question ("does my vault feel okay?") into a binary one per check ("is this number above or below 5?"), which removes the decision fatigue of deciding whether something counts as "bad enough to fix."
3. A time-boxed check (20 minutes) is more likely to actually get run on a recurring basis than an open-ended "review everything," because open-ended reviews have no natural stopping point and get deferred.
4. Writing the output as a dated, saved artifact (`_archive/diagnostics/<today>.md`) converts a one-time check into a trend you can compare across months, which ad-hoc debugging (reacting only when something visibly breaks) never produces.

**What's empirically grounded vs. anecdotal:** the general claim that structured checklists outperform unstructured, memory-based troubleshooting has real support outside this book — it is the same logic behind aviation and medical pre-flight/pre-op checklists, and it matches standard IT troubleshooting methodology (see the Google SRE and CompTIA material cited below). The specific numeric thresholds in this appendix (5 dead links, 3 stale inbox items, 2 stale projects, 10 missing-link suggestions, 90 days for `CLAUDE.md`) are the book's own calibration for its own five-folder schema — they are plausible and internally consistent but not independently validated by outside research; they are a reasonable starting default, not a measured optimum.

**Rebuilt in plain language:** if you write down a short, fixed list of "numbers that should stay low" and check them on a schedule, you'll catch drift in your system while it's still a five-minute fix, instead of only noticing once it's already a frustrating mess that takes an hour to untangle.

**Boundary conditions — what this diagnostic won't catch:** it only measures structural and metadata signals (link rot, file ages, folder staleness) — it says nothing about whether the content itself is accurate, well-organized at the paragraph level, or actually useful. A vault can pass all five checks and still contain outdated decisions, contradictory notes, or a schema that no longer fits how you actually work (that deeper problem is what the quarterly schema review, referenced in Chapter 11, is for — not this monthly diagnostic). It also can't catch problems the five questions simply don't ask about, such as duplicate content across files, or a `people/` folder that's accurate but socially awkward to maintain. It is a floor, not a ceiling.

## Visual representation
No real embedded diagram or figure was available to check for this appendix: the source material provided for this unit is a plain-text extraction (`/tmp/claude_obsidian_book/chapters/appendix-b-diagnostic.txt`) with no accompanying PDF file present on disk, so a pypdf/pdfplumber image-extraction pass could not be run. If a genuine figure exists on pages 176-181 of the original PDF, it was not accessible here — flagging this rather than fabricating a figure. The Mermaid flowchart below is a recreation of the diagnostic's step sequence, not a reproduction of a book figure.

```mermaid
flowchart TD
    A[Start: 20-minute monthly diagnostic] --> B{Q1: Dead wikilinks > 5?}
    B -->|Yes| B1[Run cross-linker subagent,<br/>reverse mode, apply fixes]
    B -->|No| C
    B1 --> C{Q2: Inbox items > 7 days old,<br/>more than 3?}
    C -->|Yes| C1[Process inbox now:<br/>route to folders or _archive/]
    C -->|No| D
    C1 --> D{Q3: Stale project folders<br/>(30+ days), more than 2?}
    D -->|Yes| D1[Move to _archive/projects/name/]
    D -->|No| E
    D1 --> E{Q4: Cross-linker missing-link<br/>suggestions > 10?}
    E -->|Yes| E1[Spend an hour applying<br/>high-confidence suggestions]
    E -->|No| F
    E1 --> F{Q5: CLAUDE.md untouched<br/>for 90+ days?}
    F -->|Yes| F1[Update Active Projects,<br/>audit schema, refresh]
    F -->|No| G
    F1 --> G[Write one-page fix plan to<br/>_archive/diagnostics/today.md]
    G --> H[Act on fix plan at next session]
    H --> I[Vault in good shape either way —<br/>repeat monthly as baseline]
```

## Worked example — built directly in your vault
The full, real, usable diagnostic checklist built from this appendix lives at `../Examples/Appendix-B-Vault-Diagnostic.md` (full path: `Claude Code + Obsidian - The AI Second Brain Playbook/Examples/Appendix-B-Vault-Diagnostic.md`). It reproduces every check from B1 through B4 as literal Obsidian `- [ ]` checkbox items, in the book's original order, plus the full `link-check.sh` script verbatim in a code block and the complete vault-structure tree and command lists from B4.

Its relationship to Chapter 11: that chapter's build step is covered separately by `Examples/Ch11-Troubleshooting-Checklist.md`, which is explicitly labeled there as "the chapter's working version, not a replacement for Appendix B." This file is that replacement — the canonical, more complete script collection the Chapter 11 note promised to cross-link to once it existed. Both files now link to each other.

## Real-world implementation guide
1. Open `../Examples/Appendix-B-Vault-Diagnostic.md` in Obsidian right now.
2. Save the `link-check.sh` code block from section B3 of that file into `scripts/link-check.sh` in your actual vault, then run `chmod +x scripts/link-check.sh`.
3. Run `bash scripts/link-check.sh` from your vault root and record the dead-wikilink and dead-path-link counts.
4. Work through the B1 checkboxes top to bottom, checking each item off as you answer it, and check off the "If crossed" sub-item only for questions that actually crossed threshold.
5. If you are still migrating notes into the five-folder schema, use the B2 table and checkboxes to classify your current backlog, one note at a time, picking exactly one folder per note.
6. Write your fix plan to `_archive/diagnostics/<today>.md` as a checklist, per the final B1 checkbox.
7. Print or screenshot the B4 quick-reference card for your own desk setup.

Meta-checklist — how to use the diagnostic file itself:
- [ ] Set a recurring monthly reminder (calendar, `/weekly-review`, or similar) to open the checklist file
- [ ] Re-check every `- [ ]` box fresh each run — do not treat last month's checked boxes as still valid
- [ ] Always write the dated fix-plan file in `_archive/diagnostics/`, even on an all-clear run
- [ ] Run `link-check.sh` on its own quarterly cadence in addition to its role inside the monthly Q1 check
- [ ] Keep the B4 card physically or visually accessible (pinned note, printed card) rather than re-deriving paths from memory
- [ ] Update this checklist file itself if your own vault's thresholds or folder names diverge from the book's defaults

## What the source doesn't tell you — community perspective (web research, 2026)
The book's five-question diagnostic is a vault-specific instance of a much older idea: structured, checklist-driven troubleshooting outperforms ad-hoc debugging because it removes reliance on memory and turns diagnosis into a repeatable procedure. Google's SRE material frames this as "divide and conquer" — work systematically through a stack rather than guessing, and document results as you go, because "this documentation may be crucial in helping you remember exactly what happened and prevent having to repeat these steps" ([Google SRE — Troubleshooting Methodology](https://sre.google/sre-book/effective-troubleshooting/)). CompTIA's standard IT troubleshooting methodology describes the same shape as a cycle — identify, test, plan, implement, verify, document — while noting it's "just a guide" since every environment differs ([CompTIA — Troubleshooting Methodology](https://www.comptia.org/en-us/blog/use-a-troubleshooting-methodology-for-more-efficient-it-support/)). A popular "systematic-debugging" agent-skill pattern circulating in the Claude Code community in 2026 pushes this further with a hard rule: find root cause before any fix, and if three attempted fixes each reveal a new problem, stop fixing — the pattern itself, not the individual bug, is likely wrong ([systematic-debugging skill, Alex Cinovoj](https://alexcinovoj.com/skills/systematic-debugging); also mirrored in [obra/superpowers on GitHub](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md)).

On the Obsidian-plus-Claude-Code side specifically, there is now a small ecosystem of community vault-diagnostic tooling that goes beyond this book's five questions. The Obsidian Forum hosts a free, MIT-licensed "Vault Health Check" — a deliberately read-only Claude Code routine that audits a vault for staleness, unlinked notes, and drift, writes a single report, and is permission-locked so it cannot edit, move, or delete anything ([Vault Health Check, Obsidian Forum](https://forum.obsidian.md/t/vault-health-check-a-read-only-claude-code-routine-that-audits-your-vault-free-mit/117831)). There's also a packaged "Vault Maintenance" skill on mcpmarket.com that automates "vault gardening" — scanning for orphan notes, missing frontmatter, stale drafts, and duplicates ([Vault Maintenance skill, mcpmarket.com](https://mcpmarket.com/tools/skills/vault-maintenance)), and a `vault-health` skill with built-in checks for orphans, dead ends, and broken links ([vault-health, skills.lc](https://skills.lc/npolgado/.nporc/npolgado-nporc-claude-skills-vault-health-skill-md)). The common thread across all of these compared to this book's appendix: they check more dimensions (orphan notes, frontmatter completeness, duplicates) than the book's five questions, but none of the ones found here add the book's specific numeric-threshold-plus-named-fix structure — that pairing of "count X, and if it crosses N, do Y" is this book's own contribution, not something the wider community has standardized on.

## Deeper commentary — how this applies to your setup specifically
No specific user project or vault context was provided for this unit, so this section stays general and speaks to a generic persona: a knowledge worker or builder who uses Claude Code day to day and maintains a personal Obsidian vault alongside it, without a named project to anchor the advice to.

For that persona, the most load-bearing part of this appendix is not the five questions themselves — it's the instruction to write the fix plan to a dated file in `_archive/diagnostics/`. Without that file, each diagnostic run is an isolated data point you'll forget by next month; with it, you build a time series of your own vault's health, and patterns emerge that a single run can't show you — for example, if the same project folder keeps showing up as "stale" diagnostic after diagnostic, that's a signal the project itself may be dead rather than the folder being mis-filed. The B2 folder-mapping worksheet is most useful in the first month of adopting this system, when there's a backlog of pre-existing notes to sort; after that initial migration, most knowledge workers will find B1 and B3 are the ones they actually run on a recurring cadence. The specific numeric thresholds (5, 3, 2, 10, 90) are reasonable defaults but are not universal laws — a very active builder running multiple concurrent projects may find "2 stale projects" too aggressive a threshold and want to raise it, while someone running a single focused project might want to tighten it.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Build or copy `scripts/link-check.sh` into your vault root and make it executable
- [ ] Run the full five-question diagnostic monthly, on a fixed schedule, not just when something feels broken
- [ ] Always write the fix plan to a dated file in `_archive/diagnostics/` — even on a clean run
- [ ] Use the B2 folder-mapping worksheet once, fully, during any migration of pre-existing notes
- [ ] Pin or print the B4 quick-reference card so file paths and commands aren't reconstructed from memory under pressure
- [ ] Treat an all-clear diagnostic as a success, not a wasted check — the baseline value compounds over time

## Questions / things to decide for your own vault
- Are the book's default thresholds (5 dead links, 3 stale inbox items, 2 stale projects, 10 missing-link suggestions, 90 days for `CLAUDE.md`) right for your actual usage pattern, or should you calibrate them up or down after a few months of data?
- Should the monthly diagnostic and the quarterly `link-check.sh` cadence be two separate calendar reminders, or should the quarterly runs simply be every third monthly run?
- Do you want the cross-linker subagent to auto-apply high-confidence fixes, or should every fix stay a manual review step even at the "more than 10 suggestions" threshold?
- Should you extend the diagnostic with any of the community checks found in research above (orphan notes, missing frontmatter, duplicate detection) that this book's five questions don't cover?

## Practice
- Exercises: [[Appendix B - Exercises]] · Answers: [[Appendix B - Exercises - Answers]]
- Quiz: [[Appendix B - Quiz]] · Answers: [[Appendix B - Quiz - Answers]]
- First-principles assignments: [[Appendix B - First-Principles Assignments]] · Answers: [[Appendix B - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/appb` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
["Claude Code + Obsidian Memory Is Incredibly Powerful"](https://www.youtube.com/watch?v=Npchvg2cEKo) — a general Claude Code + Obsidian memory-workflow video found via search. It covers the broader memory/vault pairing this book teaches, not this specific diagnostic checklist, so treat it as supporting context rather than a direct companion to Appendix B.

## Sources (external, beyond the original material)
- [Google SRE — Troubleshooting Methodology: A Learning Path](https://sre.google/sre-book/effective-troubleshooting/)
- [CompTIA — Use a Troubleshooting Methodology for More Efficient IT Support](https://www.comptia.org/en-us/blog/use-a-troubleshooting-methodology-for-more-efficient-it-support/)
- [systematic-debugging — Agent skill, Alex Cinovoj](https://alexcinovoj.com/skills/systematic-debugging)
- [obra/superpowers systematic-debugging SKILL.md, GitHub](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md)
- [Vault Health Check: a read-only Claude Code routine, Obsidian Forum](https://forum.obsidian.md/t/vault-health-check-a-read-only-claude-code-routine-that-audits-your-vault-free-mit/117831)
- [Vault Maintenance: Claude Code Skill for Obsidian Health, mcpmarket.com](https://mcpmarket.com/tools/skills/vault-maintenance)
- [vault-health - Claude Code AI Agent Skill, skills.lc](https://skills.lc/npolgado/.nporc/npolgado-nporc-claude-skills-vault-health-skill-md)
- ["Claude Code + Obsidian Memory Is Incredibly Powerful" (YouTube)](https://www.youtube.com/watch?v=Npchvg2cEKo)

## Footnotes
None verifiable beyond the source text itself — the appendix does not cite external sources or statistics of its own.

## Claude's pick — what I'd flag as most important
- The fix-plan artifact (`_archive/diagnostics/<today>.md`) matters more than the five numbers — it's what turns a one-time check into a trend you can actually learn from.
- The B2 worksheet's real lesson isn't the folder table, it's "ambiguous notes that have two homes always end up in neither" — indecision, not miscategorization, is the actual failure mode it prevents.
- This diagnostic measures structure (links, file ages, folder staleness), not content quality — passing all five checks is a floor, not a guarantee the vault's actual notes are still good.

## Related
- Previous: [[Appendix A - The Copy-Paste Artifacts Pack]]
- Next: [[Appendix C - Reading List]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
