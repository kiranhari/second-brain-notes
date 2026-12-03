---
title: "Chapter 11 - Exercises - Answers"
tags: [book-notes, claude-code, obsidian, ai-memory, practice]
---

Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]

# Chapter 11 - Exercises - Answers

1. **Run the diagnostic.** There is no single correct numeric answer since this depends on the reader's actual vault, but a complete answer reports all five: dead-link count (threshold 5), inbox items older than 7 days (threshold 3), stale `projects/` subfolders untouched 30+ days (threshold 2), cross-linker missing-link suggestions (threshold 10), and CLAUDE.md days-since-modified (threshold 90). A good answer also states the resulting fix plan for anything that crossed threshold, matching the chapter's own "name the fix in the question" logic.

2. **Which failure mode hits first.** A strong answer reasons from the reader's own usage pattern rather than picking at random: a reader who renames notes often and writes quickly will hit dead-link accumulation first (it's purely mechanical and grows with edit volume); a reader who is inconsistent about which folder new notes go into will hit schema decay first; a reader handling client or sensitive material will hit the privacy question immediately, on day one, not gradually; and a reader who front-loads complexity (subagents and automation before using the basics) is the classic abandonment-trigger-one case. The exercise is testing whether the reader can map the chapter's four modes onto their own actual habits, not memorize an order.

3. **CLAUDE.md privacy policy statement.** A good answer is short, concrete, and actionable, for example: "Project notes, public-facing writing drafts, and general reference material are fine to process with Claude Code. Client contracts, personal financial notes, and anything under an NDA stay in a separate `personal-private/` vault that is never opened with Claude Code, per Chapter 11's recommended split." The key grading criterion is that it actually draws a line between two categories, rather than staying vague ("be careful with sensitive stuff").

4. **Week-one-to-week-two payoff plan.** Should mirror the chapter's own fix for Trigger Three: in week one, capture aggressively into `_inbox/` (meeting notes, decisions, even half-formed thoughts) and process that inbox nightly into `projects/<name>/decisions.md` files — the processing step is what makes week two possible, since there's nothing for Claude to recall if nothing was filed. In week two, the test question should be something the reader could not otherwise remember without opening the vault — e.g., "what did we decide about the vendor contract two weeks ago?" — so that Claude's correct answer is a visible, felt moment, not a trivial lookup.

5. **Early-warning signals per trigger.** Trigger one (over-engineering): check whether more than one new piece of automation (a subagent, a hook, a vector DB) got added in the same week the vault was built — that's the signal, present on day one, not day twenty-one. Trigger two (no daily ritual): by week three, check whether `_inbox/` has any unprocessed items older than a few days, or whether `/daily` has actually run every weekday — a gap here predicts the trigger firing soon. Trigger three (no payoff): check whether, by the start of week three, the reader can recall one specific instance of Claude surfacing something they'd forgotten — if the answer is no, the abandonment trigger is already active, not just a future risk.

6. **Schema-review skill outline.** The chapter's own five steps, as a command outline, are: (1) walk `projects/` and prompt active-vs-archive per subfolder using the two-week-touch rule; (2) walk `_inbox/` and prompt route-or-archive for anything older than seven days; (3) walk `people/` and prompt archive for anyone untouched in 90 days; (4) check `CLAUDE.md`'s modification date and prompt an update pass if over three months; (5) re-run the dead-link checker from Failure Mode One. A reader's own outline is correct if it preserves this order (projects → inbox → people → CLAUDE.md → links) since the chapter frames the order itself as valuable ("walks you through the order so you don't skip steps"), even if the reader adds an extra step (e.g., a "tags audit") — that addition should be flagged explicitly as an extension beyond the book's text, not presented as part of the source material.

---
Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
