---
title: "Chapter 8 — Three Subagents That Pay Rent"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 8
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 8 — Three Subagents That Pay Rent

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 8: "Three Subagents That Pay Rent." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> A subagent is a heuristic written down once as a markdown file with frontmatter at `.claude/agents/<name>.md`, run in its own isolated context window, and invoked on demand — brag-spotter, slack-archaeologist, and cross-linker are three starter examples that each do a job too big for a skill and too repeatable to keep doing by hand.

## Why this matters

As a vault grows past a couple hundred notes, the parent Claude Code session cannot hold the relevant slice of it in context anymore. Skills run sequentially inside the parent's own context window — fine for short, deterministic jobs, but every file a skill reads adds to the same working memory you are trying to keep clean. A subagent solves this differently: it launches in its own fresh context, does a scoped job, and reports back a summary rather than a transcript. The parent's context stays clean no matter how many files the subagent reads. This chapter gives three concrete, reusable subagents — brag-spotter, slack-archaeologist, and cross-linker — plus the general rule for deciding when a new job deserves its own subagent file rather than a skill or a one-off prompt.

## Direct quotes from the source

> [!quote] On what a subagent actually is
> "The honest answer is the heuristic is the subagent. A subagent is a heuristic encoded as a markdown file with frontmatter. You don't describe what you do; you write down what you do, and Claude runs it on demand."

> [!quote] On the skills-vs-subagents line
> "Skills run inside the main Claude Code session. They share the parent's context window. They execute sequentially... Subagents run in their own context window. They are launched from the parent session via the Task tool, but the subagent's session is independent: a fresh context, a clean working memory, a fixed mandate."

> [!quote] On the append-only discipline in slack-archaeologist
> "The append-only discipline is load-bearing. You don't want a subagent rewriting profiles based on partial information. Each Slack-archaeology pass adds a dated section; you can read backward through them and see how your understanding of a colleague evolved."

> [!quote] On narrow write scope
> "The narrower the write scope, the easier it is to trust."

> [!quote] On when a job deserves a subagent
> "The rule for a new subagent: if you have a job that runs more than once a month, takes more than ten minutes by hand, and benefits from a fresh context, write a subagent. If any of those three are not true, leave it as a skill or as a manual prompt."

## The chapter in full (so you never need to go back to the source)

### The frame: a Reddit question answered with a mechanism

The chapter opens on a real exchange: a user named u/YouWillConcur, replying on a 150-upvote ObsidianMD skeptic thread, asked the author to describe in depth what they do and what heuristics they use. The author's answer is that the heuristic *is* the subagent — you write down what you do once as a markdown file, and Claude runs it whenever you need it. All three subagents covered in the chapter are drawn from the published `obsidian-mind` repo at `github.com/breferrari/obsidian-mind` (MIT-licensed, around 2,000 stars on GitHub at the time of writing), which is the supporting code for u/gawein's 285-line operating manual post on r/ClaudeAI. The book notes that the Reddit user and the GitHub owner appear to be the same person, and that this distinction matters when crediting the source.

### Skills are sequential, subagents are parallel

The chapter's structural claim is that skills and subagents solve different problems. Skills run inside the main Claude Code session, share the parent's context window, and execute sequentially — you type a slash command, it runs, control returns to you, then you type the next one. Skills suit short, deterministic, single-context jobs. Subagents, launched from the parent via the Task tool, run in a genuinely independent session: fresh context, clean working memory, a fixed mandate. The parent stays focused on its own conversation; the subagent goes off and works in isolation. When it finishes, it returns a result, but the parent never sees the subagent's intermediate reasoning — only the final answer.

This distinction matters at scale. With 200 notes, the parent session can hold the relevant slice of the vault in context. With 2,000 notes, it cannot. A subagent can scan thousands of files under a focused mandate — find missing wikilinks, extract this week's wins, build a profile note from a pasted Slack thread — without the parent session ever loading those files into its own context. The subagent's report comes back as a summary, not a transcript. The rule of thumb the book gives: when you catch yourself typing a long, detailed prompt like "scan daily/ from the past week, find anything that sounds like a win, write a summary to people/me/wins.md," that prompt is a subagent waiting to be saved. Encode it once at `.claude/agents/<name>.md`, and the next twenty invocations become a single Task call.

### What a subagent is, concretely

Mechanically, a subagent is a markdown file at `.claude/agents/<name>.md` with YAML frontmatter on top and a system prompt body below. Two frontmatter fields are required: `name` (the identifier the parent uses via the Task tool) and `description` (what the parent reads to decide which subagent fits a job). Optional fields fine-tune behavior: `tools` restricts which tools the subagent can use (Read/Glob/Grep is read-only; add Edit/Write if it needs to write back), and `model` overrides the parent's model choice (`sonnet`, `opus`, `haiku`, or `inherit`). The minimal example given:

```yaml
---
name: code-reviewer
description: Reviews code for quality and best practices
tools: Read, Glob, Grep
model: sonnet
---
You are a code reviewer. When invoked, analyze the code and provide
specific, actionable feedback on quality, security, and best practices.
```

A handful of specifics trip up first-time authors. Subagents do not inherit skills from the parent — if a subagent needs a skill, it must be declared explicitly in the frontmatter via a `skills:` field. Subagents do not affect the parent's working directory; a `cd` inside a subagent does not persist back to the parent. Subagents load at session start, so a new agent file added mid-session needs either a session restart or an `/agents` reload to be picked up. Discovery is otherwise automatic: `claude agents` from the CLI lists every configured subagent, and the `/agents` slash command inside Claude Code opens a browsing/management UI. Both surfaces show project-scoped agents (in `.claude/agents/`) and user-scoped agents (in `~/.claude/agents/`). The three subagents in this chapter are all project-scoped, because they reference vault paths specific to this particular setup.

### Subagent 1 — brag-spotter: find your wins

`brag-spotter.md` scans the past week or two of `daily/` notes and surfaces things actually shipped, decisions that mattered, or moves worth remembering. Output goes to `people/me/wins.md` — a file meant to be read before performance-review prep, salary discussions, or on a Sunday when the past month has blurred together. Its frontmatter: `tools: Read, Glob, Grep, Write`, `model: sonnet`. The body defines a "win" as a shipped deliverable (code merged, a doc finalized, a deal closed, a hire made, a system stood up), a non-trivial decision that unblocked something else, praise received from a stakeholder, client, or colleague, or a skill applied successfully under pressure. Routine work — filing an expense report, attending a standup, replying to email — does not count; the bar given is "would I tell my manager this in a 1:1?" The steps: list `daily/` files from the past 14 days, read each one and extract matching lines, group findings by theme (shipped work, decisions, recognition), write the result as a markdown document with three H2 sections each containing a dated bulleted list, then reply with a one-line count. Critically, if the daily notes are sparse and fewer than three wins turn up, brag-spotter is instructed to say so honestly rather than invent wins to fill space. The book notes the file starts sparse on first run, becomes useful after two weeks, and after three months becomes "the one file you read before any conversation about your work." It's invoked from the parent with a prompt like "Run the brag-spotter subagent against the last two weeks of daily notes," and the parent's context stays clean while it scans and writes.

### Subagent 2 — slack-archaeologist: build a profile from a thread

`slack-archaeologist.md` takes a pasted Slack thread (or any multi-person conversational snippet) and extracts structured profile information into `people/<name>/profile.md` files for each person mentioned. Frontmatter: `tools: Read, Edit, Write, Glob`, `model: sonnet`. For each person it computes a slug (lowercase, hyphens, no special characters), checks whether `people/<slug>/profile.md` already exists (creating the folder and an empty template if not), then reads the existing profile and appends a new section dated today containing what the person said (paraphrased if long), any role/project/relationship signal, and any open ask made of or by them. It is explicitly told not to modify existing content — only append. If a name is ambiguous (the book's example: "Jamie" could be two different people in the vault), it is instructed not to guess, but to report the ambiguity and let the user disambiguate manually. It is also told not to invent details absent from the snippet; if someone is mentioned by first name only with no other context, their profile is left unchanged and the reply notes that no new information was added. The use case: a long Slack thread happens about a project, you copy it, paste it into the session, and invoke slack-archaeologist. It distributes the relevant pieces into the right profile files, dated, so that months later you can read backward and see what someone said about a decision and how your understanding of a colleague evolved over time. The book calls the append-only discipline "load-bearing" for exactly this reason.

### Subagent 3 — cross-linker: find the missing wikilinks

`cross-linker.md` scans vault notes for missing `[[wikilink]]` connections — places where a note mentions a topic, project, or person that has its own note elsewhere in the vault but isn't linked to it. Frontmatter: `tools: Read, Glob, Grep, Write`, `model: sonnet`. Scope: read all files in `projects/`, `daily/`, `people/`, and `_inbox/`, explicitly skipping `_archive/` since links there are "by definition not in the active workspace." For every pair of notes (A, B) where A mentions a noun or proper noun that is the title of B, and A doesn't already link to B, cross-linker proposes an addition. Proposals go to `_archive/cross-link-suggestions.md` as a markdown table with four columns: source file, target file, the quoted line in A where the link would go, and the suggested replacement text with the wikilink inserted. It is explicitly told never to modify source files directly — the user reviews the table and applies changes manually. It is also told to limit itself to high-confidence proposals and skip ambiguous nouns rather than guess, because "false positives are worse than missed links because the user will spend time reviewing them." The book describes cross-linker as "the maintenance engine of the vault": the first run on an unstructured vault often produces 50+ proposals, but after a few weeks of running it weekly, the list shrinks to a handful of new proposals per pass.

### Why dedicated subagents instead of doing it in the main session

The book is explicit that each of the three is picked because the job is too big for a skill (multi-file scanning, structured extraction, or table-building across potentially hundreds of files) and too repeatable to do by hand each time. Running these as subagents rather than inline prompts keeps the parent's context window clean regardless of how many files get scanned, enforces a narrow, explicit tool allowlist per job (brag-spotter writes only to `wins.md`; cross-linker writes only to the suggestions file; neither can touch arbitrary vault files), and lets multiple jobs run in parallel without interfering with each other.

### Subagents run in parallel

The most overlooked feature, per the book: subagents can be invoked together and run in parallel, each in its own context, its own tool allowlist, its own working memory — they do not see each other. The parent waits for all the results, then reads the summaries. The worked pattern for a "Friday wrap-up": run brag-spotter over the past week, in parallel run cross-linker over the same window, and while those run, the parent itself runs `/weekly-review`. Three artifacts come back in roughly the time it takes to do one. If the same three jobs ran sequentially as skills, the parent's context would grow by everything each one read; in parallel, the parent context stays clean and wall-clock time drops to whichever subagent took longest. A practical caveat: not every Claude Code release exposes a `background: true` frontmatter field — parallel behavior is actually controlled at the Task-tool invocation level by the parent, so to be sure two subagents launch concurrently, ask explicitly: "Run brag-spotter and cross-linker in parallel against the past 7 days."

### Built-in subagents worth knowing

Claude Code ships subagents that require no authoring. **Explore** is the read-only scanner, runs on Haiku for cost efficiency, and gets a focused mandate to find files, search code, or answer vault questions without polluting the parent's working set — useful for "let me grep for that across the whole vault" moments. **Plan** is the architect subagent, producing step-by-step plans for non-trivial tasks (e.g., "I need to set up a new project for the homepage rewrite, what's the right shape?") that can be refined before any file gets written. **general-purpose** is the catch-all for multi-step research that doesn't fit a specialized subagent. For the vault setup specifically, the book calls Explore the most useful of the three.

### A real Friday with three subagents (the choreography)

The book walks through a timed example: 3:50pm, Claude Code opens in the vault, SessionStart fires. 3:51pm, the user types a request to run brag-spotter and cross-linker in parallel over the past 7 days while kicking off `/weekly-review`. Both subagents start scanning in their own contexts; the parent runs the weekly review itself. By 3:54pm all three are done: the weekly review is written to `_archive/weekly-reviews/<date>.md`, brag-spotter found 3 wins added to `people/me/wins.md`, and cross-linker proposed 5 high-confidence and 2 medium-confidence links. From 3:54 to 4:05pm, the user reads the three artifacts, catches a forgotten task, is reminded to mention a pricing decision in next week's 1:1, applies one cross-link suggestion and ignores another. At 4:05pm the Stop hook fires on session close and the Session Closing rules append two new decisions to the day's daily note. Total: fifteen minutes, three subagents, one skill, two hooks, doing in fifteen minutes what the book says would otherwise take forty-five by hand.

### Common mistakes with subagents

Four patterns the book flags. **Subagent does the same job as a hook** — symptom: a `vault-activity-logger` subagent duplicates what PostToolUse already does; fix: delete the subagent and trust the hook, since hooks fire automatically and cheaply while subagents burn a context window on demand. **Subagent prompt is too vague** — symptom: a general-helper subagent meant to "help with vault tasks" produces wishy-washy output requiring constant clarification; fix: give it a single, specific output contract ("find missing links" is a job; "help with vault" is not — if you can't write the output format in one sentence, it isn't ready to ship). **Subagent reads too much** — symptom: it rescans the entire vault every run even when only the past week matters, making it slow and expensive; fix: bound the scope in the prompt with a default window (e.g., past 30 days) that the parent prompt can override. **Subagent writes to files the parent didn't expect** — symptom: it silently creates or modifies files the user didn't know about; fix: an explicit `tools` allowlist in frontmatter, never broader write permission than the job needs — brag-spotter writes only to `people/me/wins.md`, cross-linker writes only to `_archive/cross-link-suggestions.md`. The general principle: the more specific a subagent's job, the better the subagent; vague subagents fail invisibly, specific ones either succeed or fail loudly, and both are easier to debug.

### The Cowork question, answered

A real question from r/ClaudeCowork asked whether there should be a Claude Cowork skill for creating plugins. The book's answer: no. Plugin creation is multi-file, multi-step, and design-iterating — output includes a directory of code, a manifest, configuration, possibly a README and tests, and the workflow involves making design choices and refining structure across multiple turns. None of that fits a one-shot skill prompt. A `plugin-scaffolder.md` subagent, by contrast, gets its own context window for the long workflow, tools to write files (Edit, Write), and produces a structured directory output — the parent asks via Task, the subagent scaffolds in isolation, and returns a one-line summary plus a path. The same logic generalizes to any long-form task: a contract analyzer reading a multi-page PDF and writing a structured summary, a research-deep-dive reading twenty notes and writing a synthesis, a code-review subagent reading a diff and writing a review document. None of these are skills; all are subagents. The dividing line is whether the work fits in one prompt's worth of context management.

### How to spec the next subagent

The book's rule: if a job runs more than once a month, takes more than ten minutes by hand, and benefits from a fresh context, write a subagent; if any of those three conditions is false, leave it as a skill or a manual prompt. A template is given with six placeholders (name, description, tools, role, purpose, numbered steps, output path/format, honesty closer) plus an explicit "do not invent" and "ask the parent to disambiguate" closing instruction. The verb-noun naming pattern (brag-spotter, slack-archaeologist, cross-linker, and three more that exist in the `obsidian-mind` repo but aren't covered in this chapter — vault-migrator, review-fact-checker) makes a subagent's role obvious from its file name alone, which matters when `.claude/agents/` has six or more files in it months later. The book also lists subagents other readers have written in the wild: **meeting-prepper** (given a pasted calendar invite, reads relevant people/project notes and writes a one-page brief), **inbox-zero** (every Friday, scans `_inbox/` and proposes archival for anything older than 90 days), **git-puller** (for git-backed vaults, pulls from remote and surfaces conflicts needing manual resolution), **email-triage** (given an exported Gmail digest, routes action items to the right project's README), and **research-synthesizer** (given a list of vault notes, reads each and writes a synthesis to a new file). Each took under thirty minutes to write after the third time of doing the work by hand, and the thirty minutes "pays back the first time the subagent saves the forty-five."

### Loading and discovery (practical notes)

Three practical notes close the chapter. First, subagents load at session start; a new file mid-session isn't visible until a restart or `/agents` reload, and `claude agents` from the CLI is the quickest way to verify a new subagent registered. Second, subagents do not share working-directory state with the parent — if a subagent prompt assumes it's running from the vault root and uses relative paths, that assumption can silently break if the parent's directory differs when the subagent launches; the fix is absolute paths in subagent prompts, or a `cd` to the expected location at the start of the prompt. Third, subagents inherit the parent's permissions with extra restrictions, but not skills — if a subagent needs a skill the parent has loaded, it must be declared via `skills:` in frontmatter, and the book calls this "one of the most common silent failures for new subagent authors": the parent works fine, the subagent runs but lacks the tool it expected, and the result is a confusing partial output.

### The build step given in the chapter

The chapter's hands-on instructions: create `.claude/agents/` in the vault root (`mkdir -p .claude/agents`); create the three files using the templates (adjusting body text for vault paths that differ from the defaults); reload via `/agents` inside Claude Code (restart the session if the three don't appear); verify via `claude agents` from the CLI; run brag-spotter via the Task tool against the last two weeks of daily notes; run cross-linker via the Task tool. The checkpoint given: brag-spotter should produce `people/me/wins.md` with at least three wins from the past two weeks (or, if the vault is small, fewer wins with the subagent's own honest explanation); cross-linker should propose at least five missing links between existing notes (or fewer with a count explanation for a small vault); slack-archaeologist needs an actual pasted Slack thread to test, verifying it correctly creates or updates `people/<name>/profile.md` files. The deliverable: three subagent definition files in `.claude/agents/`, plus the artifacts they produce on first run.

## Core concepts (quick-scan version)

| Subagent | Purpose | When invoked | Tools / scope |
|---|---|---|---|
| **brag-spotter** | Scan past 14 days of `daily/` notes, extract shipped work, decisions, and praise into a brag document | Before performance reviews, salary talks, or weekly wrap-up | `Read, Glob, Grep, Write`; writes only to `people/me/wins.md`; model `sonnet` |
| **slack-archaeologist** | Extract structured profile info from a pasted Slack thread into per-person profile files, append-only | Right after a significant Slack thread or multi-person conversation | `Read, Edit, Write, Glob`; writes/appends only to `people/<name>/profile.md`; model `sonnet` |
| **cross-linker** | Scan `projects/`, `daily/`, `people/`, `_inbox/` for missing `[[wikilinks]]` and propose additions in a table | Weekly, as vault maintenance | `Read, Glob, Grep, Write`; writes only to `_archive/cross-link-suggestions.md`, never touches source files; model `sonnet` |
| **Explore** (built-in) | Read-only scan/search across code or vault | Whenever you'd otherwise manually grep the whole vault | Runs on Haiku; read-only |
| **Plan** (built-in) | Produce a step-by-step plan for a non-trivial task | Before starting a multi-step project or rewrite | Architect role; produces a refinable plan document |
| **general-purpose** (built-in) | Catch-all multi-step research that doesn't fit a specialized subagent | Ad hoc research you don't want cluttering parent context | Broad, unspecialized |

Other named concepts from the chapter: the `obsidian-mind` repo (`github.com/breferrari/obsidian-mind`, MIT-licensed, ~2,000 stars), the required frontmatter fields `name`/`description`, optional fields `tools`/`model`/`skills`, the `/agents` UI and `claude agents` CLI command, the subagent spec rule ("more than once a month, more than ten minutes by hand, benefits from a fresh context"), the four common mistakes (duplicate-of-hook, vague prompt, over-broad reads, over-broad writes), and five community-built subagents (meeting-prepper, inbox-zero, git-puller, email-triage, research-synthesizer).

## Explain it simply (the Feynman test)

Picture yourself running a small office. You could do every task yourself: read all the mail, file it, update everyone's contact cards, and double-check cross-references in your filing cabinet. Or you could hire three specialist assistants, each given one very clear job description taped above their desk. One assistant only reads your daily journal and writes down the good stuff you did, so you remember it at review time. Another assistant only reads chat transcripts you hand them and quietly updates each coworker's file card with new facts, never erasing what's already there. A third assistant only checks whether your filing cabinet's folders reference each other correctly, and writes you a note suggesting fixes instead of touching the files itself.

The key is that each assistant works in their own room, with their own desk, and you never see them sorting through papers — you only get their final one-page memo. That means your own desk (your "context window," the stuff you're actively thinking about) never gets buried in their intermediate mess. And because each assistant has a narrow job description, you can trust them: the brag-spotter assistant literally cannot touch your filing cabinet, because nobody gave them a key to it. That narrow mandate is the entire trick — not cleverness, just a clear written job description plus a locked set of keys.

## First-principles breakdown

The chapter's central claim is that delegating recurring, scoped work to specialized subagents beats doing everything in the main session, for three separable reasons: context isolation, tool-scope restriction, and division of labor.

**Context isolation** is the most empirically grounded claim: a subagent's context window is physically separate from the parent's, so scanning a thousand files in a subagent cannot bloat the parent's working memory — only the subagent's final summary crosses back. This is a structural property of how Claude Code's Task tool works, not an anecdote.

**Tool-scope restriction** is also structural: the `tools:` frontmatter field is an enforced allowlist, not a convention, so a subagent genuinely cannot write outside its declared scope. The claim that "narrower write scope is easier to trust" is a reasonable inference from this mechanism, though the specific trust level any reader should feel is subjective.

**Division of labor and parallelism** is where the chapter leans more anecdotal: the Friday-afternoon walkthrough (15 minutes, three subagents, one skill, two hooks, replacing a claimed 45 minutes of manual work) is a single illustrative example from one author's workflow, not a benchmark. The "90%+ performance gain at 15x the token cost" pattern reported elsewhere in the subagent ecosystem (see Deeper commentary below) suggests the real trade is speed and context cleanliness versus token cost, not a free lunch.

Boundary conditions: a subagent is overkill for anything that runs less than monthly, takes under ten minutes by hand, or doesn't need a fresh context — the book's own three-part test. It's also overkill when steps have hard dependencies on each other (sequential chaining, not parallel dispatch, is needed then), and risky when subagents are given broad write permissions without the narrow-scope discipline this chapter insists on.

## Visual representation

The chapter includes a real embedded figure on PDF page 99, titled "Three subagents. One Friday afternoon." It diagrams the parent Claude Code session launching brag-spotter, slack-archaeologist, and cross-linker in parallel, each scanning its own inputs (`daily/*.md`, a pasted Slack thread, and a `projects/` pair respectively) and writing to its own output file, across a 15-minute window (3:51pm to 4:05pm). It has been extracted and saved to the vault:

![[Ch8-Figure-1-three-subagents-friday-afternoon.png]]

Recreated as a Mermaid diagram of the delegation flow described in the chapter:

```mermaid
flowchart LR
    P["Parent Claude Code session<br/>(main context, orchestrates via Task tool)"]

    P -->|"Task: scan daily/ for wins"| B["brag-spotter<br/>isolated context"]
    P -->|"Task: extract profile from pasted thread"| S["slack-archaeologist<br/>isolated context"]
    P -->|"Task: find missing wikilinks"| C["cross-linker<br/>isolated context"]

    B -->|"writes"| W["people/me/wins.md"]
    S -->|"appends"| Pf["people/&lt;name&gt;/profile.md"]
    C -->|"writes"| L["_archive/cross-link-suggestions.md"]

    B -.->|"one-line summary"| P
    S -.->|"list of people updated"| P
    C -.->|"proposal count"| P

    style P fill:#2d2d2d,color:#fff
    style B fill:#c0442f,color:#fff
    style S fill:#2f5fa8,color:#fff
    style C fill:#5a3e85,color:#fff
```

## Worked example — built directly in your vault

Three real subagent definition files were created in this vault at `Examples/Ch8-Subagents/`, reproducing the chapter's configs verbatim:

- **`Examples/Ch8-Subagents/brag-spotter.md`** — frontmatter `name: brag-spotter`, `tools: Read, Glob, Grep, Write`, `model: sonnet`. Scans `daily/` for the past 14 days, extracts wins matching the chapter's four patterns, and writes a three-section dated markdown document to `people/me/wins.md`.
- **`Examples/Ch8-Subagents/slack-archaeologist.md`** — frontmatter `name: slack-archaeologist`, `tools: Read, Edit, Write, Glob`, `model: sonnet`. Takes a pasted Slack thread, slugs each named person, and appends a dated section to `people/<slug>/profile.md` for each, never overwriting existing content, and flagging ambiguous names instead of guessing.
- **`Examples/Ch8-Subagents/cross-linker.md`** — frontmatter `name: cross-linker`, `tools: Read, Glob, Grep, Write`, `model: sonnet`. Scans `projects/`, `daily/`, `people/`, and `_inbox/` (skipping `_archive/`) for nouns in one note that match another note's title without an existing wikilink, and writes a markdown table of high-confidence proposals to `_archive/cross-link-suggestions.md` without ever touching source files.

These are genuine, usable Claude Code subagent files — copying the `Ch8-Subagents/` folder into `.claude/agents/` at a vault root and reloading with `/agents` would register all three exactly as described in the chapter.

## Real-world implementation guide

1. From your vault root, create the subagent directory: `mkdir -p .claude/agents`.
2. Copy the three files from `Examples/Ch8-Subagents/` in this vault into `.claude/agents/`: `brag-spotter.md`, `slack-archaeologist.md`, `cross-linker.md`.
3. Open each copied file and adjust any vault-specific paths (`daily/`, `people/`, `projects/`, `_inbox/`, `_archive/`) to match your own vault's folder names if they differ from the defaults.
4. Reload the agents: inside Claude Code, run `/agents` to open the agent UI and confirm all three appear under project-scoped agents. If they don't, restart your Claude Code session.
5. Verify from the command line with `claude agents` — the same three names should be listed.
6. Test brag-spotter: from the parent session, ask "Run the brag-spotter subagent against the last two weeks of daily notes." Confirm `people/me/wins.md` is created with at least three dated wins (or an honest note that the vault is too sparse).
7. Test cross-linker: ask "Run the cross-linker subagent." Confirm `_archive/cross-link-suggestions.md` is created with a proposal table.
8. Test slack-archaeologist: paste any real or sample multi-person conversational snippet and invoke it. Confirm it creates or appends to the correct `people/<name>/profile.md` files, and correctly flags any ambiguous names instead of guessing.
9. Try the parallel pattern once both brag-spotter and cross-linker are verified: "Run brag-spotter and cross-linker in parallel against the past 7 days." Confirm both artifacts land close together in wall-clock time.

Checklist:
- [ ] `.claude/agents/` exists with all three files
- [ ] `/agents` and `claude agents` both list brag-spotter, slack-archaeologist, cross-linker
- [ ] brag-spotter produces a real `people/me/wins.md` with dated entries
- [ ] cross-linker produces a real proposal table in `_archive/cross-link-suggestions.md`
- [ ] slack-archaeologist correctly appends to (not overwrites) a profile file
- [ ] Parallel invocation of two subagents has been tried at least once

## What the source doesn't tell you — community perspective (web research, 2026)

Anthropic's own Claude Code subagent documentation (confirmed via web search of `code.claude.com/docs/en/sub-agents`) matches the chapter's format closely: subagents are markdown files with YAML frontmatter in `.claude/agents/` (project) or `~/.claude/agents/` (user), with `name` and `description` as the only required fields, and `tools`, `model`, `skills`, `disallowedTools`, `permissionMode`, `maxTurns`, `mcpServers`, `memory`, and `background` as documented optional fields. One nuance the chapter doesn't mention: model resolution follows a priority order (per-invocation override, then the subagent's own `model` field, then a `CLAUDE_CODE_SUBAGENT_MODEL` environment variable, then the parent's model), and unknown or misspelled frontmatter keys are silently ignored rather than erroring — so a typo like `max_turns` instead of `maxTurns` fails quietly.

The `obsidian-mind` repo itself (confirmed via GitHub search) is real, by developer Brenno Ferrari, and as of this research reports more subagents than the chapter covers — including `people-profiler`, `review-prep`, and a `context-loader` that checks a project's own index before falling back to grep. The book's "vault-migrator" and "review-fact-checker" references match subagent names visible in community write-ups of the repo.

Community-reported gotchas not in the chapter: parallel subagents are context-isolated from each other, meaning siblings cannot see what one another found mid-run — only the parent sees the final summaries. Cost is a real tax, not a free lunch: multiple sources report that parallel dispatch is not cheaper than sequential, since each subagent is a separate context window and therefore a separate cost; one widely cited report described roughly 160k subagent tokens for work estimated at 2-3k tokens in the main context, and a 2026 field guide described a coordinated agent fleet burning roughly 15x the tokens of a single chat in exchange for a 90%+ performance gain on wall-clock time. Dependency ordering is another reported limitation: if subtasks genuinely depend on each other's output, parallel dispatch breaks and sequential chaining is required instead. Output reliability is also reported as inconsistent: subagents sometimes add preamble, drop requested fields, or time out and return nothing, which argues for the chapter's own advice to keep subagent prompts narrow and specific.

## Deeper commentary — how this applies to your setup specifically

No specific user project or role was given for this research, so this section stays general, for a knowledge worker or builder using Claude Code day to day across a personal or small-team vault. The three subagents in this chapter are a strong starter set precisely because they map to universal recurring jobs: remembering your own work (brag-spotter), remembering what other people say (slack-archaeologist), and keeping the vault's internal links from rotting (cross-linker). Any reader can adopt all three unmodified except for path names.

Where this applies concretely: if your actual daily workflow doesn't produce a `daily/` folder with enough density, brag-spotter will stay sparse and its honesty instruction ("say so, don't invent wins") becomes the useful signal — a persistently empty wins file is itself diagnostic that your capture habit (see Chapter 7) isn't running. If your work rarely involves pasted Slack threads, slack-archaeologist may be the least useful of the three for you day to day, and it's a reasonable first candidate to skip or adapt into "paste email thread" instead of "paste Slack thread" — the mechanism (append-only, slug-based profile files) transfers directly regardless of the source medium. cross-linker is close to universally useful for any vault that's accumulating notes with repeated proper nouns (project names, people, recurring topics), and the weekly cadence suggested in the chapter is a reasonable default to start with before tuning frequency to your own note-creation rate.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways

- [ ] Create `.claude/agents/` in your vault root and install brag-spotter, slack-archaeologist, and cross-linker using the exact configs from this chapter.
- [ ] Verify all three show up via both `/agents` and `claude agents` before relying on them.
- [ ] Give each subagent a single, specific output contract — if you can't state the output format in one sentence, don't ship it yet.
- [ ] Keep each subagent's `tools:` allowlist as narrow as the job actually needs; never grant write access beyond its one target file or folder.
- [ ] Bound the read scope in the prompt (e.g., "past 14 days," "past 30 days") rather than letting a subagent rescan the whole vault every run.
- [ ] Before writing a new subagent, apply the three-part test: runs more than once a month, takes more than ten minutes by hand, benefits from a fresh context.
- [ ] Try invoking two subagents in parallel at least once to see the context-isolation and wall-clock benefit directly.

## Questions / things to decide for your own vault

- Does your `daily/` folder already have enough density for brag-spotter to be useful immediately, or do you need a few weeks of consistent `/daily` capture first (see Chapter 7)?
- Is Slack actually your primary multi-person conversation medium, or should slack-archaeologist be adapted for email, Discord, or meeting transcripts instead?
- What cadence should cross-linker run on for your note-creation rate — weekly as the book suggests, or less often if your vault grows slowly?
- Are you comfortable with the token cost of running multiple subagents in parallel regularly, given community reports of real multiplier costs versus sequential work?
- Which of the five "subagents in the wild" (meeting-prepper, inbox-zero, git-puller, email-triage, research-synthesizer) matches a recurring job you already do by hand?

## Practice
- Exercises: [[Chapter 8 - Exercises]] · Answers: [[Chapter 8 - Exercises - Answers]]
- Quiz: [[Chapter 8 - Quiz]] · Answers: [[Chapter 8 - Quiz - Answers]]
- First-principles assignments: [[Chapter 8 - First-Principles Assignments]] · Answers: [[Chapter 8 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch8` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video

[Claude Code Sub-Agents: Step-by-Step Beginner Tutorial](https://www.youtube.com/watch?v=MbKUeufUZIY) — a beginner-oriented walkthrough of creating and configuring `.claude/agents/` subagents, matching the chapter's own minimal-example format.

## Sources (external, beyond the original material)

- [Create custom subagents - Claude Code Docs](https://code.claude.com/docs/en/sub-agents)
- [GitHub - breferrari/obsidian-mind](https://github.com/breferrari/obsidian-mind)
- [Claude Code Subagents: How the Task Tool Actually Distributes Work (Medium)](https://medium.com/@neonmaxima/claude-code-subagents-how-the-task-tool-actually-distributes-work-e5fe19f48584)
- [Claude Code Parallel Agents & Workflows — MCP.Directory](https://mcp.directory/blog/claude-code-parallel-subagents-workflows-2026)
- [Claude Code Subagents Deep Dive: Parallel Research, Restricted Tools, Nested Tasks (2026) — claudemap.org](https://www.claudemap.org/en/guides/claude-code-subagents-deep-dive)
- [Claude Code Sub-Agents: Step-by-Step Beginner Tutorial (YouTube)](https://www.youtube.com/watch?v=MbKUeufUZIY)

## Footnotes

None verifiable beyond the Reddit threads and GitHub repo already named inline (u/YouWillConcur's comment on an ObsidianMD skeptic thread, u/gawein's r/ClaudeAI operating-manual post, and r/ClaudeCowork's plugin-creation question) — the book does not give direct URLs for these, so they are reported as described in the text rather than linked.

## Claude's pick — what I'd flag as most important

- The three-part subagent test (runs more than monthly, takes more than ten minutes by hand, benefits from a fresh context) is the single most reusable rule in the chapter — it prevents both over-engineering trivial prompts into subagents and under-engineering genuinely recurring jobs.
- The narrow `tools:` allowlist discipline (brag-spotter writes only to one file, cross-linker never touches source files) is what makes subagents trustworthy enough to run unsupervised — this is worth enforcing strictly even when it feels like extra setup time.
- The parallel-invocation pattern is real leverage, but community data suggests it isn't free — token cost scales with the number of parallel contexts, so it's a wall-clock-time trade, not a cost-saving one.

## Related
- Previous: [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]]
- Next: [[Chapter 9 - Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
