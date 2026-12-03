Chapter note: [[Chapter 12 - Ship the Next 30 Days]]

# Chapter 12 — First-Principles Assignments - Answers

## Assignment 1 — The hooks delay claim

1. **Plain-language restatement:** Don't automate a problem until you've personally felt it, because feeling the problem first is what makes the automation feel worth having.
2. **One assumption, and the failure mode if false:** Assumes the reader will actually notice and remember the specific friction of context loss during Days 3–7. If a reader's sessions are short or infrequent that week, they may never generate enough friction to notice anything, and Week 2's hooks will land just as flat as if they'd been installed on Day 3.
3. **Ground truths required:** (a) repeated manual context-explaining across sessions is genuinely more annoying the more times it happens; (b) a reader can distinguish "this is friction" from "this is just normal effort"; (c) a week is enough real usage to surface that friction at least once.
4. **Rebuilt in plain language, no book branding:** Before you fix an annoyance with a tool, make sure you've actually been annoyed by it — otherwise the fix is just one more thing to set up, not a relief.
5. **Boundary case:** A reader who already has a very long history of using Claude Code without a vault (so they've already felt "doesn't remember across sessions" pain for months, elsewhere) gains nothing from an artificial one-week delay — their friction is pre-existing, and the chapter's own note about this ("the friction is what makes the hooks feel earned") maps to this reader's prior experience, not their Week 1 experience specifically. This connects to the first-principles breakdown in the chapter note, which flags that the delay is a design choice built from the author's own experience, not a universal constant.

## Assignment 2 — The single-extension-path claim

1. **Plain-language restatement:** Finish one new capability all the way before starting a second one, instead of half-building three at once.
2. **One assumption, and the failure mode if false:** Assumes a reader has roughly one evening-to-weekend's worth of free focus time per week, not three such blocks. If a reader actually has the bandwidth of a small team (e.g., two people splitting the work), running all three paths in parallel may be entirely viable, and the single-path rule would be unnecessarily conservative for them.
3. **Ground truths required:** (a) attention and build time are genuinely scarce for the target reader (a solo builder); (b) partially-built infrastructure (half a plugin, half an MCP server) produces little to no usable value compared to one fully shipped path; (c) the three paths don't share enough underlying work that building one meaningfully speeds up another.
4. **Rebuilt in plain language, no book branding:** Spreading limited build time across three unfinished projects usually produces three unfinished projects; finishing one thing you'll actually use beats three things you won't.
5. **Boundary case:** A reader whose Week 4 "Skill path" work (five one-evening skills) is so lightweight that it barely consumes a weekend might reasonably also start the MCP path in the same window without violating the spirit of the rule — the chapter's "one path" instruction is really a proxy for "don't overcommit your limited time," and for a low-cost path that proxy may not bind as tightly. This matches the first-principles breakdown's note that the sequencing claim is a practical design choice, not an empirically derived law.

## Assignment 3 — The data-availability sequencing claim

1. **Plain-language restatement:** Don't run a tool that looks for patterns in your history until you actually have enough history for it to find anything.
2. **One assumption, and the failure mode if false:** Assumes a reader is generating daily notes at a roughly steady rate (near-daily) through Weeks 1–3. If a reader's work is bursty (heavy note-taking some weeks, none in others), they might hit Week 3 with far fewer than 15–21 usable daily notes, and brag-spotter / the weekly review will still feel sparse exactly as the chapter describes for a "first run," just later than expected.
3. **Ground truths required:** (a) pattern-finding tools like brag-spotter genuinely need a minimum volume of source material to produce non-trivial output; (b) daily notes are actually being created consistently enough by Week 3 to hit that volume; (c) the three-week delay doesn't cost so much value that running the tools earlier (even on sparse data) would have been better practice regardless of output quality.
4. **Rebuilt in plain language, no book branding:** A pattern-detector needs patterns to detect; running it on a near-empty dataset just teaches you that it needs more data, which you already knew.
5. **Boundary case:** A reader who starts the book already possessing months of pre-existing journal or note history (imported into `_archive/` per the Chapter 2 migration path) could reasonably run brag-spotter against that archived material in Week 1, since the data-availability condition is already satisfied even though the "15–21 daily notes from this vault" framing assumes building that history from scratch.

## Assignment 4 — The tool-choice-by-context claim

1. **Plain-language restatement:** Pick the version of the tool that matches where you already spend your day, not the version that sounds most advanced.
2. **One assumption, and the failure mode if false:** Assumes a reader's daily work context is stable and singular (either mostly-editor or mostly-terminal). A reader who genuinely splits their day evenly between an IDE and a terminal gets no clear answer from this rule, and the "pick by where your real work happens" criterion simply doesn't resolve for them.
3. **Ground truths required:** (a) both the terminal path and the Claudian path genuinely offer equivalent underlying capability (same `.claude/` conventions, same hooks/skills/subagents); (b) switching between them later is actually low-cost, as the chapter claims; (c) a reader can accurately self-assess "where their real work happens" rather than defaulting to whichever tool feels more novel.
4. **Rebuilt in plain language, no book branding:** If two options do the same job and switching later is nearly free, pick based on habit and context, not on hype.
5. **Boundary case:** A reader on a team that has already standardized on one interface for other tooling reasons (e.g., the whole team uses an IDE-embedded assistant panel for a different tool, and consistency across tools matters for onboarding) might reasonably override the personal-context rule in favor of an organizational-consistency rule the chapter doesn't account for, since the chapter's framing assumes an individual reader making an individual choice.

## Assignment 5 — The "stop tweaking the schema" claim

1. **Plain-language restatement:** Once your basic setup works, stop redesigning it and only add new pieces when you've proven, by repetition, that you actually need them.
2. **One assumption, and the failure mode if false:** Assumes a reader's underlying work is itself stable enough by Week 4 that the schema built around it will keep fitting. A reader who changes roles, teams, or workflow substantially after Week 4 (a realistic case for anyone in a fast-moving job) would find the "let it stabilize" advice actively wrong, since their CLAUDE.md schema needs to track a genuinely changed situation, not just a reader's shifting preferences.
3. **Ground truths required:** (a) most schema churn after a working system is in place comes from preference-tweaking rather than genuine need; (b) the "third repeated prompt" threshold is a reliable enough signal of genuine recurring need, rather than noise; (c) a stable schema has lower maintenance cost than a frequently-revised one, and that cost difference matters more than the marginal benefit of continuous tuning.
4. **Rebuilt in plain language, no book branding:** Resist fiddling with a system that already works; wait for real, repeated evidence before adding anything new, and treat tweaking for its own sake as a cost, not free improvement.
5. **Boundary case:** A reader whose actual job responsibilities change substantially (a promotion, a role switch, a new team) between Week 4 and the following months is the clearest case where "stop tweaking" stops being good advice, since the schema was built around a work shape that no longer reflects reality; the chapter's own first-principles claim (treat deletion/archiving as reversible, schema changes as rare) doesn't anticipate external life changes invalidating the schema's premises, only internal preference drift.

---
Chapter note: [[Chapter 12 - Ship the Next 30 Days]]
