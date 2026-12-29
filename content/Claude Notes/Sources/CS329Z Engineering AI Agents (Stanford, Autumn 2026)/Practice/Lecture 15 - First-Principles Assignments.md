---
title: "Lecture 15 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture15]
---

# Lecture 15 — First-Principles Assignments

No answers here — see [[Lecture 15 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — The capability-sophistication claim
Claim: "A more capable model needs a more sophisticated harness."

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about what a harness is actually compensating for) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words: using SWE-agent's 1.31%→12.47% jump and mini-SWE-agent's later simplicity as contrasting anchors, explain when harness sophistication does and doesn't track model capability.
5. Find one realistic situation where following this claim literally would lead you to over-engineer a harness unnecessarily.

## Assignment 2 — Harder benchmarks are always better benchmarks
Claim: "As models saturate a coding benchmark, the right response is always to make the same kind of task harder."

1. Restate the claim plainly.
2. Name one assumption behind it.
3. What would have to be true about the relationship between task difficulty and benchmark realism/discriminativeness for this claim to hold in general?
4. Rebuild the argument: using the lecture's own account of Terminal-Bench's shift from version 1 to version 4 (section 11), explain why broadening the *kind* of task was the path actually taken instead of simply escalating difficulty within the same task type.
5. Find a realistic situation where making a benchmark harder within the same task type would produce a worse benchmark, not a better one.

## Assignment 3 — Outcome rewards are strictly safer than process rewards
Claim: "Because process rewards can be gamed (per the documentation-padding example), coding RL should always use pure outcome rewards instead."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about outcome rewards specifically — that isn't equally true of process rewards — for this claim to be correct rather than just "both reward types can be gamed"?
4. Rebuild the argument from the ground up, using the lecture's own try/except reward-hacking example (which is a documented failure *of* outcome-based RL) as a counterweight.
5. Find the boundary: is there a realistic situation where a blended or partial process-reward signal would reduce overall reward hacking compared to a pure outcome reward, even granting the lecture's own caution about process rewards?

## Assignment 4 — The harness-absorption claim generalizes to any tool
Claim: "Any harness-level scaffolding (not just SWE-agent's specific three interventions) will eventually be absorbed into the model through enough post-training, making the harness unnecessary."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about training data diversity and task stability would have to hold for this claim to be true for *any* scaffolding, not just the three documented cases?
4. Rebuild the argument: distinguish, using the lecture's own capability-gap vs. training-distribution-gap distinction, which categories of scaffolding this claim plausibly applies to and which it plausibly does not.
5. Find a boundary case: describe a type of harness-level intervention where "the model will eventually absorb this" is not a safe assumption, and explain why.

## Assignment 5 — Proactivity is just a harder version of the same benchmark
Claim: "SWE-sweep (proactive bug-finding) is just a harder version of SWE-bench, solvable by the same kind of harness improvements that worked for SWE-bench."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about the relationship between problem statements and verification for this claim to hold?
4. Rebuild the argument: using [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]]'s task-formulation framework (problem statement, environment, verification), identify specifically which component changes qualitatively (not just quantitatively) when a problem statement is removed.
5. Find the boundary: is there a version of "harder SWE-bench" that would NOT require this qualitative change, and how does it differ from genuine proactivity as Yang frames it?
