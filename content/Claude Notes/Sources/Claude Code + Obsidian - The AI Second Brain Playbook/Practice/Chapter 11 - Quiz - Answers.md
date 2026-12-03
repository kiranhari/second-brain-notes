---
title: "Chapter 11 - Quiz - Answers"
tags: [book-notes, claude-code, obsidian, ai-memory, practice]
---

Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]

# Chapter 11 - Quiz - Answers

## Medium

**M1. Correct: C — Schema decay.**
Schema decay is one of the four failure modes this chapter names as emerging from months of use. A, B, and D are all explicitly named in the chapter's opening as problems "addressed elsewhere" (A and B from Chapters 5-6, D from Chapter 1), not as this chapter's subject.

**M2. Correct: B — Fifteen to fifty.**
The chapter states this range directly for three months of normal, unmaintained use. A is too low (that would understate the accumulation the chapter describes), C is too high (not supported by the text), and D is wrong because the chapter is explicit that the count grows with time, not stays flat.

**M3. Correct: C — It has been touched within the last two weeks.**
This is the chapter's literal definition of "active" in the schema review. A and D describe plausible-sounding but unstated criteria; B (creation date) is the wrong axis — the review cares about recent activity, not age.

**M4. Correct: B — More than three files older than seven days.**
This is the diagnostic's exact stated threshold. A, C, and D all misstate either the count or the day-window given in the text.

**M5. Correct: C — Vault files are local at rest; content Claude reads in a session is sent to Anthropic's API.**
This is the chapter's own precise framing, quoted directly. A and B are both oversimplifications that collapse the two distinct questions the chapter insists on keeping separate. D is false — any file content Claude reads, not just hook scripts, travels to the API during a session.

**M6. Correct: B — Use a local model such as Ollama for that content instead of Claude Code.**
The chapter names Ollama with a chat-capable model, combined with the Copilot panel from Chapter 10, as the recommendation for content that must never touch Anthropic's API. A, C, and D are not solutions the chapter proposes.

**M7. Correct: B — No daily ritual.**
This is Trigger Two of the three named abandonment triggers. A, C, and D are not mentioned anywhere in the chapter as abandonment causes.

## Hard

**H1. Correct: B — A Reddit user, u/houska1, on a 150-upvote ObsidianMD thread.**
The quote is directly attributed to u/houska1 on that thread. A (McLemore) is the source for the "considerate garden" complaint about schema decay, not dead links; C (@sharbel) is the abandonment-quote source; D is incorrect since the complaint is attributed to a reader, not the author.

**H2. Correct: B — A weekly cross-linker subagent run plus a monthly dead-link checker script.**
This is the chapter's literal two-part fix. A, C, and D are all fabricated alternatives not present in the text.

**H3. Correct: B — Structural drift, warranting an hour reviewing the suggestions.**
This is the diagnostic's stated consequence and action for crossing the ten-suggestion threshold. A, C, and D are not supported by the text.

**H4. Correct: B — Keep it in a separate vault never opened with Claude Code, alongside a main vault for everything else.**
This is the chapter's explicit "practical compromise" recommendation, including the `personal-private/` and `work/` vault example. A, C, and D are not proposed anywhere in the chapter.

**H5. Correct: B — `/daily` every morning plus a Friday `/weekly-review`.**
The chapter names this combination explicitly as "the one ritual that prevents abandonment most reliably." A, C, and D are not stated in the text.

**H6. Correct: C — It walks the user through the five review steps interactively, without making the archive/active decisions for them.**
The chapter is explicit that the skill "doesn't do the work for you... but it walks you through the order so you don't skip steps." A contradicts this directly; B understates the five-step scope; D is not stated — the calendar invite and the skill are presented as complementary, not as replacements for each other.

## Very Hard

**V1. Correct: B — About six hours per year.**
The chapter states this figure directly as the combined annual cost of the monthly diagnostic and quarterly schema review. A, C, and D are not supported by the arithmetic the chapter gives (20 minutes × 12 months plus 60 minutes × 4 quarters is close to six hours).

**V2. Correct: B — The skeptic-reset and $600-DIY trap from Chapter 1.**
The chapter's opening paragraph explicitly lists this, alongside CLAUDE.md drift (Ch. 5) and context blowout (Ch. 6), as scoped elsewhere. A, C, and D are all failure modes this chapter directly covers as its own subject matter.

**V3. Correct: C — Claude answering a specific question correctly by reading a decisions file the user processed earlier.**
This is the precise moment the chapter describes as making the vault "load-bearing." A, B, and D describe setup milestones, not the payoff moment the chapter is pointing to.

**V4. Correct: B — u/houska1 — dead links; u/ubermonkey — privacy.**
This matches the chapter's attributions exactly. A reverses the pairing; C and D misattribute the abandonment quote (which belongs to @sharbel) and mix up which user said what.

**V5. Correct: B — Not avoidable, but manageable via a recurring review.**
This is the chapter's own verbatim framing. A and C contradict the text directly; D is false since the cross-linker subagent addresses dead links, not schema/folder drift.

**V6. Correct: B — The rituals become habits and the system becomes self-sustaining.**
The chapter states this directly as what happens after the first four weeks of discipline. A is a plausible-sounding but incorrect overcorrection (the chapter does not say to drop the rituals, only that they stop requiring active discipline); C and D are not stated anywhere in the text.

---
Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
