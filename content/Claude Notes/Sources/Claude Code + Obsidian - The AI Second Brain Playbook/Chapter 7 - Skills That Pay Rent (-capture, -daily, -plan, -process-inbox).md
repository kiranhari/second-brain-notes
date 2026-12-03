---
title: "Chapter 7 — Skills That Pay Rent (/capture, /daily, /plan, /process-inbox)"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 7
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 7 — Skills That Pay Rent (/capture, /daily, /plan, /process-inbox)

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 7: "Skills That Pay Rent (/capture, /daily, /plan, /process-inbox)." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> A vault with a CLAUDE.md and hooks still does nothing by itself; the chapter ships five short, named, slash-command skills — `/capture`, `/daily`, `/plan`, `/process-inbox`, and `/weekly-review` — each a markdown file under 50 lines, that together handle roughly 80% of the daily friction the vault exists to remove.

## Why this matters
The previous chapters built the container: five folders, a CLAUDE.md, hooks that enforce conventions. None of that moves unless it is invoked. The chapter opens on a real failure mode quoted from Reddit: a user who built the whole system and then admitted he did not know what he wanted it to do. Skills are the fix for that specific gap. They are the invocation layer — short, repeatable, named workflows triggered by typing a slash command, so the discipline lives in a file instead of in the user's memory or willpower. Run the right ones daily and weekly, and the vault becomes something opened before the inbox rather than after.

## Direct quotes from the source

> [!quote] On the gap this chapter closes
> "That's the gap this chapter closes. Vault + CLAUDE.md + hooks gets you a system that reads itself and writes back. By itself, it does nothing for you."

> [!quote] On what a skill is
> "A skill in Claude Code is a markdown file that creates a slash command."

> [!quote] On skills not being scripts
> "Below the frontmatter sits the body: plain-English instructions to Claude about what the skill does and how to do it. Claude reads the body when the slash command fires and follows the instructions. Skills are not scripts; they are prompts the model executes. This is why they can be 20 lines and still do meaningful work."

> [!quote] On the safety of not auto-moving files
> "Auto-moving inbox items based on AI judgment is the kind of thing that loses notes when Claude misroutes a file. The friction is the safety."

> [!quote] On the skill-writing discipline
> "The skill prompt is short, specific, and concrete about steps. It names the input, the output location, and the format. It does not hedge with 'consider doing X' — it says 'do X.' The skill that lands is the one Claude can execute without ambiguity."

## The chapter in full (so you never need to go back to the source)

### The setup
A Reddit user, u/One_Interaction_149, replies to the author's original thread describing exactly the stall this chapter targets: vault built, CLAUDE.md written, hooks wired — and then, in his own words, "I was inspired by your post so I did a bit of this, but also realized, I dont know what I want it to do." The chapter frames skills as the direct answer. They are short, named, repeatable workflows triggered with a slash command. The chapter ships five: `/capture`, `/daily`, `/plan`, `/process-inbox`, `/weekly-review`. Each is a markdown file under 50 lines. Together they are claimed to account for roughly 80% of the daily friction the vault is supposed to eliminate.

### What a skill is, in two file formats
A skill is a markdown file that creates a slash command, and the chapter states there are two valid formats, both still supported by the docs at time of writing:

- **Legacy format**: a file at `.claude/commands/<name>.md`. It is a single markdown document with optional YAML frontmatter at the top. The filename becomes the command — `.claude/commands/capture.md` creates `/capture`.
- **Recommended new format**: a directory at `.claude/skills/<name>/SKILL.md`, containing the SKILL.md plus optional supporting files. This format supports more frontmatter options (invocation control, `allowed-tools`), which matters for skills meant to be invoked automatically by Claude based on their description rather than only typed manually.

The chapter deliberately uses `.claude/commands/` for all five skills in this chapter, calling it the simpler format that matches the book's outline phrasing. It flags the SKILL.md format as worth adopting once a reader needs the extra capabilities: automatic invocation, attached supporting files, restricted tool access. For skills a user will always type manually, the legacy format is described as fine and staying out of the way.

Naming rules given explicitly: lowercase letters, numbers, and hyphens only; maximum 64 characters; no underscores or spaces. All five skills in the chapter comply.

Frontmatter is short. The one field the chapter calls out as genuinely mattering for most skills is `description`, used by Claude if it ever invokes the skill automatically based on context. The example frontmatter block given:
```
---
description: Drop a one-line note into _inbox/ with today's date.
---
```
Below the frontmatter sits the body — plain-English instructions telling Claude what the skill does and how to do it. The chapter is explicit that skills are not scripts; they are prompts the model executes, which is why a 20-line file can still do meaningful work.

### /capture: Drop Anything Into the Inbox
Described as the highest-frequency skill in the set. Any time the user has something worth remembering and does not yet know where it lives, they type `/capture` followed by the thing, and the skill writes a properly named markdown file into `_inbox/`. Saved as `.claude/commands/capture.md`, the full prompt body instructs Claude to:
1. Generate a short kebab-case slug from the input (3–5 words, lowercase, hyphens, no punctuation).
2. Create a file at `_inbox/<today>-<slug>.md`, where `<today>` is the current date in ISO format (YYYY-MM-DD).
3. Populate the file body with an H1 heading of the original input, a blank line, the literal text "Captured: " plus today's date in long form, a blank line, then the original `$ARGUMENTS` text again as a paragraph for searchability.
4. Reply with exactly one line: "Captured: <full path>" — no embellishment, no summary, no commentary, because the point of capture is speed.

Usage examples given verbatim in the chapter:
- `/capture Slack thread about Q3 rollout — links to the PRD`
- `/capture idea: schema-first beats prompt-engineering as a thesis chapter`
- `/capture client paying us late again — notify Priya by Wednesday`

Each invocation takes about three seconds end-to-end — the time for Claude to read the prompt and write a one-paragraph file — and the user opens Obsidian afterward just to confirm. The chapter's stated advantage over typing notes straight into Obsidian: slug format, date prefix, and file location are all consistent without the user thinking about any of it, which means after a week of running `/capture` ten times a day, `_inbox/` fills with consistently named files that downstream skills (namely `/process-inbox`) can process predictably. As the chapter puts it, the discipline lives in the skill, not in the user's willpower.

### /daily: Today's File, Pre-Templated
Creates today's daily file with a consistent structure if it does not already exist, and leaves it alone (just confirming the path) if it does. Saved as `.claude/commands/daily.md`, the prompt instructs Claude to:
1. Compute today's date in ISO format.
2. Check whether `daily/<today>.md` exists; if yes, reply "Daily note exists: <full path>" and stop.
3. If it does not exist, create it with a template containing an H1 of today's date in long form (example given: "Sunday, April 26"), then three H2 sections: **Intent** (one bullet — the day's priority), **Done** (filled in throughout the day, one line per shipped item), and **Open** (filled in at end of day — questions or items rolling forward).
4. Reply with "Daily note created: <full path>".

The chapter's prescribed usage: run `/daily` first thing in the morning, fill the Intent bullet as the first move of the workday, append to Done as things ship, and log unresolved items into Open at day's end. The payoff is deferred to Chapter 9: the `/weekly-review` skill (and its role-specific variants) reads the past seven days of daily files to produce a Friday summary, and that summary comes out cleaner precisely because every daily file shares the same three sections, so the weekly skill always knows where to look.

### /plan: Reorder Active Projects By Priority
Reads every README in `projects/` and outputs a prioritized list with one-line reasoning per project, meant to run Monday mornings or whenever the active project list starts slipping out of the user's head. Saved as `.claude/commands/plan.md`, the prompt instructs Claude to:
1. List every direct subfolder of `projects/`. For each: read its README.md (or the first 200 lines of any project notes), read its `decisions.md` if present, and note the project name, goal, and any deadlines mentioned.
2. Output a markdown list ordering projects by priority, each entry giving the project name (linked to its folder), a one-line description, and a one-line reasoning for its placement.
3. After the list, write 2–3 sentences naming specifically what the user should do first today — naming the project and the next concrete action.

The prompt explicitly instructs Claude to be opinionated about priority, using available signals (explicit deadlines, recency of activity in `decisions.md`, scope size, blockers mentioned), and to name obvious conflicts — for example, two projects sharing a deadline that both need significant time. The output goes to stdout only; the skill does not write a file. The chapter calls this output ephemeral, "a Monday-morning briefing you read once and act on," and notes that if the user wants to preserve it, they manually copy the output into `daily/<monday>.md` under Intent — the skill itself does not make that call.

The chapter calls out the opinionated framing as the specific element that earns the skill its rent: Claude can produce a polite, noncommittal priority list, or a list with strong picks and named tradeoffs, and the prompt is written to force the second. The author states plainly that their first version of the skill returned hedged language, and that adding the two explicit instructions — "Be opinionated about priority" and "If there are obvious conflicts ... name them" — pushed Claude toward the useful version. The stated lesson: "The skill prompt is a contract; write it like one."

### /process-inbox: Sort The Capture Pile
Reads every file in `_inbox/`, suggests a destination folder for each, and either moves them on confirmation or outputs the list for manual review. Meant to run weekly, ideally during the Friday review. Saved as `.claude/commands/process-inbox.md`, the prompt instructs Claude to:
1. List every file in `_inbox/`. For each: read its contents, determine which folder it belongs in (`projects/<which?>`, `daily/<which date?>`, `people/<which person?>`, or `_archive/`), and recommend a renamed filename if appropriate (for example, adding a project prefix).
2. Output a markdown table with columns: current path, recommended destination path, one-line reason.
3. Explicitly do NOT move files automatically — wait for the user to review the table.

If Claude is unsure of a file's destination, the prompt instructs it to mark that row "needs review," explain why in one line, and never invent a destination; the user handles the ambiguous ones by hand. The chapter flags two things worth noticing. First, the no-auto-move rule is deliberate: auto-moving inbox items on AI judgment risks losing notes when Claude misroutes a file, so the friction (a human reviewing a table before anything moves) is framed as the safety mechanism, not a limitation. Second, the "needs review" fallback is the same anti-hallucination discipline that runs through the rest of the book — an honest "I don't know" beats a confident wrong answer. The chapter notes that after running `/process-inbox` for a few weeks, the routing table starts looking obvious: most captures have clear destinations Claude routes reliably, and the "needs review" pile shrinks as the user's capture discipline tightens.

### /weekly-review: Friday's Summary
Reads the past seven days of daily files and produces a markdown summary with three sections — decisions made, work shipped, items still open — run at end of day Friday or first thing Saturday. Saved as `.claude/commands/weekly-review.md`, the prompt instructs Claude to:
1. Compute the 7-day date range (today and 6 days back).
2. List and read each `daily/<date>.md` file in that range.
3. Extract across all files: decisions made (any line naming an architectural, scope, or direction-setting choice), work shipped (items from Done sections representing completed deliverables, not routine task ticks), and items still open (items from Open sections unresolved at week's end).
4. Output a markdown document with three H2 sections (Decisions, Work shipped, Open), each a bulleted list of significant entries only — explicitly skipping noise such as routine emails or brief meeting notes.
5. Write the output to `_archive/weekly-reviews/<this-friday>.md`.
6. Reply with "Weekly review written: <full path>".

The chapter frames the accumulating output in `_archive/weekly-reviews/` as, after a few months, a chronological record of decisions, shipped work, and open items per week — source material for quarterly reviews, performance-review prep, and answering "what did I work on in March?" since Claude can read across these files to surface patterns over time. Role-specific variants (PM, founder, freelancer, knowledge worker) are deferred to Chapter 9 — same base skill, different extraction rules (a PM version pulls 1:1 prep from `people/`; a freelancer version pulls scope-drift signals from `projects/<client>/`). The skill reproduced in this chapter is the universal base version.

Note on this unit's scope: this note's title and the vault's build task focus on the four most load-bearing skills — `/capture`, `/daily`, `/plan`, `/process-inbox` — which is why only those four were built as real files in this vault's Examples folder (see "Worked example" below). `/weekly-review` is documented in full above because it is part of the chapter's content and is referenced by name throughout, but its real file build is left for the Chapter 9 material the book itself points to.

### The build step, checkpoint, and deliverable
The chapter's literal build step: create `.claude/commands/` inside the vault root if it does not exist (`mkdir -p .claude/commands`), create the five files (`capture.md`, `daily.md`, `plan.md`, `process-inbox.md`, `weekly-review.md`) using the chapter's listings as starting templates (adjusted to the reader's own schema if it differs), restart the Claude Code session (skill directories are watched and new skills usually appear without a restart, but a fresh session is called the safest way to confirm registration), then run each skill once to verify it fires: `/capture this is a smoke-test capture` (should write a file into `_inbox/`), `/daily` (should create or confirm today's file), `/plan` (should output a priority list), `/process-inbox` (should output the routing table), `/weekly-review` (should write a summary into `_archive/weekly-reviews/`).

**Checkpoint:** running `/capture` with a one-line input creates a properly formatted note in `_inbox/` with a timestamp and a kebab-case slug derived from the input — open the file in Obsidian to verify the structure matches the skill's template.

**Deliverable:** five working skill files in `.claude/commands/` the user can re-run on demand. The vault stays consistent because the skills enforce the conventions, not the user's memory.

### Every recurring command becomes a skill
A second Reddit user, u/YouWillConcur, replying on a 150-upvote r/ObsidianMD skeptic thread, asks the author to describe their actual playbook and heuristics in depth. The chapter's answer: the playbook is the skill files — the heuristic IS the skill file, and encoding it once means never re-typing it. The five skills above are framed as a starter set, not a ceiling. The stated pattern: anything typed into Claude more than twice in a similar shape becomes a skill — a specific email triage prompt becomes `/triage-email`, a meeting-prep workflow becomes `/prep-meeting`, a code-review checklist becomes `/review-pr`. Each new skill is one markdown file under 50 lines; the cost to add one is small, and the savings compound.

The discipline for writing skill prompts that earn their keep is stated as identical to the discipline for writing CLAUDE.md sections: short, specific, concrete about steps, naming the input, the output location, and the format, never hedging with "consider doing X" in favor of "do X." The skill that lands, per the chapter, is the one Claude can execute without ambiguity.

### What skills won't do for you
The chapter names a natural ceiling: when a workflow is too big for one prompt — when it needs to read many files, hold a long context, or run multiple back-and-forth steps — it stops being a skill and becomes a subagent (the subject of the next chapter). Skills fail, per the chapter, when stretched outside one lane: short prompt, single context window, one-shot execution, deterministic output to a known path. Three specific limits are named:

1. **No state across multiple invocations.** A workflow where step one happens today, step two tomorrow, and step three after Thursday's meeting is three separate skills (or three invocations of the same skill with different inputs), not one multi-day skill.
2. **No schedule enforcement.** The runtime fires hooks on lifecycle events, not skills on cron schedules. Wanting `/weekly-review` to run automatically every Friday at 5 p.m. means wiring a cron job that types the slash command — skills are invoked, not scheduled.
3. **No decision-making for non-routine work.** The five skills each handle a recurring shape of task. A hard architectural call does not get a `/decide-architecture` skill; it gets the user writing down context and thinking it through by hand. Skills are for work whose shape is already figured out — novel work stays the user's job.

The chapter closes by warning against over-investing in skill files for jobs that are really one-time prompts: the five skills plus a handful of role-specific ones are called "usually enough for the first six months," with an explicit instruction to resist the urge to skill-ify everything.

## Core concepts (quick-scan version)

| Skill/command | What it does | When you'd run it |
|---|---|---|
| `/capture` | Writes a dated, slugged markdown file into `_inbox/` from a one-line input, with an H1 of the original text, a "Captured:" date line, and the raw input repeated for search | Any time something is worth remembering and you don't yet know where it lives; highest-frequency skill in the set |
| `/daily` | Creates `daily/<today>.md` from a 3-section template (Intent, Done, Open) if it doesn't exist yet; otherwise just confirms the path | First thing every workday |
| `/plan` | Reads every `projects/` subfolder's README and decisions.md, outputs an opinionated priority-ordered list plus a "do this first today" recommendation; output is ephemeral (stdout only) | Monday mornings, or whenever the active project list feels like it's slipping |
| `/process-inbox` | Reads `_inbox/`, proposes a destination (`projects/`, `daily/`, `people/`, or `_archive/`) and optional rename for each file in a markdown table; never moves files automatically, flags uncertain ones "needs review" | Weekly, ideally during the Friday review |
| `/weekly-review` | Reads the last 7 days of `daily/` files, extracts Decisions / Work shipped / Open into 3 H2 sections, writes the result to `_archive/weekly-reviews/<friday>.md` | End of day Friday or first thing Saturday |

## Explain it simply (the Feynman test)
Think of each skill as a saved keyboard macro, except instead of replaying keystrokes, it replays a set of instructions that an assistant reads and carries out. You do not re-explain "put this in the inbox with today's date and a short filename" every single time you have a stray thought — you type `/capture` and the macro does the same filing move it always does. `/daily` is the equivalent of a notebook that already has today's date and three headings printed on the page before you open it, so you never start the day staring at a blank sheet wondering what to write first. `/plan` is like asking a colleague who has actually read all your project notes to rank them for you on Monday morning and tell you which one to start on, instead of you staring at five open browser tabs trying to remember which deadline is closer. `/process-inbox` is a mail sorter that reads your pile of unopened letters, guesses which drawer each one belongs in, and hands you a checklist to approve — it never files anything on its own, because a sorter that silently misfiles your mail is worse than a pile you still have to deal with yourself. The whole chapter's point: a skill is a chore you've already figured out how to do, written down once so it takes one typed word instead of a fresh explanation every time.

## First-principles breakdown
The chapter's central claim is the "pays rent" framing itself: a skill is worth keeping only if what it returns (time saved, consistency enforced, friction removed) exceeds what it costs to run and maintain (the one-time cost of writing a markdown file, plus the ongoing cost of typing the slash command each time). Decomposed into basic truths:

1. **Any repeated task has a fixed "shape."** If a workflow is typed into an assistant in roughly the same form more than twice, that repetition is itself evidence the shape is stable enough to encode once. This is the chapter's explicit rule of thumb ("anything you find yourself typing into Claude more than twice in a similar shape becomes a skill") — a practical heuristic, not an empirically measured threshold.
2. **Friction compounds, and removing it per-instance compounds too.** A 3-second `/capture` invocation run ten times a day is a different cost structure than writing ten inconsistent notes by hand; the saving is not in any single use but in the elimination of per-use decision-making (where does this go, what do I name it, what format). This is the book's working theory of habit formation: lower the activation cost of the desired behavior (capturing, reviewing) and the behavior happens more often. It is plausible and consistent with general habit-formation literature, but the chapter does not cite that literature directly — it is argued from the author's own experience.
3. **A skill only pays rent if its output is used.** `/plan`'s ephemeral, stdout-only output is a deliberate design choice reflecting this: a file nobody reopens is waste, so the skill does not default to writing one. This is an architectural decision grounded in the chapter's own stated principle ("the skill prompt is a contract"), not a general law.
4. **Consistency has compounding downstream value.** `/capture`'s rent is partly paid later, not at the moment of use — a consistently named `_inbox/` file is what lets `/process-inbox` run reliably weeks later. This is the chapter's clearest empirically-grounded claim: structured input genuinely does make automated downstream processing (by both Claude and the user) more reliable, which is a straightforward claim about data consistency rather than anecdote.

Boundary conditions where a skill stops paying rent, per the chapter's own stated limits: when the task needs state across multiple days (skills don't persist state between invocations — that is three skills or three invocations, not one), when it needs to run on a schedule rather than on demand (skills are invoked, not scheduled — cron is a separate mechanism), when the workflow outgrows a single prompt and single context window (that is a subagent, covered next chapter), and when the task is genuinely novel, non-routine judgment work that has not yet had its "shape" discovered (skills can't substitute for figuring out the shape in the first place). (approx. 310 words)

## Visual representation
No embedded figure was found for this chapter: the only source available for this task was the extracted plain-text file at `/tmp/claude_obsidian_book/chapters/07-skills-that-pay-rent.txt` with no accompanying PDF, so no `page.images` extraction was possible for PDF pages 84–96. This section includes only the Mermaid recreation of the workflow loop described in the chapter.

```mermaid
flowchart LR
    subgraph Daily["Daily loop"]
        C["/capture\n(anytime, friction-free)"] --> I["_inbox/"]
        D["/daily\n(first thing each morning)"] --> DF["daily/<today>.md\nIntent / Done / Open"]
    end
    subgraph Weekly["Weekly loop"]
        PI["/process-inbox\n(Friday review)"] --> ROUTE{Routing table\nreviewed by you}
        ROUTE -- "confirmed moves" --> PROJ["projects/"]
        ROUTE -- "confirmed moves" --> DF
        ROUTE -- "confirmed moves" --> PPL["people/"]
        ROUTE -- "needs review" --> YOU[You decide manually]
        WR["/weekly-review\n(Fri EOD / Sat AM)"] --> ARCH["_archive/weekly-reviews/<friday>.md"]
    end
    subgraph MondayPlan["Monday kickoff"]
        PL["/plan\n(Monday morning)"] --> BRIEF["Opinionated priority list\n(stdout only, ephemeral)"]
    end

    I --> PI
    DF --> WR
    ARCH -. "informs" .-> BRIEF
    BRIEF -. "action feeds" .-> DF
```

The loop reads left to right across a week: `/capture` feeds `_inbox/` continuously, `/daily` opens each day's file, `/process-inbox` empties the inbox into its real homes once a week, `/weekly-review` rolls the week's daily files into an archived summary, and `/plan` closes the loop by reading the project state (informed by what was shipped and archived) to set the next week's priorities.

## Worked example — built directly in your vault
Four of the five skills described in the chapter were built as real, usable Claude Code command files in this vault, under:

- `Examples/Ch7-Skills/capture.md` — the `/capture` skill exactly as specified: generates a kebab-case slug from `$ARGUMENTS`, writes `_inbox/<today>-<slug>.md` with an H1, a "Captured:" date line, and the original input repeated as a paragraph, then replies with a single confirmation line.
- `Examples/Ch7-Skills/daily.md` — the `/daily` skill: checks for `daily/<today>.md`, creates it from the Intent / Done / Open template if missing, or confirms the existing path.
- `Examples/Ch7-Skills/plan.md` — the `/plan` skill: walks every `projects/` subfolder, reads README and decisions.md, and outputs an opinionated, conflict-naming priority list plus a "do this first" recommendation to stdout only.
- `Examples/Ch7-Skills/process-inbox.md` — the `/process-inbox` skill: reads `_inbox/`, proposes destinations and renames in a markdown table, marks uncertain files "needs review," and never moves anything automatically.

Each file uses the legacy `.claude/commands/<name>.md` format the chapter specifies (single markdown file, YAML frontmatter with a `description` field, plain-English instruction body below it) and can be copied as-is into any vault's `.claude/commands/` directory to create the matching slash command. `/weekly-review` was documented in full in the walkthrough above (it is part of this chapter's source content) but was not built as a fifth file here, since this unit's deliverable scope is the four skills named in the chapter title; a reader wanting it can copy the prompt body given in "The chapter in full" directly into `.claude/commands/weekly-review.md`.

## Real-world implementation guide
1. From your vault root, create the commands directory: `mkdir -p .claude/commands`.
2. Copy the four files from `Examples/Ch7-Skills/` in this vault (`capture.md`, `daily.md`, `plan.md`, `process-inbox.md`) into your real vault's `.claude/commands/`. Add a fifth, `weekly-review.md`, using the prompt body reproduced in this note's walkthrough if you want the full original five.
3. Adjust any folder names in the prompt bodies (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`) if your own vault uses different names than the book's convention from Chapter 4.
4. Start a fresh Claude Code session inside your vault (`cd` into the vault root, then `claude`) so the new command files register.
5. Smoke-test each one in order: run `/capture this is a smoke-test capture` and confirm a new file appears in `_inbox/`; run `/daily` and confirm today's file is created with all three sections; run `/plan` and confirm it reads your `projects/` subfolders and produces an opinionated (not hedged) list; run `/process-inbox` and confirm it outputs a table without moving any files.
6. If you want to use the new (recommended) format instead of the legacy one, move each file from `.claude/commands/<name>.md` to `.claude/skills/<name>/SKILL.md` — the content stays the same, you gain `allowed-tools` and auto-invocation frontmatter options.
7. Resist adding every conceivable skill on day one. Add a new one only once you notice yourself typing a similar prompt shape for the third time.

Checklist:
- [ ] `.claude/commands/` exists at your vault root with `capture.md`, `daily.md`, `plan.md`, `process-inbox.md` (and optionally `weekly-review.md`)
- [ ] A fresh Claude Code session has been started inside the vault since adding the files
- [ ] Each skill has been run at least once and produces the output described above
- [ ] `/process-inbox` has been confirmed to never move files without your review
- [ ] Folder names inside each skill's prompt body match your actual vault structure
- [ ] You have a rule for yourself for when a repeated prompt becomes a new skill (the chapter's suggestion: more than twice in a similar shape)

## What the source doesn't tell you — community perspective (web research, 2026)
The chapter presents `.claude/commands/<name>.md` as one of "two valid file formats, both still supported by the docs." Current Anthropic documentation confirms this is accurate as of this research but adds an important nuance the chapter (likely written before the merge) does not mention: custom slash commands and Skills have since been formally merged into one system. Per the official Claude Code Agent SDK docs, "slash commands" and the newer `SKILL.md` format both create the same `/command` interface, and files in `.claude/commands/` continue to work unchanged — but if both a command file and a SKILL.md exist with the same name, the skill version takes precedence (source: [Extend agents with skills — Claude Code Docs](https://code.claude.com/docs/en/agent-sdk/slash-commands)).

Community write-ups sharpen the distinction the chapter gestures at (legacy vs. "recommended new format") into a clearer rule of thumb: slash commands are explicit and user-initiated — "You type /command, and Claude executes that command. Nothing runs until you ask for it" — while Skills can auto-invoke themselves based on semantic matching against their `description` field at session start, without the user typing anything (source: [Skills vs Slash Commands: One Works, One's a Prayer — Medium](https://medium.com/@lakshminp/skills-vs-slash-commands-one-works-ones-a-prayer-fa6b065e78e6)). This matches the chapter's own framing of `description` as "what Claude uses if it ever invokes the skill automatically."

A second gotcha surfaced by community sources and relevant to this chapter's "keep skills under 50 lines" guidance: slash command content is inserted into context on every invocation, while Skills only load their frontmatter description at startup and lazy-load the full body only when a request matches — meaning a vault that grows to dozens of skills stays cheap in the Skills format but can bloat context faster in the plain commands format if many are loaded per session (source: same Medium analysis, corroborated by [Claude Code Skills vs Slash Commands: Complete 2026 Guide — The Prompt Shelf](https://thepromptshelf.dev/blog/claude-code-skills-vs-slash-commands-complete-guide-2026/)). This is a reasonable argument for reconsidering the chapter's choice of the legacy format once a vault's skill count grows well past five.

On the PKM-specific community: real open-source repos exist applying this exact pattern to Obsidian vaults, including `ballred/obsidian-claude-pkm` (a starter kit with `/onboard` and `/adopt` commands for personalizing and migrating a vault) and `ashish141199/obsidian-claude-code` (slash commands `/day`, `/new`, `/research`, `/brainstorm`, `/answer` for an atomic-note, flat-structure workflow) — confirming the chapter's five-skill pattern is a documented, replicated approach rather than a one-off technique (source: [GitHub search summary, see Sources below]).

## Deeper commentary — how this applies to your setup specifically
No specific project or role was given for this note, so this stays general, aimed at a generic knowledge worker or independent builder already using Claude Code day to day. For that reader, the most transferable idea in this chapter is not any one of the four skill files themselves but the underlying rule for deciding when to make a new one: more than two similar-shaped prompts. A builder juggling code review, PR descriptions, and release notes should audit their own last two weeks of Claude Code chat history for exactly that pattern before writing a single new skill — the chapter's own example (`/plan` returning hedged output until the prompt explicitly demanded opinions and named conflicts) is a useful template for how to iterate a skill once it exists: if the output feels too safe or too vague, the fix is almost always adding a blunt instruction ("be opinionated," "name the conflict"), not adding more structure. The explicit non-goals section (no cross-invocation state, no scheduling, no judgment calls on novel work) is equally worth internalizing before over-building: a generic builder's temptation is to try to make one mega-skill that "handles everything," and this chapter's answer is that the moment a workflow needs state, a schedule, or genuine judgment, it has left skill territory and should become either three smaller skills, a cron job, or a subagent (Chapter 8's subject).

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Create `.claude/commands/` in your vault and populate it with the four (or five) skill files from this chapter
- [ ] Run `/capture` on your very next stray thought instead of typing it loose into Obsidian
- [ ] Run `/daily` first thing tomorrow morning before opening anything else
- [ ] Schedule a weekly `/process-inbox` + `/weekly-review` pass, ideally both on Friday
- [ ] Write every new skill prompt as a contract: name the input, the output location, and the format — no hedging language
- [ ] Track prompts you type more than twice in a similar shape as candidates for a new skill, rather than skill-ifying speculatively

## Questions / things to decide for your own vault
- Will you adopt the legacy `.claude/commands/` format as the chapter does, or move straight to `.claude/skills/<name>/SKILL.md` given that the formats have since merged and the SKILL.md format now gets precedence when both exist?
- Should `/process-inbox` ever be allowed to auto-move high-confidence files, or does the chapter's "friction is the safety" argument hold permanently for your own risk tolerance?
- Is `/plan`'s ephemeral, stdout-only output the right call for you, or would you rather it always append to the day's Intent section automatically?
- At what skill count does your own vault's context budget start to matter enough to justify migrating from plain commands to the lazy-loading Skills format?

## Practice
- Exercises: [[Chapter 7 - Exercises]] · Answers: [[Chapter 7 - Exercises - Answers]]
- Quiz: [[Chapter 7 - Quiz]] · Answers: [[Chapter 7 - Quiz - Answers]]
- First-principles assignments: [[Chapter 7 - First-Principles Assignments]] · Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch7` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
["How to Create Custom Slash Commands in Claude Code"](https://www.youtube.com/watch?v=_s1-u_IyUxU) — a step-by-step walkthrough of building custom slash commands in Claude Code, directly relevant to this chapter's `.claude/commands/` build step. (Found via web search; not independently viewed in full — verify the content matches before relying on it as a tutorial.)

## Sources (external, beyond the original material)
- [Extend agents with skills — Claude Code Docs](https://code.claude.com/docs/en/agent-sdk/slash-commands)
- [Skills vs Slash Commands: One Works, One's a Prayer — Medium](https://medium.com/@lakshminp/skills-vs-slash-commands-one-works-ones-a-prayer-fa6b065e78e6)
- [Claude Code Skills vs Slash Commands: Complete 2026 Guide — The Prompt Shelf](https://thepromptshelf.dev/blog/claude-code-skills-vs-slash-commands-complete-guide-2026/)
- [obsidian-claude-pkm — GitHub](https://github.com/ballred/obsidian-claude-pkm)
- [obsidian-claude-code — GitHub](https://github.com/ashish141199/obsidian-claude-code)
- ["How to Create Custom Slash Commands in Claude Code" — YouTube](https://www.youtube.com/watch?v=_s1-u_IyUxU)

## Footnotes
None verifiable beyond the two Reddit threads (r/ObsidianMD, quoting u/One_Interaction_149 and u/YouWillConcur) the chapter quotes directly in the body text above; the book does not include numbered footnotes or a bibliography for this chapter.

## Claude's pick — what I'd flag as most important
- The "more than twice in a similar shape becomes a skill" rule is the single most reusable idea in the chapter — it is a concrete trigger condition, not a vague suggestion to "automate your workflow."
- `/process-inbox`'s refusal to auto-move files is the chapter's best-argued design decision: it trades a small amount of convenience for an explicit guarantee against silent data loss, and that tradeoff is worth copying into any future skill that touches existing files.
- The explicit list of what skills won't do (no state across invocations, no scheduling, no novel judgment) is more valuable long-term than the five skill recipes themselves, because it is what stops a reader from over-engineering a skill into something that should have been a subagent or a cron job.

## Related
- Previous: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
- Next: [[Chapter 8 - Three Subagents That Pay Rent]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
