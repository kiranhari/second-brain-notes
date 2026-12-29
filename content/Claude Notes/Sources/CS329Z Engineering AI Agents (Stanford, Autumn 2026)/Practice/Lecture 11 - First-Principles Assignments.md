---
title: "Lecture 11 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture11]
---

# Lecture 11 — First-Principles Assignments

No answers here — see [[Lecture 11 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — Training only on successes is the safe default
Claim: "Training only on successful trajectories is the natural, safe default for fine-tuning an agent."

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about imitation learning, about sampling and distributions) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words: what does a success-only dataset actually teach the model, and what can it structurally never teach?
5. Find one realistic situation where following this "safe default" would actually produce a worse model than including some failures.

## Assignment 2 — Validity is sufficient for trainability
Claim: "A task being valid (well-specified, reliably verified) is sufficient to make it worth training on."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what "worth training on" is hiding with respect to the *current* model).
3. What would have to be true about a task's difficulty relative to a model's current capability for validity alone to guarantee learnability?
4. Rebuild the argument: in what sense are validity and learnability independent properties of a task, and why can a task be high on one and low on the other?
5. Find a boundary case where a perfectly valid task provides zero training value regardless of how long you train on it.

## Assignment 3 — Removing cheats should never hurt your score
Claim: "If your evaluation set is genuinely measuring task-solving ability, removing exploitable shortcuts (hard-coded test values, exposed Git history) should never cause the measured score to drop."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about how the model achieved its original score for this claim to be false?
4. Rebuild the argument from the ground up: why does SWE-Prime's own data show exactly this kind of score drop, and why is that the expected, informative outcome rather than a sign of a broken pipeline?
5. Find a boundary case where removing an apparent "cheat" could cause a legitimate score drop for a reason that is NOT reward hacking.

## Assignment 4 — Self-evolving curricula are safe by construction
Claim: "Because a self-evolving curriculum (like WebRL) automatically adapts the task pool to the model's current capability, it removes the need for a human to supervise what the model is actually learning."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about where new tasks come from (human-authored pool vs. model-generated) would have to hold for this automation to be trustworthy without human oversight?
4. Rebuild the argument using the lecture's own Q&A exchange about task-generation models potentially mimicking test-set tasks: what, specifically, does automatic difficulty-adaptation handle, and what does it leave completely unaddressed?
5. Find the boundary: describe a concrete failure mode where a self-evolving curriculum could silently drift into a degenerate or contaminated state without any explicit signal that something had gone wrong.

## Assignment 5 — Less data is always more efficient when it matches LIMI's result
Claim: "LIMI's result (1,000 specialized trajectories beating a 10,000-trajectory generalist mix) proves that smaller, carefully curated datasets are generally more efficient than larger ones for agent training."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about LIMI's evaluation benchmark for this result to generalize beyond LIMI's own reported numbers?
4. Rebuild the argument: separate what LIMI's result actually demonstrates (specialization vs. generalization tradeoff) from what it would need to demonstrate to support the broader "smaller is generally more efficient" claim.
5. Find the boundary: under what condition does the lecture's own head-to-head comparison say *more* data wins instead — and why is that not a contradiction of LIMI's finding?
