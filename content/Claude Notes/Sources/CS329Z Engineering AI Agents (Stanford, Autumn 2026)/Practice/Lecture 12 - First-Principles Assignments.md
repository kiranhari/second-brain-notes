---
title: "Lecture 12 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture12]
---

# Lecture 12 — First-Principles Assignments

No answers here — see [[Lecture 12 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — The comparable-score claim
Claim: "A benchmark score is an objective, comparable measurement of model capability."

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about evaluation protocols, about what a score actually is a function of) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words: when does "Model X scored Y% on Benchmark Z" actually support a comparison, and when does it not?
5. Find one realistic situation (not necessarily from the lecture) where this claim would fail.

## Assignment 2 — Harder is better
Claim: "Making a benchmark harder always makes it a better benchmark."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what "better" is quietly assuming stays fixed).
3. What would have to be true about the relationship between difficulty and realism for this claim to hold in general?
4. Rebuild the argument: in what sense can difficulty and the properties in the lecture's seven-property list pull apart, using Yang's own CodeClash self-critique as a concrete anchor?
5. Find a realistic situation where following this advice literally would produce a worse benchmark.

## Assignment 3 — Durability as a solved problem
Claim: "Once a benchmark adopts a durability strategy (private split, freshly authored tasks, or a live refreshed index), it is protected from contamination."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about the permanence of privacy, freshness, or recency for this claim to be accurate rather than merely delaying the problem?
4. Rebuild the argument from the ground up: for each of the three strategies, identify specifically what eventually breaks the protection.
5. Find the boundary: is there a version of any of these three strategies that the lecture's own framing suggests would be genuinely permanent, rather than merely delaying?

## Assignment 4 — Harness-independence
Claim: "A model's 'true' capability on a benchmark is independent of which harness was used to evaluate it."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about how harnesses mediate a model's access to tools, memory, and action space would have to hold for this claim to be correct?
4. Rebuild the argument: using the lecture's own mini-SWE-agent vs. Claude Code vs. OpenCode example, explain why "capability" as actually measured by any benchmark is inseparable from the harness through which it's expressed.
5. Find the boundary: is there any sense in which something harness-independent could still be measured, even granting that raw benchmark scores are not harness-independent?

## Assignment 5 — Elo benchmarks as the inevitable endpoint
Claim: "As models get more capable, competitive/Elo-based benchmarks will eventually replace static ground-truth benchmarks entirely."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about every task domain for this claim to hold universally, rather than just for domains where human-ceiling saturation is a real risk?
4. Rebuild the argument: using the lecture's own exam-benchmark lineage (section 3) and SWE-bench's generational-replacement pattern (section 14) as contrasting cases, identify which kinds of tasks are most and least likely to need Elo-style replacement.
5. Find a boundary case — a task domain or benchmark purpose — where static ground-truth grading would remain preferable even if models become superhuman at the task.
