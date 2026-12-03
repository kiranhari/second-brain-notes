---
tags: [practice, quiz, answers]
---
# Chapter 8 — Quiz — Answers

See questions: [[Chapter 8 - Quiz]]

## Medium
1. **B. Local embeddings** — explicitly stated as the mechanism; A/C/D describe different, unrelated technologies.
2. **B. n8n** — named repeatedly and specifically as the free, self-hosted platform used for all three capture automations.
3. **B. Synthesizing/summarizing once the relevant notes are already identified** — the book's own stated division of labor; A describes Smart Connections' strength instead.
4. **B. A few cents per month** — the book's explicit estimate for personal-vault usage. The others are invented figures.
5. **B. The vault stops sounding like you** — the chapter's central warning, distinct from cost (A), stability (C), or length (D), none of which the chapter frames as the core risk.

## Hard
1. **C. The Weekly Note, before the user's own review session** — explicitly described as being written in automatically ahead of the Sunday review. A, B, D don't match the described workflow.
2. **B. Smart View passively surfaces related notes as you write; Smart Chat answers direct natural-language questions** — the stated functional split between the two interfaces of the same plugin. A is false (they're genuinely different); C and D are fabricated distinctions.
3. **B. Ollama already runs for an existing project, so no new infrastructure is needed** — this is the vault-specific synergy flagged in the Deeper Commentary section, not a general claim about Ollama being required or inherently more accurate (which rules out A and D). C is false and unrelated.
4. **B. Explicitly set `OLLAMA_HOST` to expose it beyond loopback** — confirmed community-research fact: Ollama binds to 127.0.0.1 by default and requires a deliberate configuration change to be network-reachable. A is the opposite of the real default; C and D are fabricated.
5. **B. It's reserved for the user's own reaction, explicitly not pre-filled** — stated directly in the template description ("add your own reaction here"). A contradicts the whole point of the section; C and D are fabricated.

## Very Hard
1. **B. Editing an old note updates its modified-time, so it may get pulled into the "this week" summary even though its core content is old** — a real, non-obvious consequence of using `file.mtime` (modification time) as the filter rather than creation time; this isn't stated explicitly in the book but follows directly from how the n8n workflow is described (reads notes "modified in the past 7 days"). A, C, D don't follow from the described mechanism.
2. **B. Vigilance about critically evaluating the summary tends to drop as the automation proves reliable over months, risking uncritical anchoring on a wrong pattern** — this is the exact boundary condition surfaced in this chapter's First-Principles Breakdown section. A, C, D are unrelated fabrications.
3. **B. AI summarization can make it easier to feel like you've "processed" a source without ever writing the effortful original permanent note** — this is the compounding risk flagged in the Deeper Commentary section, connecting Chapter 4's bottleneck to Chapter 8's convenience tools. A dismisses a real connection; C inverts the actual relationship; D is a false restriction.
4. **B. It translates into a concrete question you can ask of any specific note** — the metaphor is testable precisely because it reduces to a checkable question about voice and authorship per note, not because it's measurable by a tool (ruling out D) or purely poetic (ruling out A) or requiring outside expertise (ruling out C).
5. **B. The book's "writing builds understanding" warning applies with extra force, since even more of the vault's current content is AI-authored commentary** — this is the explicit point made in the "You're already living this chapter, one level up" callout in the chapter note. A, C, D all overstate or misapply the implication.
