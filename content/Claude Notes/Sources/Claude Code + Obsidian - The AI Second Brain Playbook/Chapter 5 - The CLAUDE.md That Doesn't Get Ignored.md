---
title: "Chapter 5 — The CLAUDE.md That Doesn't Get Ignored"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 5
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 5 — The CLAUDE.md That Doesn't Get Ignored

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 5: "The CLAUDE.md That Doesn't Get Ignored." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> A CLAUDE.md sticks when it is 80-150 lines, organized into seven ordered sections (Identity, Folder Schema, Active Projects, Decision Log Pointer, People & Entities, Session-Closer Rules, Anti-Patterns), concrete rather than vague, and short on prohibitions — because CLAUDE.md is context Claude reads and drifts from under long sessions, not enforced configuration, and only Chapter 6's hooks close that gap.

## Why this matters
Chapter 4 ended with a working vault and no opinions attached to it: five folders existed, but nothing told Claude how to use them by default. This chapter is the first to put a policy document at the root of that vault, and it opens by naming the exact complaint that makes CLAUDE.md feel broken to new users: a Reddit user, u/fredjutsu, said plainly that CLAUDE.md is "not a hard instruction it's a soft suggestion that Claude regularly ignores," and got 112 upvotes doing it. Readers who have already written a CLAUDE.md and watched Claude wander off script by session five have hit exactly the wall this chapter addresses. The fix isn't a magic prompt; it's sizing and shaping the file so the suggestion holds longer, paired with the admission that CLAUDE.md alone has a ceiling that only hooks (next chapter) can push past.

## Direct quotes from the source

> [!quote] On the Reddit complaint that opens the chapter
> "claude.md is not a hard instruction it's a soft suggestion that Claude regularly ignores. I have a similar system and if context gets long enough it starts just doing its own thing."

> [!quote] On what the Anthropic docs actually say
> "The docs describe CLAUDE.md as a memory file loaded into the context window at the start of every session. They recommend keeping it under 200 lines because, in their phrasing, 'longer files consume more context and reduce adherence.' They explicitly note that 'Claude treats them as context, not enforced configuration.'"

> [!quote] On the real cost of a long file
> "Every line of CLAUDE.md is one fewer line of conversation Claude can hold before compaction. If your CLAUDE.md is 500 lines, you're spending half your effective context on policy before you've typed your first prompt."

> [!quote] On why over-prescription fails
> "CLAUDE.md files that read like an angry parent (DO NOT do X. NEVER do Y. ALWAYS do Z.) fail because they don't establish priority. Claude doesn't know which of the twenty NEVERs matter most when they conflict."

> [!quote] On the load-order principle
> "If you put Anti-Patterns first, Claude reads everything that follows through the lens of 'what am I forbidden from doing?' and the result is a model that hedges constantly. If you put Identity first and Anti-Patterns last, Claude reads everything through the lens of 'who is this person, what are they trying to do, and what are the few specific guardrails?'"

## The chapter in full (so you never need to go back to the source)

### What the Anthropic docs actually say
The chapter opens its argument by quoting the official documentation rather than the author's own opinion. CLAUDE.md is a memory file loaded into context at the start of every session. Anthropic recommends keeping it under 200 lines because "longer files consume more context and reduce adherence," and states explicitly that "Claude treats them as context, not enforced configuration." The chapter points out this is the same thing fredjutsu said on Reddit, just phrased more gently — "context, not enforced configuration" is a softer way of saying "soft suggestion that gets ignored," but the underlying truth is identical. CLAUDE.md is policy Claude can drift from when the conversation runs long, the topic shifts, or the user's own prompt contradicts the file.

This reframes how the file should be written. The goal stops being a contract Claude is bound by and becomes a briefing document Claude reads, internalizes, and defaults to. The file's job is to make the right behavior the path of least resistance, not to forbid wrong behavior — forbidding doesn't work, setting up the right defaults does.

The docs also clarify a common misconception: there is no hard truncation point. Long CLAUDE.md files don't get cut off at some character count; they simply get less effective as they grow, because every line is one fewer line of conversation Claude can hold before compaction. A 500-line file spends half the model's effective context on policy before the user has typed a single prompt.

### Three reasons your CLAUDE.md won't stick
The chapter names three failure modes that explain nearly every CLAUDE.md complaint it has seen discussed, each with a specific fix.

**Failure 1 — Length.** Files that creep past 200 lines wash out; Claude starts treating the long file as background noise instead of active policy. The fix is brutal trimming: cut anything not load-bearing for the current week of work, or move it to a sub-file loaded on demand. The book's own tighter target is **80 to 150 lines** for the main file — below 80 you're under-specifying, above 150 you're over-specifying.

**Failure 2 — Vagueness.** A CLAUDE.md that says "follow the project conventions" without naming what those conventions are operates on faith. Claude can read that line and still not know whether the codebase uses tabs or spaces, whether tests live in `__tests__/` or `tests/`, or where a new note belongs in the vault. The fix is concrete reference: every rule should point at a specific path, file, or example. Instead of "follow the project conventions," write "the conventions are documented in `_archive/conventions.md`; load that file before editing any code."

**Failure 3 — Over-prescription.** Files that read like an angry parent — DO NOT do X, NEVER do Y, ALWAYS do Z — fail because they don't establish priority. Claude can't tell which of twenty NEVERs matters most when two conflict. The fix is to write priority rules: name the two or three non-negotiable behaviors, name a half-dozen strong defaults, and let Claude make sane judgment calls on everything else. A short list of priorities holds across long sessions; a long list of equal-priority commands degrades into noise within ten exchanges.

If an existing CLAUDE.md is failing, the chapter claims it is almost always one of these three reasons, often two at once.

### The seven sections of a CLAUDE.md that sticks
The chapter's core template has seven sections, in this exact order, because Claude reads top to bottom and the first sections frame how it interprets the later ones:

1. **Identity** — two or three sentences on who the human is and what they do: role, primary tools, rough scope of work. Five lines maximum. Grounds Claude in who is asking before it sees project details.
2. **Folder Schema** — a reference to the five folders from Chapter 2/4, one line each describing what goes in each folder. This is the filing cabinet's labels; without it, every write is a guess, with it, the write is deterministic.
3. **Active Projects** — a short list of projects in `projects/` currently being worked on, one line each describing the project's goal. This section goes stale fastest, and that's fine — it's supposed to be updated as projects shift. The shorter and fresher it stays, the more relevant Claude's responses are.
4. **Decision Log Pointer** — a pointer at where decisions live, typically `decisions.md` inside each `projects/` subfolder, so "what did I decide about X" is answerable by checking the decision logs.
5. **People & Entities** — a pointer at the `people/` folder, telling Claude that 1:1 prep and stakeholder context anchor in `people/<name>/`.
6. **Session-Closer Rules** — two or three sentences naming what should happen at the end of every session: append a summary to `daily/<date>.md`, write open questions into `_inbox/`, archive projects untouched for two weeks. This section partners directly with the Stop lifecycle hook in Chapter 6 — the rules here describe behavior, the hook makes it deterministic.
7. **Anti-Patterns** — three to five short sentences listing behaviors Claude should never default to: don't create new top-level folders without asking, don't write to `_archive/` directly, don't generate fake data when filling in `people/` notes. Short, ranked, no more than five entries — this is the priority section that fixes the third failure mode.

With reasonable spacing and brief examples in each section, the whole file lands between 80 and 150 lines: concrete enough to be useful, short enough to stay loaded effectively across long sessions.

### A worked CLAUDE.md from a plausible situation
The chapter constructs (not quotes from a real Reddit user) a complete CLAUDE.md for a hypothetical freelance backend developer juggling three client projects, a personal blog, and an ongoing AI-tooling learning project. The full file is reproduced exactly as given in the text in the Examples section of this vault note (see `../Examples/Ch5-CLAUDE.md`). It runs **109 lines**, comfortably inside the 80-150 target. It is specific where it needs to be — exact project paths, exact file names, the "Stripe to custom billing" direction — and short where it can be: Identity at five lines, Anti-Patterns at four bullets. The hypothetical freelancer edits Active Projects roughly once a week and the rest of the file roughly once a quarter. The chapter is explicit that a reader's own version will differ in particulars (different role, different projects, different priorities) but the shape — the ratio of section sizes — is what ports cleanly between situations.

### What Claude needs to know every session
The chapter references a NextWork YouTube video that framed the question in Karpathy-derived terms: what are the things we want Claude to know about us every single session? The answer is the seven sections above, treated as a briefing for an assistant meeting the user for the first time every morning. The same answer resolves a related Reddit question — "what's your approach for giving claude code access to documentation?" — by pointing out that documentation access is just a special case of section 4 (Decision Log Pointer): put a pointer at where documentation lives (`projects/<name>/docs/`, a `wiki/` folder, wherever), and Claude reads the pointer when asked. Claude doesn't need "access to documentation" as a separate concept; it needs to know where documentation lives in the vault structure.

The chapter states the underlying principle plainly: CLAUDE.md doesn't carry knowledge directly, it carries pointers at where knowledge lives. Identity is the only section with direct content; everything else is a forwarding address. This forwarding-address structure is what keeps the file small and the system extensible — adding a new project means one new line in Active Projects and one new `decisions.md` file, with the rest of CLAUDE.md unchanged.

### Build step
The chapter packages the chapter's artifact as a ten-step build:
1. Pick a path: `~/vault/CLAUDE.md` is the standard location.
2. Open the file in your editor, paste the seven-section template.
3. Fill Identity with two to three sentences about role and primary tools.
4. Fill Folder Schema with the five folders from Chapter 2 — the schema text mostly transfers as-is.
5. Fill Active Projects with one line per project currently in `projects/`. More than five active projects means archiving the stale ones (untouched two weeks) before continuing.
6. Fill Decision Log Pointer with the convention to follow — `decisions.md` inside each project is the recommended convention; deviation is fine as long as it's consistent.
7. Fill People & Entities only if the `people/` folder will actually be used — knowledge workers and PMs definitely use this section, pure dev work sometimes skips it.
8. Fill Session-Closer Rules with two or three rules matching the reader's own workflow.
9. Fill Anti-Patterns with three to five behaviors specific to the reader's vault.
10. Save, then run `wc -l CLAUDE.md`. Expected: 80-150 lines. Under 80 means too vague; over 150 means prune.

**Checkpoint:** open a fresh Claude Code session (`cd ~/vault && claude`), and with no preamble prompt, ask "what folder do I drop a meeting note into?" Claude should answer `daily/` or reference the schema directly — if Claude asks what kind of meeting note instead, the Folder Schema section is too vague. A second test: ask "what active project should I work on first today, and where do I find its decisions log?" Claude should name one of the Active Projects entries and point at its `decisions.md` — if it asks for clarification, Active Projects needs more specificity.

**Deliverable:** a working CLAUDE.md at vault root, sized between 80 and 150 lines, that Claude reads and follows on session start without being prompted to.

### Where CLAUDE.md hits its ceiling
The chapter quotes a real (truncated mid-word) Reddit comment from an experienced user: "I tried the obvious stuff first. CLAUDE.md files hit a c[eiling]." CLAUDE.md runs out of force roughly when context gets long enough that the model pays less attention to the policy file at the top and more to the recent conversation at the bottom. This is the same phenomenon fredjutsu named at the chapter's start: CLAUDE.md fires once on session start and stays in context, but loses relative weight as the conversation grows. The chapter is careful to frame this correctly: the model isn't ignoring the file; the recent few thousand tokens are simply louder than the policy in the first thousand.

The stated fix is not a longer or angrier CLAUDE.md — it's a mechanism that injects relevant context at the right moments during the session, so policy stays present-tense instead of fading into background. That mechanism is lifecycle hooks: `SessionStart` loads CLAUDE.md and the active project file before the first prompt; `UserPromptSubmit` validates against the schema before each prompt; `Stop` triggers the session-closer rules whether or not the user remembers to invoke them. The chapter's summary line: CLAUDE.md sets policy, hooks enforce it, the two together solve what neither solves alone. Chapter 6 wires up the hooks.

### When you need more than one CLAUDE.md
A single-file CLAUDE.md at vault root is the right starting point, and most setups stay there indefinitely. But Claude Code supports two extensions worth knowing before they're needed:

**`CLAUDE.local.md`** — a local override file living next to CLAUDE.md in the same directory, gitignored by convention. Used for machine-specific content that shouldn't end up in a shared vault: referenced API keys, machine-specific paths, personal opinions a collaborator shouldn't inherit, or draft sections being tested before promotion to the main file. Claude Code loads `CLAUDE.local.md` after `CLAUDE.md`, so the local file wins on conflicts. In practice: CLAUDE.md holds the team-shareable schema and conventions; CLAUDE.local.md holds anything personal or in-flux.

**`~/.claude/CLAUDE.md`** — the user-scoped file, applying to every Claude Code session regardless of project directory. Used for truly cross-project content: name, communication-style preferences, global default behaviors. The chapter recommends keeping this file **under 30 lines** because it loads on every session and its cost compounds. The cascade is **user → project → local**, with project-level overriding user-level for project-specific work.

**The `@import` syntax** — inside any CLAUDE.md, `@path/to/file.md` imports another file's contents inline, up to a **maximum depth of five hops**. This enables splitting a long CLAUDE.md into composable chunks — for example, Identity/Schema/Anti-Patterns stay in the main file while Active Projects imports from `@projects/active.md` (updated weekly without touching the main file) and People & Entities imports from `@people/index.md`. The benefit: fast-moving sections update without scrolling past stable ones. The cost: one more level of indirection to track. For most readers, single-file stays simpler and worth keeping; the import path exists for when the file is outgrown.

**When not to use these extensions:** if a CLAUDE.md is under 100 lines and stable, none of this is needed — the extensions answer specific pain, not a default starting point. Using them prematurely risks fragmentation: five split files where one would do, plus confusion over which file holds which rule. The chapter's sequencing advice: single-file for a month; add `CLAUDE.local.md` the day something needs gitignoring; add `~/.claude/CLAUDE.md` the day Claude is opened in three different directories and the user wishes all three knew their name; reach for `@import` the day the single file passes 200 lines.

### The load-order rule
The chapter closes its core argument with the reason the seven-section order matters. Claude reads CLAUDE.md as policy, not conversation — the first sections set the frame, and later sections are interpreted through that frame. Put Anti-Patterns first, and Claude reads everything that follows through "what am I forbidden from doing?", producing a model that hedges constantly. Put Identity first and Anti-Patterns last, and Claude reads everything through "who is this person, what are they trying to do, and what are the few specific guardrails?" — a model trying to help, avoiding a handful of named pitfalls, rather than a model worried about violating rules. The order, restated one final time: **Identity, Folder Schema, Active Projects, Decision Log Pointer, People & Entities, Session-Closer Rules, Anti-Patterns.** Don't shuffle it.

The chapter ends by summarizing where things stand: CLAUDE.md is now in place, sized correctly, ordered correctly, read by Claude on every session start — a good policy file that still drifts under long load. Chapter 6 wires the five lifecycle hooks that turn the drift problem into a solved problem.

## Core concepts (quick-scan version)

| Concept | Value / rule |
|---|---|
| Anthropic's official length target | Under 200 lines ("longer files consume more context and reduce adherence") |
| Book's tighter recommendation | 80-150 lines for the main CLAUDE.md |
| Under 80 lines | Under-specifying |
| Over 150 lines | Over-specifying |
| Anthropic's official framing | "Claude treats them as context, not enforced configuration" |
| Truncation behavior | No hard cutoff — files don't get truncated, they just get less effective as they grow |
| Failure mode 1 | Length — long files wash out into background noise; fix: brutal trimming |
| Failure mode 2 | Vagueness — unnamed conventions; fix: concrete reference to specific paths/files |
| Failure mode 3 | Over-prescription — too many equal-weight NEVERs; fix: priority rules (2-3 non-negotiable, half-dozen defaults, rest is judgment) |
| Seven sections, in order | Identity → Folder Schema → Active Projects → Decision Log Pointer → People & Entities → Session-Closer Rules → Anti-Patterns |
| Identity | Max 5 lines: role, tools, scope |
| Active Projects | Goes stale fastest — update weekly; more than 5 active projects means some should be archived |
| Decision Log Pointer | Points at `decisions.md` per project (recommended convention) |
| People & Entities | Pointer at `people/<name>/`; optional for pure dev work |
| Session-Closer Rules | Partners with Chapter 6's `Stop` hook |
| Anti-Patterns | 3-5 entries max, ranked |
| Worked example length | 109 lines (freelancer CLAUDE.md) |
| `CLAUDE.local.md` | Gitignored local override; loads after CLAUDE.md; wins on conflict |
| `~/.claude/CLAUDE.md` | User-scoped, every session, every project; target under 30 lines |
| Load cascade | user → project → local |
| `@import` syntax | `@path/to/file.md`; max depth 5 hops |
| When to add extensions | Sequencing: 1 file for a month → `CLAUDE.local.md` when something needs gitignoring → `~/.claude/CLAUDE.md` when working across 3+ directories → `@import` at 200+ lines |
| Load-order rule | First sections frame how later ones are read; Anti-Patterns first = hedging model; Identity first = helpful model |
| Lifecycle hooks (preview of Ch.6) | `SessionStart` loads CLAUDE.md + active project file; `UserPromptSubmit` validates against schema; `Stop` triggers session-closer rules |
| Checkpoint test 1 | "What folder do I drop a meeting note into?" → should answer `daily/` directly |
| Checkpoint test 2 | "What active project should I work on first today, and where's its decisions log?" → should name a project + its `decisions.md` |

## Explain it simply (the Feynman test)
Picture CLAUDE.md as the onboarding packet you hand a new employee on day one, except this employee has total amnesia overnight and needs the same packet handed to them again every single morning. If the packet is 500 pages, the new hire skims it, forgets most of it by lunch, and starts improvising. If the packet is a tight two-pager — who you are, where the filing cabinets are, what's currently on fire, who to call about what, and three things never to do — the new hire actually reads it, remembers it through the whole shift, and defaults back to it when unsure what to do next.

The "soft suggestion" problem from Reddit is just this: an onboarding packet is not a legally binding contract. The new employee (Claude) isn't being deliberately disobedient; they're a very attentive temp worker who weighs the most recent thing said in the room more heavily than the packet they read eight hours ago. That's not a flaw to be angry about, it's a fact to design around — which is exactly why the chapter says to write a briefing, not a rulebook with angry capital letters. A rulebook with twenty ALL-CAPS NEVERs doesn't read as "important," it reads as noise, the same way a wall of warning labels on a ladder stops registering as "warnings" after the third one.

The seven-section order is like a good onboarding packet's table of contents: "here's who you're helping and what they do" comes before "here's what you must never touch," because context (who, what, where) makes the guardrails make sense, while guardrails without context just make the new hire anxious and overly cautious.

## First-principles breakdown
**Central claim:** most CLAUDE.md files fail for one of three structural reasons — too long, too vague, or too prohibition-heavy — and all three are symptoms of the same underlying fact: CLAUDE.md is loaded as context at session start, and an LLM's attention to any given span of context degrades as more context (especially more recent context) accumulates on top of it.

**Ground truths underneath this claim:**
1. **Context windows are finite and every token in them competes for attention.** This is a basic, empirically uncontroversial property of transformer-based LLMs — more tokens in context means more competition for the limited "attention budget" assigned to any single span, including an early-loaded file like CLAUDE.md. This part is solidly grounded, not anecdotal.
2. **Instructions near the start of a long context lose relative salience as the conversation grows**, even when technically still present in the token window — often described informally as a recency/primacy effect in long-context behavior. The chapter's framing ("the recent few thousand tokens are louder than the policy in the first thousand") is consistent with this, though the chapter does not cite a specific study for the exact mechanism — this part is directionally grounded but stated with more confidence than a citation backs up.
3. **Vague instructions can't be "complied with" in any checkable sense.** "Follow the project conventions" has no verification criterria; a specific path (`_archive/conventions.md`) does. This is closer to an engineering truism about specification quality than an LLM-specific fact — it would be true for a human reading the same vague instruction too.
4. **Priority is information, and omitting it costs something.** A flat list of twenty equal-weight NEVERs gives the model no signal about which to protect first when two instructions conflict under real-world ambiguity. This is a reasonable inference from how instruction-following models are known to behave under conflicting constraints, but the "ten exchanges" and "80-150 lines" figures themselves are presented as the book's practical, hands-on numbers rather than externally validated research findings — treat them as real, useful data points from the author's hands-on experience, not as peer-reviewed constants.

**Rebuilt in plain language:** write less, write specifically, and write it so the few things that truly matter are clearly more important than everything else — because the model is reading a note, not executing a program, and notes that are short, concrete, and clearly prioritized survive a reader's fading attention better than notes that are long, vague, and flatly insistent on everything at once.

**Boundary conditions:** this breaks down for anything that must happen 100% of the time regardless of context length or model mood — the chapter itself names this boundary and hands it off to Chapter 6's hooks, which run as deterministic code rather than text the model chooses to weight. CLAUDE.md is also not a substitute for path-scoped, tool-enforced rules (e.g., a linter) for anything mechanically checkable. Community research cited below (the ETH Zurich study referenced in the "what the source doesn't tell you" section) also suggests the length-adherence relationship may be weaker, or task-dependent, in ways the chapter's confident framing doesn't fully acknowledge.

## Visual representation
No embedded figure was found for this chapter. A scan of the extracted text for pages 51-63 shows no figure captions, page-image references, or "Figure N" labels anywhere in the chapter (unlike Chapter 4, which has a named timeline figure) — this chapter is text- and code-block-only in the source. No image was extracted or placed in `../Images/`.

```mermaid
flowchart TD
    subgraph CM["CLAUDE.md — 80 to 150 lines"]
        S1["1. Identity\n(max 5 lines: who, tools, scope)"]
        S2["2. Folder Schema\n(pointer: five folders, one line each)"]
        S3["3. Active Projects\n(goes stale fastest — update weekly)"]
        S4["4. Decision Log Pointer\n(pointer: decisions.md per project)"]
        S5["5. People & Entities\n(pointer: people/&lt;name&gt;/)"]
        S6["6. Session-Closer Rules\n(partners with Ch.6 Stop hook)"]
        S7["7. Anti-Patterns\n(3-5 entries, ranked, short)"]
        S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
    end
    CM -- "loaded once at session start,\nweight fades as conversation grows" --> DRIFT["Long session drift\n(soft suggestion gets ignored)"]
    DRIFT -- "Chapter 6 fix" --> HOOKS["Lifecycle hooks\nSessionStart / UserPromptSubmit / Stop\n(deterministic enforcement)"]
```

## Worked example — built directly in your vault
This chapter's artifact is a real, complete CLAUDE.md built at `../Examples/Ch5-CLAUDE.md` in this vault. It reproduces, verbatim, the book's own worked example: a hypothetical freelance backend developer running three client projects (`acme-exports-api`, `zenith-mobile-handoff`, `forge-billing-rewrite`) plus a personal blog pipeline and an AI-tooling exploration project. It follows the seven-section order exactly — Identity, Folder Schema, Active Projects, Decision Log Pointer, People & Entities, Session-Closer Rules, Anti-Patterns — and lands at the same length class the chapter cites (109 lines in the source; the reproduction here preserves every line and bullet). A reader can open this file directly, see the ratio of section sizes the chapter argues for (five-line Identity, four-bullet Anti-Patterns, a meatier Active Projects/Folder Schema), and use it as literal scaffolding: copy it to `~/vault/CLAUDE.md` and replace every line's content with their own situation, exactly as the chapter's own build step instructs.

## Real-world implementation guide
1. Decide the file's home: `~/vault/CLAUDE.md` is the standard location for a vault-rooted setup.
2. Open `../Examples/Ch5-CLAUDE.md` in this vault as scaffolding and copy its seven-section skeleton into your own file.
3. Rewrite Identity in 2-3 sentences: your role, your primary tools, the rough scope of your work. Cap it at five lines.
4. Rewrite Folder Schema with your actual five folders (or your variant) — one line each, naming exactly what goes where.
5. Rewrite Active Projects with one line per project currently live in `projects/`. If you list more than five, archive the stale ones (untouched 2+ weeks) before finalizing this section.
6. Rewrite Decision Log Pointer with your convention — `decisions.md` per project is the recommended default; pick something and be consistent about it.
7. Decide whether you need People & Entities at all — fill it if you track recurring contacts, skip it if your work has no people/ folder in active use.
8. Rewrite Session-Closer Rules with 2-3 rules matching your actual end-of-session habits (daily summary, open questions to inbox, stale-project archiving).
9. Rewrite Anti-Patterns with 3-5 behaviors specific to your vault, ranked by how much damage each would do if Claude defaulted to it.
10. Save the file and run `wc -l CLAUDE.md`. If it's under 80 lines, you're probably too vague somewhere; if it's over 150, find something to cut or move into a sub-file.
11. Run the chapter's two checkpoint prompts in a fresh `cd ~/vault && claude` session (no preamble): ask what folder a meeting note goes into, and ask what active project to work on first and where its decisions log lives. A correct, unprompted answer on both means the file is doing its job.

Checklist:
- [ ] CLAUDE.md lives at vault root, between 80 and 150 lines (`wc -l` confirms it)
- [ ] All seven sections present, in the exact order: Identity → Folder Schema → Active Projects → Decision Log Pointer → People & Entities → Session-Closer Rules → Anti-Patterns
- [ ] Every rule points at a specific path, file, or example — no "follow the conventions" without naming them
- [ ] Anti-Patterns capped at 3-5 entries, ranked by importance, not a long angry list
- [ ] Both checkpoint prompts answered correctly in a fresh session with no preamble
- [ ] A decision made about `CLAUDE.local.md`, `~/.claude/CLAUDE.md`, and `@import` — deliberately deferred unless a specific pain already exists

## What the source doesn't tell you — community perspective (web research, 2026)
Checking the chapter's claims against Anthropic's own current documentation and the wider Claude Code community surfaces useful nuance the chapter doesn't mention:

- Anthropic's official "How Claude remembers your project" docs confirm the under-200-line target the chapter cites, and add detail the chapter skips: the 200-line figure is explicitly a **target, not a hard cutoff** — a CLAUDE.md still loads in full regardless of length, and there is a genuinely hard 200-line/25KB cap, but it applies to the separate auto-memory `MEMORY.md` index file, not CLAUDE.md itself. The docs also recommend moving codebase-specific rules into path-scoped rule files that load only when Claude touches matching files, and note that `@import`-ed files still cost full context even though they keep the main file visually shorter — importing doesn't reduce the token cost the chapter implies it avoids. [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- A GitHub issue (`anthropics/claude-code#19635`) documents users experiencing Claude Code ignoring CLAUDE.md rules repeatedly even after explicitly acknowledging them, with one commenter summarizing the community's working theory bluntly: "CLAUDE.md rules are model-level suggestions that can be ignored after compaction or under context pressure" — which matches the chapter's own ceiling argument almost word for word, from an independent source. [GitHub issue #19635](https://github.com/anthropics/claude-code/issues/19635)
- Community write-ups converge on a seven-cause diagnostic the chapter's three failure modes only partially cover: an ignored instruction is usually one of (1) the file never loaded, (2) the instruction got summarized away during context compaction, (3) the file is too long, (4) two instructions disagree, (5) the instruction is too vague, (6) Claude Code's own built-in guidance competes with it, or (7) a subdirectory-level file hit its own size limit. Compaction in particular is a mechanism the chapter never names directly, even though it's arguably the clearest technical explanation for the "ceiling" phenomenon the chapter spends a whole section describing. [Why Claude Code ignores your CLAUDE.md](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0)
- One contrarian data point worth flagging: a cited analysis claims an informal study varying CLAUDE.md length (25, 100, 250, 500 lines) found length alone didn't change how often Claude followed a given rule, suggesting task type may matter more than raw line count — a genuine complication for the chapter's confident "80-150 lines is the fix" framing. Separately, ETH Zurich researchers reportedly found in a February 2026 study that providing repository context files does not generally improve task success rates, while increasing inference cost by over 20% on average — a much more skeptical take on CLAUDE.md's value than this chapter offers. Neither of these studies is independently verified beyond the summarizing articles found; treat both as contested, not settled. [CLAUDE.md Best Practices: What Actually Works in 2026](https://www.reinventing.ai/blog/claude-md-best-practices)
- A practical tool the chapter doesn't mention at all: Claude Code's `/doctor prompt-audit` command (v2.1.283+) scans a CLAUDE.md for instructions written for older models, references to files that no longer exist, and direct contradictions between files, proposing edits without applying them until approved — a concrete, maintainable alternative to manually re-reading a 150-line file every few months. [Why Claude Code ignores your CLAUDE.md (and how to fix it)](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0)

## Deeper commentary — how this applies to your setup specifically
No specific project or role was given for this note, so this stays general, aimed at a generic knowledge worker or independent builder who already runs Claude Code day to day. For that reader, the single highest-leverage move from this chapter isn't the exact seven-section template, it's the load-order rule: most people who write a bad CLAUDE.md don't write a bad one because they lack discipline, they write a bad one because they front-load every rule they're worried about (their Anti-Patterns) before Claude even knows who's asking. If your own CLAUDE.md currently opens with a bulleted list of "don'ts," that's worth reordering before anything else changes, since the chapter argues (and the community research above partially corroborates) that order changes the tone of every downstream response, not just compliance with the specific rule at the top.

The community research also suggests a more skeptical posture than the chapter's own confident tone: if your setup already uses a long, well-organized CLAUDE.md and you're still seeing drift, the length-reduction fix this chapter proposes may not be the actual lever — compaction and task type may matter more, per the dev.to and ETH Zurich findings above. For a generic builder, the practical takeaway is to treat this chapter's 80-150 line target as a strong starting discipline, but not assume hitting it alone guarantees adherence; pair it with the next chapter's hooks for anything that genuinely cannot be allowed to drift.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Measure your current CLAUDE.md with `wc -l` and compare against the 80-150 line target
- [ ] Reorder sections (or write from scratch) so Identity comes first and Anti-Patterns comes last
- [ ] Replace every vague rule ("follow conventions") with a concrete pointer (a specific path or file)
- [ ] Cap Anti-Patterns at 3-5 ranked entries instead of a long flat list of NEVERs
- [ ] Run the two checkpoint prompts (meeting-note folder; today's priority project + decisions log) in a fresh session
- [ ] Decide, deliberately, whether you need `CLAUDE.local.md`, `~/.claude/CLAUDE.md`, or `@import` yet, or whether single-file is still correct for you

## Questions / things to decide for your own vault
- Does your own CLAUDE.md currently violate the load-order rule by putting Anti-Patterns or other prohibitions before Identity?
- Is 80-150 lines actually the right target for your situation, given the community research above questioning whether length alone drives adherence?
- Do you need a People & Entities section at all, or does your work skip the `people/` folder entirely (pure solo dev work, for instance)?
- At what point would you actually reach for `CLAUDE.local.md` (something to gitignore) or `~/.claude/CLAUDE.md` (working across 3+ directories) rather than deferring both indefinitely?
- Given the contested research on whether length alone fixes adherence, how will you personally diagnose a future "Claude ignored my CLAUDE.md" moment — length, compaction, vagueness, or a genuine conflict between two rules?

## Practice
- Exercises: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 5 - Exercises]] · Answers: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 5 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 5 - Quiz]] · Answers: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 5 - First-Principles Assignments]] · Answers: [[Claude Notes/Sources/Claude Code + Obsidian - The AI Second Brain Playbook/Practice/Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch5` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
["Claude Code x Obsidian Second Brain (Andrej Kaparthy)" — YouTube](https://www.youtube.com/watch?v=d5-eFi4YWmQ) — a NextWork-style walkthrough of the same Karpathy-derived "what does Claude need to know every session" framing the chapter cites; found via search and not independently verified as the exact video the book's author watched, but directly on-topic and from the same NextWork ecosystem the chapter references.

## Sources (external, beyond the original material)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Why Claude Code ignores your CLAUDE.md (and how to fix it)](https://dev.to/naman_here/why-claude-code-ignores-your-claudemd-and-how-to-fix-it-4pk0)
- [GitHub issue #19635 — Claude Code ignores CLAUDE.md rules repeatedly](https://github.com/anthropics/claude-code/issues/19635)
- [CLAUDE.md Best Practices: What Actually Works in 2026](https://www.reinventing.ai/blog/claude-md-best-practices)

## Footnotes
The chapter quotes two real community sources directly in its body text: a 112-upvote Reddit comment from u/fredjutsu about gawein's 285-line operating manual, and a separate, mid-word-truncated Reddit comment about CLAUDE.md "hitting a ceiling." Neither is given a direct URL in the extracted source text, and no other numbered footnotes or bibliography entries appear in this chapter.

## Claude's pick — what I'd flag as most important
- The load-order rule is the single most actionable, most overlooked idea in the chapter: section order changes tone, not just content, and reordering an existing bad CLAUDE.md costs nothing but fixes a lot.
- The explicit admission that CLAUDE.md has a ceiling, and that the ceiling is solved by hooks, not a better CLAUDE.md, is the honest core of the chapter — it would be easy for a book like this to oversell the policy file as sufficient, and it doesn't.
- The "forwarding address, not direct content" principle (Identity is the only section with direct content, everything else is a pointer) is the cleanest explanation in the chapter for why the file stays small as a vault grows — it's the actual mechanism behind the 80-150 line target, not just an arbitrary number.

## Related
- Previous: [[Chapter 4 - Your 5-Folder Vault, In One Sitting]]
- Next: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
