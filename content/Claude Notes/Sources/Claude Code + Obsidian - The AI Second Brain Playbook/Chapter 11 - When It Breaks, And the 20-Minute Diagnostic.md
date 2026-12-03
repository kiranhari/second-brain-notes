---
title: "Chapter 11 — When It Breaks, And the 20-Minute Diagnostic"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 11
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 11 — When It Breaks, And the 20-Minute Diagnostic

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 11: "When It Breaks, And the 20-Minute Diagnostic." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> A mature vault does not break from bad architecture; it decays from four specific wear-and-tear modes (dead links, schema drift, privacy ambiguity, abandonment), and a 20-minute, five-question diagnostic run monthly catches all four before they kill the system.

## Why this matters
Chapters 4 through 10 built the vault: folders, CLAUDE.md, hooks, skills, subagents. That work is, in the chapter's own words, "a Saturday's work." This chapter addresses what happens after the Saturday: week twelve, month six, the point where most vaults quietly stop working and nobody notices until the system has already been abandoned. It explicitly separates itself from earlier failure modes (CLAUDE.md drift in Chapter 5, context blowout in Chapter 6, the skeptic-reset and $600-DIY trap in Chapter 1), which are setup-time problems. This chapter is only about failure modes that emerge from months of actual use. For a reader who has made it this far in the book, this is the chapter that determines whether the investment survives past the novelty period.

## Direct quotes from the source

> [!quote] On the real cost center
> "The build is not the hard part. The maintenance is the hard part."

> [!quote] On dead links (u/houska1, 150-upvote ObsidianMD thread)
> "I still get dead links I have to script to fix… use yet more Claude credits to get AI to fix its own mess."

> [!quote] On schema decay
> "The schema you set up in Chapter 4 is not the schema you have in month four. New folders crept in. Notes ended up in two different folders depending on when you wrote them... The vault still works, but its structure has slowly drifted from the contract you wrote down."

> [!quote] On privacy (u/ubermonkey, 150-upvote ObsidianMD thread)
> "Anthropic is installing shit on your computer you neither want nor need."

> [!quote] On the precise privacy answer
> "The vault is local. The session traffic isn't. Decide accordingly."

> [!quote] On abandonment (@sharbel, on X)
> "Most people either abandon the vault or pay $20 a month for a tool that summarizes it badly."

> [!quote] On the week-two payoff
> "That moment is the vault becoming load-bearing. Without it, the vault stays optional, and optional things get abandoned."

## The chapter in full (so you never need to go back to the source)

### Framing: the maintenance reality
The chapter opens with a YouTuber, Jonathan McLemore, describing on a video with tens of thousands of views the maintenance burden of a "full considerate garden" as one of the things that kills the Obsidian approach for owners. The author agrees: a vault that works perfectly in week one breaks in different ways at week twelve and at month six. The chapter names four mature-vault failure modes: dead-link accumulation, schema decay, privacy concerns, and abandonment. None are architecture problems; all are wear-and-tear problems. The chapter explicitly scopes out setup-time problems covered elsewhere (CLAUDE.md drift from Chapter 5, context blowout from Chapter 6, the skeptic-reset and $600-DIY trap from Chapter 1) — this chapter is only about what emerges from running the vault for months.

### Failure Mode One: Dead-Link Accumulation
A user, u/houska1, posted on a 150-upvote ObsidianMD thread about the frustration of scripting fixes for dead links, then burning more Claude credits to have the AI fix its own mess. The mechanism: you rename a note because the original title was wrong; other notes still link to the old name; those links go dead; you don't notice until you click one.

The chapter gives a real number: after three months of normal use, a vault has somewhere between fifteen and fifty dead links unless actively maintained. The number matters less than the trajectory — left alone, it grows linearly with time. The cumulative damage: the wikilink graph stops being reliable to follow, graph view becomes a "dotted-line mess," and you stop trusting backlinks because half of them are stale. This destroys one of the vault's cleanest features.

The two-part fix:
- **Part one:** a weekly cross-linker subagent run (the subagent from Chapter 8) that finds new missing links every week. Run it as part of the Friday weekly review and apply the high-confidence proposals.
- **Part two:** a one-script dead-link checker — the link-check script from Appendix B3. It greps every `[[wikilink]]` pattern and lists ones whose target file no longer exists. Save it once, run it monthly, fix what it finds. Cost is zero after the first session that wrote it. `markdown-link-check` from npm is named as a published alternative if you prefer not to write your own.

The stated principle: u/houska1's pain comes from re-asking Claude to script the same fix every time. The fix is to script it once with Claude, save the script, and run the script — treating scripts the same way you treat skills, encoding the heuristic once instead of re-typing it.

### Failure Mode Two: Schema Decay
This is the failure mode Jonathan McLemore was naming with his "considerate garden" complaint. By month four, new folders have crept in, notes land in different folders depending on when they were written, and the `projects/` folder accumulates dormant subdirectories that should have been archived two months earlier. The vault still works, but its structure has drifted from the contract set up in Chapter 4.

The chapter states schema decay is "not avoidable; it's manageable," and prescribes a **quarterly schema review**: sixty minutes every three months, calendared as an invite to yourself. The review has five concrete steps:
1. **Walk `projects/`.** For each subdirectory, decide active or archive. "Active" means touched within the last two weeks. If not touched in two weeks, move the whole subfolder to `_archive/projects/<name>/`. The active list should fit on a screen.
2. **Walk `_inbox/`.** Anything older than seven days still sitting there is drift — route it to its real folder or move it to `_archive/inbox/<year-month>/`. The inbox is supposed to drain.
3. **Audit `people/`.** Anyone not interacted with or thought about in 90 days gets moved to `_archive/people/`. Context is preserved if they reappear; they just stop cluttering the active list.
4. **Audit `CLAUDE.md`.** If it hasn't been touched in more than three months, the Active Projects section is probably wrong, and so is some part of the schema. Update it in the same session.
5. **Run the dead-link checker** from Failure Mode One, to catch dead links accumulated since the last quarter.

The whole pass takes about an hour. The chapter suggests saving it as a recurring skill, `.claude/commands/schema-review.md`, that walks through the five steps interactively — the skill doesn't make the active-vs-archive decisions for you, it just walks you through the order so you don't skip steps. The underlying pattern across all four moves: **archive aggressively**. Anything that can move to `_archive/` without losing information should be archived — the active workspace should reflect what you're actually doing now, not the cumulative history of everything you've ever started.

### Failure Mode Three: Privacy and Trust
A user, u/ubermonkey, on the same 150-upvote ObsidianMD thread, raised a hostile-phrased but valid concern about Anthropic "installing" things on a user's computer they neither want nor need. The chapter treats the underlying concern as legitimate and gives a precise, two-part answer by separating two questions that get conflated:

1. **Where do vault files live?** On the local filesystem, as plain markdown. They never leave the machine unless pushed somewhere (git remote, cloud sync, export). The vault folder is local in the strict sense — the hard drive holds the only copy, and no Anthropic process sends those files anywhere on its own.
2. **Where do file contents go during a session?** This is where precision matters. Claude Code reads files when asked (by the user, a hook, a skill, or a subagent). Because the model is hosted by Anthropic, not local, reading a file sends its contents to Anthropic's API during an active session. Anthropic's terms govern that data. The chapter's own framing: "vault files are local at rest; the contents Claude reads during a session are not local in flight."

Practical guidance follows directly from that framing:
- If the concern is "I don't want files sitting on someone else's server when I'm not using them," the vault is fine — files live on the laptop.
- If the concern is "I don't want any of my content ever touching Anthropic's API," Claude Code is not the right tool for that content. The chapter recommends a local model (Ollama with a chat-capable model, plus the Copilot panel from Chapter 10) for those operations, reserving Claude Code for material comfortable to send to Anthropic.
- For most readers, the practical compromise is a **separate vault** for highly-sensitive material that's never opened with Claude Code, using the main vault for everything else. The schema-first-principle from Chapter 2 supports this cleanly: a `personal-private/` vault and a `work/` vault, with two separate Obsidian windows and two separate Claude Code sessions.

The chapter closes this section with a direct editorial line: this is a question where vague answers feel safer and are actually less honest.

### Failure Mode Four: Abandonment
A user, @sharbel, posted on X that most people either abandon the vault or pay $20/month for a tool that summarizes it badly. The chapter agrees with the first half: most people who set up an AI second brain abandon it within four weeks — they have the install, the structure, even the first few notes; by week three they stop opening Obsidian; by week six the vault is a forgotten folder.

The chapter identifies three distinct triggers, not one single cause:
1. **Over-engineering early.** Shipping the vault Saturday, five subagents Sunday, and a vector database Monday overinvests before the system has earned it — each new piece of complexity is one more place to break and one more piece of context to maintain. The fix is the book's prescribed sequence — vault, CLAUDE.md, hooks, skills, subagents, in that order — with two weeks between each layer before adding the next. Finishing the book in a weekend is fine; shipping every layer in the same weekend is not.
2. **No daily ritual.** A vault not opened daily becomes write-only: capture into `_inbox/` happens but it's never processed; `daily/` gets written but `/weekly-review` never runs. Within a month the vault feels disconnected from actual work. The fix is the `/daily` skill from Chapter 7, run every morning for two weeks straight, even if the daily file is one bullet long — the ritual teaches your brain the vault is part of the day.
3. **No payoff in week two** — named as "the big one." The reader ships structure, opens the vault daily, captures a few dozen notes, and still hasn't had the moment where Claude knew something without being told. The vault feels like an extra chore with no return, and the reader quits. The fix is to deliberately engineer that payoff: in week one, capture aggressively into `_inbox/` and process it nightly into `projects/<name>/decisions.md` files. By week two, run `/daily` and ask Claude something specific about a project — Claude reads the decisions file, answers correctly, and that moment is the vault becoming load-bearing.

The single most reliable abandonment-prevention ritual named in the chapter: `/daily` every morning plus a Friday `/weekly-review`, for the first four weeks. After four weeks, the rituals become habits, the vault has accumulated enough context to surface forgotten work, and the system becomes self-sustaining — the first four weeks are the only ones requiring active discipline.

### BUILD STEP: the 20-minute diagnostic
The chapter's hands-on exercise is a five-question diagnostic, each answered by running scripts or checking file dates, each with a named threshold:
1. **Dead-link count** (link-checker script). More than five → run the cross-linker subagent immediately. Five or fewer → monitor, address at next weekly review.
2. **Inbox staleness** (files in `_inbox/` older than seven days). More than three → process the inbox now. Three or fewer → continue.
3. **Stale projects** (`projects/` subfolders untouched 30+ days). More than two → move to `_archive/projects/`. Two or fewer → continue.
4. **Cross-link gaps** (cross-linker subagent's missing-link suggestion count). More than ten → structural drift, spend an hour reviewing suggestions. Ten or fewer → continue.
5. **CLAUDE.md freshness** (modification date). More than ninety days → update Active Projects, audit schema, refresh. Less than ninety days → continue.

The diagnostic's output is a fix plan: for each question crossing its threshold, the fix is named in the question itself. Write the plan into `_archive/diagnostics/<today>.md` and act on it next session.

**Checkpoint:** the diagnostic should identify at least one specific weakness with a named fix. If all five questions come in under threshold, the vault is in good shape and the diagnostic still serves as a periodic baseline. With multiple crossed thresholds, the chapter prioritizes: dead links and stale projects are the cheapest fixes; CLAUDE.md updates and schema review are the most thorough.

**Deliverable:** a diagnostic report at `_archive/diagnostics/<today>.md` plus a fix plan for the next session.

### The Maintenance Principle
Run the diagnostic monthly. Run the schema review quarterly. Total annual cost: six hours a year — a fraction of the cost of rebuilding from scratch, which is the path most people take because they didn't know maintenance was its own mode of operating the system. The chapter closes by pointing to Chapter 12 as the launchpad: the vault is built, the maintenance is named, and the remaining question is what to ship on top in the next thirty days.

## Core concepts (quick-scan version)

| Symptom | Likely cause | Fix/check |
|---|---|---|
| Graph view looks like a "dotted-line mess," backlinks feel unreliable | Dead-link accumulation (15-50 dead links by month 3, left unmaintained) | Weekly cross-linker subagent run (Ch. 8) during Friday weekly review; monthly run of the Appendix B3 link-check script (or `markdown-link-check` from npm) |
| `projects/` folder has dormant, uncleaned subdirectories; notes scattered across inconsistent folders | Schema decay — the schema drifts from the Ch. 4 contract over months of real use | Quarterly 60-minute schema review: walk `projects/`, walk `_inbox/`, audit `people/`, audit `CLAUDE.md`, re-run the dead-link checker |
| Uncertainty/anxiety about where vault content "goes" | Conflating "where files live" with "where file contents travel during a session" | Vault files are local at rest (plain markdown on disk); contents Claude reads in an active session are sent to Anthropic's API — split sensitive material into a separate never-opened-with-Claude vault if needed |
| Stopped opening Obsidian after a few weeks | Trigger 1: over-engineered too fast (vault + subagents + vector DB in one weekend) | Follow the sequence vault → CLAUDE.md → hooks → skills → subagents, two weeks between layers |
| Vault feels disconnected from daily work | Trigger 2: no daily ritual (inbox never processed, no weekly review) | Run `/daily` every morning for two weeks straight, even one bullet long |
| No sense that the vault is "worth it," considering quitting | Trigger 3: no payoff experienced by week two | Capture aggressively into `_inbox/` in week one, process nightly into `decisions.md`; by week two deliberately ask Claude something it can only answer from the vault |
| CLAUDE.md feels stale or wrong | Not touched in 90+ days | Flag at diagnostic step 5; update Active Projects and audit schema in the same session |
| Not sure if the vault needs attention right now | Unknown vault health state | Run the 20-minute, five-question diagnostic; write the fix plan to `_archive/diagnostics/<today>.md` |

## Explain it simply (the Feynman test)
Think of the vault like a kitchen garden instead of a one-time construction project. Building a raised bed and planting seeds (the vault, CLAUDE.md, hooks, skills, subagents from Chapters 4-10) is a weekend project. But a garden that isn't weeded, watered, and checked for pests doesn't stay a garden — it becomes a patch of overgrown weeds within a season, even though nothing about the original construction was wrong.

The chapter is basically a doctor's "annual physical" for your vault, except it only takes 20 minutes and runs monthly instead of yearly. A doctor doesn't re-diagnose your entire body every visit — they check a known short list of vital signs (blood pressure, weight, temperature) and only dig deeper if one reading crosses a threshold. That's exactly what the five-question diagnostic does: dead links, stale inbox files, stale projects, missing cross-links, and CLAUDE.md's last-touched date. Cross a threshold, and you get a specific, named fix instead of a vague feeling that something's off.

The privacy section is like asking "is my house safe?" and realizing that's really two separate questions: "is my front door locked when I'm not home?" (yes — your files sit on your own disk) and "does the mail carrier see the envelope's contents when I hand them a letter to deliver?" (yes — when you ask Claude to read a file, its contents travel to Anthropic's servers to be processed, the same way a letter has to leave your hand for the postal service to deliver it).

And abandonment is just what happens to any gym membership, instrument, or hobby that you pick up intensely for one weekend and then never touch again: the problem isn't that the gym was built wrong, it's that nobody built the daily habit of showing up, and nobody engineered an early "quick win" to prove the investment was worth it.

## First-principles breakdown
**Central claim:** vault decay is not caused by bad design decisions made at setup time; it's caused by the system's own structure (links, folders, config files) going stale relative to a constantly-changing reality (notes renamed, projects finished, people drifting out of relevance) that nothing automatically keeps in sync.

Decomposed into ground truths:
1. **Wikilinks are string references, not managed pointers.** Obsidian's `[[link]]` syntax is a plain-text string matched against filenames. Renaming a file doesn't rewrite every reference to it anywhere else — this is a mechanical fact about how markdown-based linking works, not a bug specific to this book's setup. This is empirically solid: it follows directly from "notes are plain markdown files" (established in earlier chapters), and the 15-50 dead-link number is presented as the author's own observed data point from real vault usage, not a citation to external research.
2. **Schema is a social contract, not an enforced constraint.** Nothing in Obsidian or Claude Code stops a new folder from being created outside the five-folder contract from Chapter 4. Drift is therefore inevitable unless a human decision point (the quarterly review) is deliberately inserted. This is a reasonable, logically-derived claim, though the specific cadence (quarterly, 60 minutes) is the author's prescription, not a measured optimum.
3. **The model is remote; the files are local; these are independent facts.** This is the most empirically clean section in the chapter: Claude Code's model is hosted by Anthropic, so any file content it processes must transit the network as an API call. This isn't a design choice of the vault system, it's a structural fact about how any API-hosted LLM product works. The "vault local at rest, session traffic not local in flight" framing is a correct, verifiable decomposition, not anecdote.
4. **Habit formation requires both repetition and a reward signal.** The abandonment section implicitly relies on basic behavior-change logic: a habit needs (a) a low-friction trigger run often enough to become automatic (daily ritual) and (b) a perceived payoff early enough to reinforce continuation (week-two moment). This is a reasonable general claim about habit formation, applied specifically to this vault — the "four weeks to self-sustaining" and "week two payoff" numbers are the author's own prescriptive framework, not measured across a study.

**Boundary conditions:** the diagnostic's thresholds (five dead links, three stale inbox items, two stale projects, ten cross-link gaps, ninety-day CLAUDE.md staleness) are calibrated for a single-person, moderate-volume vault; a heavier multi-contributor vault or a very low-volume vault would need different numbers. The privacy framing assumes a standard Claude Code session against Anthropic's hosted API — it does not address enterprise/Bedrock/Vertex deployments, which route differently, nor does it address what happens if local file sync tools (Dropbox, iCloud) themselves transmit vault files regardless of Claude Code.

## Visual representation
No genuine embedded figure, chart, or diagram was found for this chapter. The source pages (139-147) were not available as a PDF in this environment to check `page.images` directly, and the extracted text contains no figure captions, "Figure N," or image references — only prose, quotes, and the BUILD STEP checklist. Treating this chapter as text-only for visuals; the diagram below is an original recreation of the diagnostic's decision logic, not a reproduction of a book figure.

```mermaid
flowchart TD
    Start([Run monthly 20-minute diagnostic]) --> Q1{Dead links > 5?}
    Q1 -->|Yes| F1[Run cross-linker subagent now]
    Q1 -->|No| Q2
    F1 --> Q2{Inbox items older than 7 days > 3?}
    Q2 -->|Yes| F2[Process _inbox/ now]
    Q2 -->|No| Q3
    F2 --> Q3{Stale projects untouched 30+ days > 2?}
    Q3 -->|Yes| F3[Move to _archive/projects/]
    Q3 -->|No| Q4
    F3 --> Q4{Cross-link gaps > 10?}
    Q4 -->|Yes| F4[Spend an hour reviewing suggestions - structural drift]
    Q4 -->|No| Q5
    F4 --> Q5{CLAUDE.md untouched > 90 days?}
    Q5 -->|Yes| F5[Update Active Projects, audit schema, refresh]
    Q5 -->|No| Done
    F5 --> Done([Write fix plan to _archive/diagnostics/today.md])
    Done --> Quarter{Has a quarter passed since last schema review?}
    Quarter -->|Yes| SR[Run quarterly schema review: projects, inbox, people, CLAUDE.md, dead links]
    Quarter -->|No| End([Done - baseline recorded])
    SR --> End
```

## Worked example — built directly in your vault
`../Examples/Ch11-Troubleshooting-Checklist.md` reproduces this chapter's five-question diagnostic and its "BUILD STEP" / checkpoint / deliverable wording directly from the extracted source text, plus the cadence note (monthly diagnostic, quarterly schema review). It is explicitly labeled in that file as the **chapter-level introduction** to the diagnostic, not the full Appendix B version. This chapter's text references "Appendix B3" specifically for the link-check script used in Failure Mode One and reused in diagnostic question 1 and in the quarterly schema review — meaning Appendix B is the book's fuller script library, and this chapter is the narrative walkthrough of how and when to use pieces of it. If Appendix B gets built as its own note later, it should supersede this file for the copy-paste script content while this file keeps the narrative "why run this monthly" framing.

## Real-world implementation guide
1. Pick a recurring calendar slot: one for the 20-minute monthly diagnostic, one for the 60-minute quarterly schema review (the chapter explicitly recommends a calendar invite to yourself for the latter).
2. Open your vault and check the modification date on `CLAUDE.md` first — this is the fastest of the five checks and immediately tells you if you are over the 90-day threshold.
3. List files in `_inbox/` and count anything older than seven days against the "more than three" threshold.
4. List subfolders in `projects/` and check each one's last-touched date against the 30-day threshold.
5. Run (or write once, per Appendix B3) a link-check script that greps every `[[wikilink]]` and flags any whose target file does not exist; count the dead links against the "more than five" threshold.
6. Run your cross-linker subagent (built in Chapter 8) and count its missing-link suggestions against the "more than ten" threshold.
7. Write every result, whether it crossed threshold or not, into `_archive/diagnostics/<today's date>.md`, and list the specific fix for anything that crossed a threshold.
8. If this is the first diagnostic in three months, also run the five-step quarterly schema review (walk `projects/`, walk `_inbox/`, audit `people/`, audit `CLAUDE.md`, re-run the dead-link checker).
9. If you are inside your first four weeks with this vault, treat `/daily` every morning plus Friday `/weekly-review` as non-negotiable — the chapter names this specific combination as the single most reliable abandonment-prevention ritual.

**Checklist:**
- [ ] Ran the five-question diagnostic this month
- [ ] Logged results (and any fix plan) to `_archive/diagnostics/<today>.md`
- [ ] Confirmed CLAUDE.md modification date is under 90 days, or scheduled an update
- [ ] Confirmed whether a quarterly schema review is due, and ran it if so
- [ ] If sensitive material is in scope, confirmed it lives in a separate vault never opened with Claude Code
- [ ] If still inside the first four weeks, confirmed `/daily` and Friday `/weekly-review` actually happened

## What the source doesn't tell you — community perspective (web research, 2026)
The chapter treats CLAUDE.md drift, hook failures, and skill-triggering failures as out of scope (pointed at earlier chapters), but current community troubleshooting content on these exact topics is directly relevant to the "when it breaks" theme and fills gaps this chapter doesn't cover:

- On **CLAUDE.md being ignored**, community write-ups (summarized across several 2026 guides) converge on: the file must sit at the root of the directory where Claude Code is launched, not in a subfolder; long files (over roughly 200 lines, some recommend under 80) reduce adherence; contradictory instructions anywhere in the file tend to make Claude ignore both sides of the contradiction rather than pick one; and nested/path-scoped CLAUDE.md content is subject to a reported 40,000-character cap. The most concrete debugging tool named is running `/context` and checking the "Memory files" section to confirm a given CLAUDE.md was actually loaded, plus `claude --debug` for YAML frontmatter parsing errors. See [Why Claude Code ignores your CLAUDE.md (and how to fix it)](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0) and [Claude Code Ignoring CLAUDE.md? How to Debug It](https://sekin.in/claude-code-ignoring-claude-md-check-what-loaded-and-fix-missing-instructions/).
- On **hooks not firing**, official Claude Code docs recommend running `/hooks` to confirm the hook is registered at all, since a hook that silently isn't loaded is the single most common cause; after that, matcher strings are case-sensitive (a lowercase `"bash"` matcher will not match the `Bash` tool), and hook exit codes matter — exit 2 blocks the action, exit 0 is success, exit 1 is normally non-blocking. See the official docs page: [Debug your configuration — Claude Code Docs](https://code.claude.com/docs/en/debug-your-config).
- On **skills not triggering**, the mechanism is that only a skill's `description` field gets scanned into context at session start, and the current request is matched against descriptions, not full skill bodies — so a skill installed mid-session will not activate until a new session starts, and vague descriptions reduce match confidence. One source also reports a real-world context-budget ceiling (137 installed skills, only 116 actually loaded) as a cause of skills silently not being available. See [Claude Code Skill Not Triggering? 8 Causes and Their Fixes](https://lazyskills.sh/troubleshooting/skills-not-triggering).
- The **official Anthropic troubleshooting entry point** is [Troubleshooting — Claude Code Docs](https://code.claude.com/docs/en/troubleshooting), and `claude doctor` is the community-recommended first command for checking installation, auto-update state, and settings-file warnings before digging into CLAUDE.md, hooks, or skills individually.

None of this was verifiable against the chapter text itself (the chapter explicitly scopes these topics elsewhere), so it's presented here as a genuinely separate, externally-sourced supplement rather than something attributed to the book.

## Deeper commentary — how this applies to your setup specifically
No specific user project or vault context was provided for this note, so this section stays general, written for a generic knowledge-worker/builder persona who uses Claude Code day to day rather than any particular stack or team:

For that persona, the highest-leverage single move from this chapter is probably the cheapest one: putting the 20-minute diagnostic on an actual recurring calendar entry, the same way the chapter insists on a calendar invite for the quarterly schema review. A diagnostic that only runs "whenever I remember" degrades into the same abandonment pattern Failure Mode Four describes — the fix for forgetting to maintain the vault is structurally identical to the fix for forgetting to use the vault at all (an external trigger, not willpower). The privacy framing is also worth applying literally rather than abstractly: a generic builder juggling both personal notes and client or employer material should decide, in writing, inside their own CLAUDE.md or a pinned note, exactly which categories of content are "fine to send to Anthropic's API" versus which require the separate never-opened-with-Claude vault the chapter describes — deciding this once, up front, removes a recurring judgment call under time pressure.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Schedule a recurring monthly calendar event for the 20-minute, five-question diagnostic
- [ ] Schedule a recurring quarterly calendar event for the 60-minute schema review
- [ ] Write or save the Appendix B3 link-check script (or adopt `markdown-link-check` from npm) so it never has to be re-generated from scratch
- [ ] Save `.claude/commands/schema-review.md` as a recurring skill that walks through the five schema-review steps interactively
- [ ] Decide explicitly which content categories are acceptable to send to Anthropic's API versus which need a separate, Claude-Code-free vault
- [ ] If inside the first four weeks of vault use, run `/daily` every morning and `/weekly-review` every Friday without exception
- [ ] Log every diagnostic run to `_archive/diagnostics/<date>.md`, even when nothing crosses threshold, to build a baseline history

## Questions / things to decide for your own vault
- What are the right thresholds for your own vault's size and update frequency — are the chapter's numbers (5 dead links, 3 stale inbox items, 2 stale projects, 10 cross-link gaps, 90-day CLAUDE.md staleness) too strict or too loose for how much you actually write?
- Should the quarterly schema review and the monthly diagnostic live as actual calendar invites, or as a recurring Claude Code skill/command that nags you automatically?
- Where exactly is the line, for your own work, between "comfortable sending to Anthropic's API" and "needs a separate private vault" — have you actually written that line down anywhere?
- If you're past the first four weeks already, are `/daily` and `/weekly-review` still happening, or did they quietly stop once the "required discipline" period ended?

## Practice
- Exercises: [[Chapter 11 - Exercises]] · Answers: [[Chapter 11 - Exercises - Answers]]
- Quiz: [[Chapter 11 - Quiz]] · Answers: [[Chapter 11 - Quiz - Answers]]
- First-principles assignments: [[Chapter 11 - First-Principles Assignments]] · Answers: [[Chapter 11 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch11` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
No video specific to this chapter's content (the 20-minute vault diagnostic, dead-link/schema-decay/privacy/abandonment framework) was found during search. The chapter itself references a YouTuber, Jonathan McLemore, discussing Obsidian maintenance burden, but no specific verifiable video URL for that reference was located, so none is included here rather than risking a fabricated link.

## Sources (external, beyond the original material)
- [Why Claude Code ignores your CLAUDE.md (and how to fix it)](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0)
- [Claude Code Ignoring CLAUDE.md? Check What Loaded and Fix Missing Instructions](https://sekin.in/claude-code-ignoring-claude-md-check-what-loaded-and-fix-missing-instructions/)
- [Debug your configuration — Claude Code Docs](https://code.claude.com/docs/en/debug-your-config)
- [Claude Code Skill Not Triggering? 8 Causes and Their Fixes](https://lazyskills.sh/troubleshooting/skills-not-triggering)
- [Troubleshooting — Claude Code Docs](https://code.claude.com/docs/en/troubleshooting)

## Footnotes
None. The chapter cites Reddit usernames (u/houska1, u/ubermonkey) and an X post (@sharbel) plus a YouTuber (Jonathan McLemore), but gives no URLs, post dates, or other verifiable citation details in the extracted text, so no footnote links can be added without fabricating a source.

## Claude's pick — what I'd flag as most important
- The "vault is local at rest, session traffic is not local in flight" framing in Failure Mode Three is the single most quotable, most precise sentence in the chapter — it resolves a real and common anxiety with a correct technical distinction instead of a reassurance.
- The three distinct abandonment triggers (over-engineering early, no daily ritual, no week-two payoff) matter more than the diagnostic script itself, because they explain *why* someone would stop running the diagnostic in the first place.
- "Archive aggressively" as the one-line summary of the entire schema-decay fix is the most reusable heuristic in the chapter — it applies to all four schema-review steps, not just one of them.

## Related
- Previous: [[Chapter 10 - Memory at 2,000 Notes]]
- Next: [[Chapter 12 - Ship the Next 30 Days]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
