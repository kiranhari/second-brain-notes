---
title: "Chapter 12 — Ship the Next 30 Days"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 12
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 12 — Ship the Next 30 Days

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 12: "Ship the Next 30 Days." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> A four-week calendar (vault + CLAUDE.md, then hooks, then skills + subagents + semantic search, then one of three Week 4 extension paths) takes a reader from an empty vault to a self-sustaining system, followed by a direct answer on tool choice (terminal vs. Claudian), an honest read on three experimental memory tools, and a closing argument that the real change was never the folders, it was the assistant that can read them.

## Why this matters
Eleven chapters built individual pieces: the vault, CLAUDE.md, five hooks, five skills, three subagents, a role-specific weekly review, semantic search, and a diagnostic for when things break. This chapter is the only place in the book that sequences all of that into a calendar a reader can actually follow, with a stated order of operations (vault first, hooks only after the friction is felt, skills and subagents once the basics are proven, then one specialization path). Without this chapter, a reader finishing Chapter 11 has eleven separate capabilities and no instruction on what order to build them in or how long each piece should take. This chapter is also the book's exit interview: it answers the tool-choice question definitively, gives a non-hyped verdict on three memory tools that show up in online discussion, and closes the loop the book opened in Chapter 1 with the goldfish metaphor.

## Direct quotes from the source

> [!quote] On what the chapter delivers
> "This chapter is the launchpad. A 30-day calendar with one meaningful extension per week, a final answer to the tool-choice question, an honest read on the experimental memory tools you'll see mentioned online, and a curated short list of resources worth your attention. Then the closing line."

> [!quote] On why hooks come after, not before, the vault
> "If you finish the weekend and your vault works, do not jump straight to hooks. Use the vault for a week first. The hooks (Chapter 6) are the highest-impact addition AFTER you have a few days of feeling the friction of Claude not remembering things across sessions. The friction is what makes the hooks feel earned, not optional."

> [!quote] On picking the Week 4 extension
> "The path that's worth picking for most readers is path three, even though it's the smallest. Five extra skills compound into the daily flow more reliably than one big infrastructure project. Save paths one and two for after you've exhausted the skill-path returns."

> [!quote] On the "wrong answer" in the tool-choice debate
> "A third tool that promises to abstract Claude Code behind a polished GUI and cost a monthly subscription. There are several of those. None of them is necessary for the vault setup in this book. Most of them lock your context inside their service — the exact thing the vault was designed to avoid."

> [!quote] On the book's closing argument
> "You started this book with an AI that forgot everything. You're closing it with an AI that remembers what you wrote on Tuesday and surfaces it without being asked on Friday. That's not an upgrade. That's a different relationship with the tool you were already paying for."

## The chapter in full (so you never need to go back to the source)

### Framing: the launchpad
The chapter opens by naming exactly what it will deliver: a 30-day calendar with one meaningful extension per week, a final answer to the terminal-vs-Claudian tool-choice question, an honest read on experimental memory tools circulating online, a curated short list of resources, and the book's closing line. It assumes the reader has already shipped the vault, written CLAUDE.md, configured the five hooks, authored the five skills, configured the three subagents, set up a role-specific weekly review, added semantic search, and run the Chapter 11 diagnostic — in other words, this chapter is written for someone who has finished the book's hands-on chapters and is now asking "what do I build next?"

### The 30-Day Calendar
The four-week structure assumes a reader started the book on a Saturday and finished reading it the following weekend; readers should adjust dates if their own sequencing differs. The chapter's explicit instruction: read the whole calendar once end to end, then go back and execute it week by week.

**Week 1 — Vault + CLAUDE.md + hooks (the minimum viable system).** After this week the reader has something Claude can read on every session.
- Day 1 (Saturday): Chapters 2 and 4, two hours total. End state: the five-folder vault exists on disk and Claude Code is reading from it.
- Day 2 (Sunday): Chapter 5, two hours. End state: a fresh Claude session correctly answers "what folder do I drop a meeting note into?" without preamble.
- Days 3–7 (weekdays): use the vault, add nothing new. Notice what's painful and what isn't. Run `/daily` every morning even without it existing as a skill yet — manually create the daily note.
- Explicit sequencing warning: if the weekend went well, do not jump straight to hooks. Use the vault for a week first. Hooks (Chapter 6) are the highest-impact addition only after a few days of feeling the friction of Claude not remembering things across sessions — the friction is what makes the hooks feel earned rather than optional.
- If you only do one thing this week: open Claude Code from inside the vault every morning, to build the muscle memory of the new flow.
- **Week 1 deliverable:** a working vault + CLAUDE.md, used for one week, with at least 7 daily notes captured.

**Week 2 — Hooks (the second-biggest jump in value after Week 1).**
- Day 8 (Saturday): Chapter 6, configure all five hooks, three hours including testing. End state: a fresh session where SessionStart loads the active project before the reader types anything.
- Day 9 (Sunday): test the hooks against the actual Saturday work; fix anything that doesn't fire correctly. The three most common failures named: forgetting `chmod +x`, `jq` not being installed, and a relative path in `settings.json`.
- Days 10–14 (weekdays): use the vault with hooks running. The most observable change named: the reader stops typing context paragraphs at the start of new sessions.
- If you only do one thing this week: configure SessionStart correctly — the other four hooks compound, but SessionStart is the one that changes how every single session starts.
- **Week 2 deliverable:** five working hooks, plus a daily note auto-populated with vault-activity entries by PostToolUse.

**Week 3 — Skills + subagents + semantic search (the week the system goes from useful to specifically valuable).**
- Day 15 (Saturday morning): Chapter 7, author the five skills, two hours, test each one.
- Day 15 (Saturday afternoon): Chapter 8, configure the three subagents, two hours. Run brag-spotter over the past three weeks of daily notes (the reader should have 15 to 21 by this point).
- Day 16 (Sunday): Chapter 9, pick a role and author the role-specific weekly-review skill, one hour, and run it.
- Days 17–21 (weekdays): use the full system — `/daily` every morning, `/capture` throughout the day, and the role-specific weekly review every Friday at four.
- A branch condition: readers whose vault is already over 1,500 notes (true for some readers who arrived with an existing large vault) should do Chapter 10's semantic search this week instead of Week 4. Everyone else does it in Week 4 as scheduled.
- If you only do one thing this week: run cross-linker once on Friday afternoon and apply at least three of the suggested wikilinks — "you'll feel the vault graph tighten."
- **Week 3 deliverable:** five skills + three subagents + role-specific weekly review, all running; the first weekly review surfaces three insights the reader had already forgotten.

**Week 4 — Pick your extension.** The universal setup is in place; Week 4 is for picking one of three extension paths to specialize further (full paths detailed below). The chapter is explicit: don't try to do all three, pick one based on the friction shape noticed in Weeks 2 and 3.
- If you only do one thing this week: pick the extension that matches your real work and ship it.
- **Week 4 deliverable:** one of — a working Claudian plugin, a configured MCP server for vault retrieval, or five new role-specific skill files.

**After Week 4.** The system is now infrastructure. Run the Chapter 11 diagnostic on the first weekend of every month. Add a skill or subagent the third time the same shape of prompt gets typed by hand. Stop tweaking the schema and let it stabilize. The outputs that matter most going forward are the ones that surface what the reader forgot — brag-spotter wins, weekly-review open asks, cross-linker suggestions — and the instruction is simply: read them. By the end of Week 4, the reader has a vault that reads itself, writes back, surfaces forgotten work weekly, and answers concept queries in seconds; from there the system runs in the background of the reader's work life, with the Chapter 11 maintenance discipline keeping it that way.

### Tool Choice: Claudian vs. Terminal vs. Else
The chapter addresses a real Reddit post (cross-posted across multiple subreddits) titled "Best way to use Claude in Obsidian: Claudian vs terminal vs else?" as the book's closing tool-stack question, and gives a direct answer: there are two viable answers and one wrong one.
- **The terminal answer** (`claude` run inside the vault directory): the fit for a developer or technical knowledge worker who already lives in the CLI. Claude Code is the canonical interface and everything in the book was built around it.
- **The Claudian answer** (the Obsidian plugin): Claudian (`github.com/YishenTu/claudian`, around 9,200 stars, MIT-licensed) embeds Claude Code as a panel inside the Obsidian editor, so the reader never leaves Obsidian. This is the fit for the knowledge worker, PM, or non-developer who wants the AI to feel like part of the same window. Most of the book's setup ports cleanly because Claudian uses the same `.claude/` directory conventions — hooks, skills, and subagents work identically. A naming caution is given directly: there are at least two GitHub repos named "claudian" — YishenTu's is the original (~9,200 stars) referenced throughout this book; Boboegg/claudian is a fork; Enigmora/claudian is a different plugin with similar branding. Verify the URL before installing.
- **The wrong answer:** a third category of tool that promises to abstract Claude Code behind a polished GUI for a monthly subscription. None of those is necessary for this book's setup, and most lock context inside their own service — exactly what the vault was designed to avoid. The chapter's framing: if the workflow has held up across twelve chapters, there's no need to pay anyone monthly to do what the reader's own local files are already doing.
- Closing guidance: pick terminal or Claudian based on where the reader does their real work; both sit on top of the same `.claude/` directory, so switching later costs nothing.

### The Honest Read on Experimental Memory Tools
Prompted by a real r/ClaudeAI question asked seven days before writing ("Anyone ever used Claude with omegamax mem with obsidian integration here?" — also touched on briefly in Chapter 10), the chapter gives a closing, honest verdict on three real products that fit the shape of that question:
- **mem0** (`mem0ai/mem0`) — a long-term memory layer for AI assistants. Actively developed, real, and useful for conversation memory across sessions, but not yet production-grade for vault-scale Obsidian retrieval; it handles conversation context better than file-tree context. Worth watching for "remember what I said in chat across sessions," not the answer for "find the right note in my vault by concept."
- **MemPalace** (`MemPalace/mempalace`, around 49,700 stars, MIT-licensed) — a broader memory system configurable for vault retrieval but heavyweight. The star count is real and unusually high for the category, with genuine project momentum and an active community. Worth evaluating for readers who've outgrown obsidian-copilot and want one system handling both conversation memory and document retrieval.
- **brain-mcp** (`mordechaipotash/brain-mcp`, 43 stars, MIT-licensed) — a conversation-history search system that ingests Claude/ChatGPT/Cursor logs. Despite a name that might suggest otherwise, it is not a vault-retrieval tool. Useful for "what did I tell ChatGPT three months ago about X," not for "find the note in my vault about Y."
- **Composite read:** as of this book, none of the three is yet "production-grade for vault-scale Obsidian retrieval" the way obsidian-copilot already is. The space is moving and worth watching; the right tool for a tier-three vault may exist by the time a reader actually needs it, but tier two from Chapter 10 carries most readers indefinitely in the meantime.
- **A direct correction:** there is no product called "omegamax mem." If that name surfaces in a thread, it's probably a misremembered reference to mem0 or MemPalace — don't go looking for a tool that doesn't exist.

### Three Extension Paths for Week Four
All three paths are real and pay back; the instruction is to pick the one matching the reader's real work.
- **Path 1 — Plugin path.** Build a Claudian plugin specific to the reader's role: a freelancer's plugin surfacing scope-drift signals across active client folders, or a PM's plugin preparing the week's 1:1s from `people/` data. Build time: two to four days. Cost: time. Returns: a tool tailored to the reader's daily workflow that nobody else has. Best for: developers who want to extend the editor experience itself.
- **Path 2 — MCP path.** Stand up a custom MCP server for vault retrieval, using the qmd-and-MCP pattern sketched as Chapter 10's tier-three approach. Build time: one to two days for a working server. Cost: more code than the other two paths. Returns: vault retrieval as a Claude tool, available in any session. Best for: technical readers whose vaults have crossed the tier-two ceiling and who want a tier-three solution fully under their own control.
- **Path 3 — Skill path.** Author five more role-specific skills, building on the Chapter 7 foundation. Build time: one evening per skill. Cost: low. Returns: more friction-free workflows for the recurring shapes of work the reader does. Best for: anyone who wants compounding returns without building infrastructure.
- **The chapter's own recommendation:** path three is worth picking for most readers even though it is the smallest — five extra skills compound into the daily flow more reliably than one big infrastructure project. Save paths one and two for after the skill-path returns are exhausted.
- **Decision rule:** "I keep typing the same shape of prompt" → path 3. "I want the AI to do something the editor doesn't expose" → path 1. "I want Claude to query the vault as a tool mid-session" → path 2. Pick by friction, not by what sounds impressive.

### Common Questions in Week One
Three questions almost every reader asks in the first seven days, answered up front so a reader doesn't lose a Saturday to one of them:
1. **"Should I copy my entire existing vault into the new five-folder schema, or start fresh?"** Start fresh, with the migration worksheet from Chapter 2 driving which existing notes graduate into the new vault. The 90-day rule is the load-bearing answer: if a note hasn't been read in 90 days, it goes straight to `_archive/` without going through the worksheet; notes used in the last 30 days deserve the worksheet treatment. Don't bulk-import everything — a week will be lost to cleaning up routing, and a small working vault beats a big broken one.
2. **"My CLAUDE.md keeps drifting because I'm tweaking the active-projects section every day. Is this normal?"** Yes for the first month, no after that. The active-projects section changes most often; weekly updates are normal, daily updates mean the project list is too long and needs consolidating. Five active projects is a comfortable maximum for a knowledge worker, three is plenty for a focused IC. The other sections (folder schema, anti-patterns, decision-log pointer) should rarely change after the first week.
3. **"My hook scripts work in the terminal but not when Claude Code calls them. Why?"** Almost always one of three things: (1) the script isn't executable — run `chmod +x .claude/hooks/*.sh`; (2) `jq` isn't installed (the Chapter 6 scripts use it) — install via `brew install jq` (macOS), `apt install jq` (Debian/Ubuntu), or `winget install jqlang.jq` (Windows); (3) the hook handler uses a relative path that resolves differently from Claude Code's working directory than from the terminal — use `${CLAUDE_PROJECT_DIR:-.}` inside the script, since Claude Code exports `CLAUDE_PROJECT_DIR` as the launch directory. If none of those three explain it: run the handler manually with a sample stdin (the Chapter 6 BUILD STEP has the test command) to confirm the script itself works, then check `.claude/settings.json` for typos in the hook event name or matcher.

### When You Stall
Most readers stall at one of three points:
1. **The install hour overruns.** Forty minutes into Saturday, Claude Code is installed but Obsidian isn't opening the vault directory as expected, or the smoke test isn't returning. Recovery: stop trying to fix everything in one sitting. Get to "Claude Code can read one file in the vault" and stop for the day — the five-folder structure can wait until Sunday. The install hour is the only hour where scoping down to "just one thing works" is the right call.
2. **The second week feels like overhead.** Days 10–14: the hooks run, but the reader hasn't yet hit the moment where one of them catches something that would otherwise have been missed. Recovery: open today's daily note before lunch every day this week and look at the `## Vault Activity` section. The PostToolUse log builds up — even before Claude is using it for retrieval, the reader sees their own edit pattern. The retrieval payoff arrives in Week 3 when brag-spotter scans the accumulated logs and surfaces something specific.
3. **The role-specific weekly review feels generic.** The first run is sparse (only a few daily notes exist yet); the second run is better; the third run starts catching real things. Recovery: run it anyway — don't skip the first two runs because they feel weak. The skill is calibrating to the reader's work shape, and that calibration only happens by running it on real data.

**General recovery move for any other stall:** open `_inbox/` and write one note — five sentences about whatever is currently being worked on — and save it. Stalling is usually about not knowing where to start; capturing one note moves the cursor.

### BUILD STEP
Pick one of the three extension paths above and write a 30-day plan that lands the deliverable by the end of Week 4. The plan goes into `projects/vault-30day/README.md` so it can be read back at month's end to assess how it went.
1. Read the 30-day calendar once, end to end.
2. Block out four weekends (Saturday + Sunday) on the calendar for the four weeks.
3. Pick the Week 4 extension path now — Plugin, MCP, or More Skills — don't wait until Week 4 to decide. Write the choice into `projects/vault-30day/README.md` as the Week 4 deliverable.
4. Pre-fill `projects/vault-30day/README.md` with all four week deliverables: Week 1 — working vault + CLAUDE.md, used for one week; Week 2 — five working hooks + auto-populated daily note; Week 3 — five skills + three subagents + role-specific weekly review; Week 4 — the chosen extension path.
5. Set a calendar reminder for the Week 1 Saturday.
6. Save and close the file. Open Claude Code in the vault and ask: "What's the next action on my Week 1 plan?" Confirm the SessionStart hook (or a manual reading) surfaces the README content correctly.

**CHECKPOINT:** `projects/vault-30day/README.md` has all four week deliverables named, with one specific extension path picked for Week 4, and a new Claude Code session in the vault can summarize the plan back on the first prompt.

**DELIVERABLE:** a 30-day plan tied to the reader's real work, captured as a project inside the vault being built — the plan itself is the first artifact the vault holds about itself.

### The Short List Worth Saving
Five GitHub repositories worth bookmarking beyond ones already cited in earlier chapters: the Karpathy LLM Wiki gist (`gist.github.com/karpathy/442a6bf555914893e9891c11519de94f`), the `breferrari/obsidian-mind` vault repo, the `logancyang/obsidian-copilot` plugin, the `YishenTu/claudian` plugin, and the `MemPalace/mempalace` memory system. Each is open source and worth a half-hour of reading; the Karpathy gist is called the foundational reading, the others are working code demonstrating patterns from the book in slightly different ways.

Separate from those five — because it's the book's own rather than someone else's — the companion repository at `github.com/regardo911/claude-obsidian-second-brain` holds every artifact from the appendices as a file, organized by chapter. Its one command is the Chapter 11 diagnostic, pointed at a reader's own vault, and it runs on bash, `jq`, and Python with no key and no account.

Three YouTube channels worth subscribing to: **Nate Herk's channel** (his "Andrej Karpathy Just 10x'd Everyone's Claude Code" video pulled around 417,000 views, and his channel covers the broader Claude tooling space); **KJ Rainey's channel** (his "Build The ULTIMATE AI Second Brain" video pulled around 45,000 views); and **Cole Medin's channel** (his "Build Your Own AI Second Brain with Claude Code" video pulled around 55,000 views). All three creators cite Karpathy by name and ship working setups in their videos.

Two subreddits worth lurking in: **r/ClaudeAI** (the most active room for Claude Code discussion) and **r/ObsidianMD** (the Obsidian community, where vault-structure debates happen). Both have working search functions and both surface workflow questions a reader didn't know they had; reading them weekly for an hour is named as the cheapest way to stay current on this space.

### Closing: "Your AI Now Remembers Everything"
The chapter closes by returning to the book's opening image: twelve chapters ago, the reader opened the book with a goldfish — an AI costing twenty dollars a month that forgot what was decided yesterday, no vault, mornings that started by re-explaining the same five paragraphs re-explained the day before. The filing cabinet built since then is structurally the same shape as anyone else's filing cabinet: five folders, markdown files, plain text in plain directories. What changed is the assistant that can read every file in it — CLAUDE.md sets the policy, hooks fire on every lifecycle event, skills handle workflows run on purpose, subagents handle work too big for one prompt, semantic search finds what grep misses, and the weekly review surfaces what would otherwise be forgotten. The cabinet is mundane; the assistant who can read it is what changes the math. The book closes on the line that an AI that forgot everything has become one that remembers what was written on Tuesday and surfaces it unasked on Friday — not framed as an upgrade, but as a different relationship with the tool the reader was already paying for. The final instruction: the next session starts the way every session starts now — Claude reads the vault, knows what's being worked on, and doesn't ask what was decided yesterday. "Your AI now remembers everything. Use it."

## Core concepts (quick-scan version)

| Week / Day | Task | Goal |
|---|---|---|
| Day 1 (Sat) | Chapters 2 + 4 (2 hrs) | Five-folder vault on disk, Claude Code reading from it |
| Day 2 (Sun) | Chapter 5 (2 hrs) | Fresh session answers folder-routing questions without preamble |
| Days 3–7 | Use vault only, no new additions; manual `/daily` | Notice real friction before adding hooks |
| **Week 1 deliverable** | — | Working vault + CLAUDE.md, 7+ daily notes |
| Day 8 (Sat) | Chapter 6: configure 5 hooks (3 hrs) | SessionStart loads active project pre-prompt |
| Day 9 (Sun) | Test hooks against Saturday's work | Fix chmod/jq/path issues |
| Days 10–14 | Use vault with hooks | Stop typing context paragraphs at session start |
| **Week 2 deliverable** | — | 5 working hooks + auto-populated daily note (PostToolUse) |
| Day 15 AM (Sat) | Chapter 7: author 5 skills (2 hrs) | Each skill tested |
| Day 15 PM (Sat) | Chapter 8: configure 3 subagents (2 hrs) | brag-spotter run over 15–21 daily notes |
| Day 16 (Sun) | Chapter 9: role-specific weekly review (1 hr) | Review authored and run |
| Days 17–21 | Full system in daily use; Friday 4pm weekly review | Cross-linker run Friday, ≥3 links applied |
| **Week 3 deliverable** | — | 5 skills + 3 subagents + weekly review running; first review surfaces 3 forgotten insights |
| Week 4 | Pick ONE: Plugin / MCP / 5 more skills | Ship the chosen extension |
| **Week 4 deliverable** | — | Working Claudian plugin, OR configured MCP server, OR 5 new skill files |
| After Week 4 | Monthly diagnostic (first weekend); add skill/subagent on 3rd repeated prompt shape | System becomes background infrastructure |

## Explain it simply (the Feynman test)
Picture learning to drive a manual-transmission car. Week 1 is just sitting in the driveway getting the seat and mirrors right and starting the engine — you don't try to merge onto the highway on day one. Week 2 is practicing the clutch in an empty parking lot — annoying, a little boring, but it's what makes the highway possible later. Week 3 is driving around the neighborhood with someone next to you pointing out what the mirrors are actually for. Week 4 is picking one real trip to take on your own — a drive to one specific place that matters to you, not three trips at once. The book is telling you: don't try to merge onto the highway, work the clutch, and read the map all in the same afternoon. Do them in that order, because each one only makes sense once the one before it is boring.

## First-principles breakdown
The chapter's central claim is that a 30-day, one-capability-per-week sequence outperforms trying to configure the entire system (vault, hooks, skills, subagents, search) in a single weekend, because each later capability only becomes legible once the reader has personally felt the gap it fills.

Decomposed into ground truths: (1) a new habit needs a working trigger loop before it needs automation — the chapter's explicit instruction to use the bare vault for a week before adding hooks is a direct statement that felt friction, not a feature list, is what makes automation "earned, not optional." (2) Skills compound only once there is data for them to work on — brag-spotter and the weekly review are both explicitly run against 15–21 days of accumulated daily notes, so sequencing them in Week 3 rather than Week 1 is a data-availability constraint, not an arbitrary pacing choice. (3) One extension path beats three simultaneous ones — this matches general findings on simultaneous-habit-change success rates being far lower than single-habit-change success rates (a point this note's "community perspective" section below sources externally, since the book does not cite the underlying habit research itself).

What is empirically grounded versus anecdotal: the "felt friction makes automation feel earned" claim and the specific week-by-week sequencing are the author's own practical design choice, presented from direct build experience, not sourced to any cited study inside the chapter. The broader principle that incremental single-habit sequencing beats simultaneous multi-habit change does have independent, citable research support (see the community-perspective section), which lends outside credibility to the book's instinct even though the book itself doesn't cite it.

Rebuilt in plain language: build the thing that creates the problem (an unstructured vault) before building the thing that solves the problem (hooks, skills, automation), because the solution only makes sense in the shape of the problem it's cancelling out.

Boundary conditions: the 30-day timeline assumes two full weekend days per week of uninterrupted focus time, four weekends in a row, and a reader with no existing large vault (the chapter itself carves out an exception, moving semantic search earlier for anyone already past 1,500 notes). It does not fit a reader with irregular weekends, a reader onboarding a team rather than themselves, or a reader whose work involves compliance/security review cycles that can't be scoped to personal weekend time. The calendar is also explicitly adjustable by start day, not a fixed calendar date.

## Visual representation

![[Ch12-Figure-1-30-Day-Timeline.png]]

The image above is the chapter's own embedded figure (PDF page 149), titled "30 days from goldfish to working memory." It shows a Day 1–30 timeline split into four week-blocks, each with its own color, icon set, deliverable bullet, and "if you only do one thing" callout — matching Week 1 (vault + CLAUDE.md), Week 2 (hooks), Week 3 (skills + subagents + semantic search), and Week 4 (plugin / MCP / 5 more role skills) exactly as described in the chapter text, closing with "You did the work. Now ship the value." and "Your AI now remembers everything. Use it."

```mermaid
timeline
    title 30-Day Rollout: Goldfish to Working Memory
    section Week 1 — Vault + CLAUDE.md
        Day 1 (Sat) : Ch. 2 + 4, build 5-folder vault
        Day 2 (Sun) : Ch. 5, write CLAUDE.md
        Days 3-7 : Use vault only, no new additions
    section Week 2 — Hooks
        Day 8 (Sat) : Ch. 6, configure 5 hooks
        Day 9 (Sun) : Test hooks against Saturday's work
        Days 10-14 : Use vault with hooks running
    section Week 3 — Skills + Subagents + Search
        Day 15 (Sat) : Ch. 7 skills + Ch. 8 subagents
        Day 16 (Sun) : Ch. 9 role-specific weekly review
        Days 17-21 : Full system, Friday weekly review
    section Week 4 — Pick Your Extension
        Pick one : Plugin, MCP server, or 5 more skills
        Ship it : Week 4 deliverable complete
    section After Week 4
        Monthly : Run Ch. 11 diagnostic each 1st weekend
```

## Worked example — built directly in your vault
`../Examples/Ch12-30-Day-Plan.md` is a real, standalone checklist file that reproduces the chapter's entire 30-day calendar faithfully, day by day and week by week, with every task rendered as a Markdown checkbox (`- [ ]`) so the reader can check items off directly as they complete them, exactly as they would check off the actual `projects/vault-30day/README.md` the chapter's BUILD STEP instructs them to create. It mirrors the four week-deliverable statements verbatim, keeps the "if you only do one thing this week" callouts for each week, includes the three Week-4 extension-path options with their build-time and cost/returns summaries so the reader can pick one before Week 4 arrives, and ends with the chapter's own BUILD STEP, CHECKPOINT, and DELIVERABLE language. This file is meant to be copied (or adapted in place) into the reader's own vault at `projects/vault-30day/README.md`, which is the exact path the chapter's BUILD STEP specifies.

## Real-world implementation guide
Day 1 starts today, not on a hypothetical future Saturday. Here is how a reader actually begins, in order:
1. Block the four weekends on a real calendar right now, before reading further — Saturday + Sunday for four consecutive weeks. Pick the next available weekend as "Week 1, Day 1" regardless of which day of the actual week it falls on.
2. Decide the Week 4 extension path today rather than waiting three weeks: Plugin (extend the Claudian editor experience, 2–4 days), MCP (a custom retrieval server, 1–2 days), or Skills (five more role-specific skills, one evening each). Use the decision rule: "I keep typing the same shape of prompt" → skills; "I want the AI to do something the editor doesn't expose" → plugin; "I want Claude to query the vault as a tool mid-session" → MCP.
3. Create `projects/vault-30day/README.md` in the vault right now and pre-fill it with the four week deliverables plus the chosen Week 4 path, following the chapter's BUILD STEP exactly.
4. Set a calendar reminder for the Week 1 Saturday so the plan doesn't quietly slip.
5. Open Claude Code inside the vault and ask "What's the next action on my Week 1 plan?" to confirm the plan is readable back — this is the chapter's own CHECKPOINT.
6. On Day 1 itself, read Chapters 2 and 4 and build the five-folder vault; on Day 2, read Chapter 5 and write CLAUDE.md. Do not touch hooks yet, no matter how tempting — that's the chapter's explicit sequencing instruction.
7. Days 3–7: use the vault with nothing new added, and run `/daily` manually every morning even without the skill existing yet, just to notice the shape of the friction hooks will later remove.

Week 1 checklist:
- [ ] Both weekend days (and the following three) blocked on the calendar for four consecutive weeks
- [ ] Week 4 extension path chosen today, not postponed to Week 4
- [ ] `projects/vault-30day/README.md` created and pre-filled with all four week deliverables
- [ ] Calendar reminder set for Week 1, Day 1
- [ ] Five-folder vault built and CLAUDE.md written (Days 1–2)
- [ ] Vault used daily, Days 3–7, with a manually-created daily note each morning and nothing new configured

## What the source doesn't tell you — community perspective (web research, 2026)
The chapter's pacing instinct (one capability per week, don't automate before you feel the friction, pick one extension rather than three) lines up closely with published habit-formation research the book itself never cites:
- Peter Gollwitzer's implementation-intentions research, summarized in community write-ups, shows "if-then" plans ("if I open Claude Code, then I check SessionStart output") produce roughly 2–3x higher goal-completion rates than vague intentions, with some sources citing a 91% follow-through rate for specific when/where/how plans versus 35% for vague ones — directly relevant to why the chapter frames each week's single "if you only do one thing" instruction rather than a long list.
- Phillippa Lally's UCL research found average habit formation takes about 66 days (range 18–254 depending on complexity), not the popular "21 days" myth — which is a useful caveat for this chapter's 30-day window: the calendar is explicitly a foundation-building period, not a claim that the whole system will feel fully automatic by Day 30. Lally's research also supports a "never miss twice" rule — missing one day doesn't meaningfully hurt habit formation, missing two in a row is the actual danger point.
- A workplace-focused 2024 study in the *Journal of Occupational and Organizational Psychology* on implementation intentions found daily use increases both frequency and automaticity of a new workplace behavior, reinforcing the chapter's instinct that doing the same small action (opening Claude Code in the vault every morning) daily is more valuable early on than doing many different things occasionally.
- On simultaneous versus sequential change: community summaries of behavior-change research report that focusing on a single habit change yields a much higher success rate than attempting three at once — directly supporting the chapter's "pick one Week 4 extension path, not all three" instruction.

On the community's own "ship an AI second brain" discourse: a 2026 wave of independent write-ups (Substack posts from writers building "second brain" setups with Claude Code and Obsidian, a GitHub project called `eugeniughelbur/obsidian-second-brain`, and Cole Medin's own `coleam00/second-brain-starter` repo and PRD-generation skill) shows the same underlying idea — markdown vault + hooks + skills, no vector database required for the basic tier — circulating well beyond this one book, with Cole Medin's own video explicitly recommending a phased implementation plan "tailored to your specific use case" rather than a one-shot build, echoing this chapter's phased calendar almost exactly.

## Deeper commentary — how this applies to your setup specifically
No specific user project or role was given for this note, so this section stays general, aimed at a generic knowledge worker or independent builder who already uses Claude Code day to day. For that reader, the most load-bearing instruction in this chapter is the one easiest to skip: the deliberate one-week delay before touching hooks. The temptation after finishing Chapter 6 is to configure every hook immediately because the chapter already explained how; the chapter is explicit that doing so robs the reader of the exact friction that makes SessionStart feel like a genuine improvement rather than one more configuration step. A generic builder following this calendar should resist "reading ahead and building ahead" even when the chapters are all sitting right there, because the sequencing, not just the content, is the thing being taught. The Week 4 decision rule (pick by friction, not by what sounds impressive) is also worth taking literally: a builder tempted toward the MCP path because it sounds more "technical" should check it against the actual friction logged in their own Week 2–3 daily notes before committing two days of build time to it.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Build the vault and CLAUDE.md in Week 1 only — resist adding hooks, skills, or subagents until the stated week
- [ ] Use the bare vault for a full week before configuring hooks, so the friction makes SessionStart feel earned
- [ ] Configure SessionStart first among the five hooks if time runs short in Week 2 — it changes every session's start
- [ ] Run brag-spotter and the role-specific weekly review only once 15+ daily notes exist, per the chapter's own Week 3 timing
- [ ] Pick exactly one Week 4 extension path using the friction-based decision rule, not the one that "sounds impressive"
- [ ] Create `projects/vault-30day/README.md` today as the BUILD STEP specifies, with all four week deliverables pre-filled
- [ ] Run the Chapter 11 diagnostic on the first weekend of every month once Week 4 is complete

## Questions / things to decide for your own vault
- Does a strict four-consecutive-weekend assumption actually fit your calendar, or do you need to stretch this to six or eight weeks while keeping the same one-capability-per-stage order?
- Which of the three Week 4 paths does your own Week 2–3 friction actually point to, versus which one you're tempted to pick because it sounds more impressive to build?
- If your vault already exceeds 1,500 notes, have you actually moved semantic search into Week 3 as the chapter instructs, or is it still sitting in the Week 4 slot by default?
- Are you willing to genuinely stop tweaking the CLAUDE.md schema after Week 4, as the chapter recommends, or does your own working style need an ongoing "schema review" cadence the book doesn't account for?

## Practice
- Exercises: [[Chapter 12 - Exercises]] · Answers: [[Chapter 12 - Exercises - Answers]]
- Quiz: [[Chapter 12 - Quiz]] · Answers: [[Chapter 12 - Quiz - Answers]]
- First-principles assignments: [[Chapter 12 - First-Principles Assignments]] · Answers: [[Chapter 12 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch12` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
"Full Guide - Build Your Own AI Second Brain with Claude Code" by Cole Medin (YouTube, `youtube.com/watch?v=1FiER-40zng`) — this matches the chapter's own citation of "Cole Medin's channel... the Build Your Own AI Second Brain with Claude Code video." Verified via web search: the video covers a markdown-vault + hooks + skills architecture (no vector database for the basic tier) and a phased-implementation-plan approach that closely parallels this chapter's own week-by-week calendar.

## Sources (external, beyond the original material)
- [Promoting new habits at work through implementation intentions (Journal of Occupational and Organizational Psychology, 2024)](https://bpspsychub.onlinelibrary.wiley.com/doi/10.1111/joop.12540)
- [Instant habits versus flexible tenacity: Do implementation intentions accelerate habit formation? (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10585941/)
- [Reinforcing implementation intentions with imagery increases physical activity habit strength and behaviour (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11920387/)
- [How to Build Better Habits in 30 Days (Backed by Psychology)](https://www.newtraderu.com/2025/04/11/how-to-build-better-habits-in-30-days-backed-by-psychology/)
- [GitHub - eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain)
- [GitHub - coleam00/second-brain-starter](https://github.com/coleam00/second-brain-starter)
- [Full Guide - Build Your Own AI Second Brain with Claude Code (YouTube)](https://www.youtube.com/watch?v=1FiER-40zng)

## Footnotes
None verifiable beyond the two Reddit threads (r/ClaudeAI and the cross-posted "Claudian vs terminal vs else?" thread) the chapter quotes directly in the body text above; the book does not include numbered footnotes or a bibliography for this chapter.

## Claude's pick — what I'd flag as most important
- The one-week delay before touching hooks is the chapter's single most counterintuitive and most important instruction — it inverts the natural instinct to configure everything the moment it's been explained, and it is backed up by real habit-formation research the book itself doesn't cite.
- The "pick one Week 4 path, not all three" instruction, paired with the plain friction-based decision rule, is the most reusable piece of advice in the chapter beyond this specific book's setup — it generalizes to almost any "what do I build next" decision.
- The closing section is doing real work, not just sentiment: it explicitly reframes the entire book as a relationship change with an existing paid tool rather than an upgrade, which matters for whether a reader treats Week 4-and-beyond as "done" or as an ongoing practice.

## Related
- Previous: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
- Next: [[Appendix A - The Copy-Paste Artifacts Pack]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
