---
title: "Lecture 13 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture13]
---

# Lecture 13 — First-Principles Assignments

No answers here — see [[Lecture 13 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — The interchangeable-judge claim
Claim: "An LLM judge can be trusted the same way a trained reward model can, because both are 'language models evaluating text.'"

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about training data, artifact type, and task scope) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words: using the lecture's own three-phase lineage (G-Eval → reward models → agent-as-a-judge), explain why trust doesn't transfer cleanly between phases.
5. Find one realistic situation where this claim would fail.

## Assignment 2 — Unit tests as strictly inferior
Claim: "Unit tests are strictly worse than LLM-as-a-judge because they're more rigid."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what "better" is quietly assuming matters most).
3. What would have to be true about the relationship between rigidity and reliability for this claim to hold in general?
4. Rebuild the argument: using ProgramBench's abstraction-level trick (section 4) and the lecture's own bias findings (section 11), explain what rigidity actually buys that flexibility gives up.
5. Find a realistic situation where following this claim literally would produce a worse evaluation setup.

## Assignment 3 — Averaging as the honest default
Claim: "Reporting the plain average across rollouts is always the fairest, most honest way to summarize a model's performance on a task."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about the task's reward structure (binary vs. continuous, one-shot-matters vs. reliability-matters) for averaging to actually be the most informative summary?
4. Rebuild the argument from the ground up: using the lecture's own 5-rollout mixed-success example (section 3), show how pass@k, pass^k, and the average can each tell a different story from the same raw data.
5. Find the boundary: is there a task structure where the plain average genuinely is the most honest choice, and why?

## Assignment 4 — Validated-once, trusted-forever
Claim: "Once an LLM judge has been validated for position bias and length bias on one task, it can be trusted on any new task without re-validation."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about how biases arise (property of the judge model alone, vs. property of the judge-model-plus-task-plus-artifact-type combination) for this claim to hold?
4. Rebuild the argument: using the lecture's own trajectory-judging finding (section 10) as a concrete case, explain why validation on static text artifacts doesn't establish trust on a structurally different artifact type (multi-step trajectories).
5. Find the boundary: is there any sense in which bias-validation results *do* generalize across tasks, even if full trust doesn't transfer completely?

## Assignment 5 — Pairwise is the more reliable format
Claim: "Pairwise comparison (Chatbot-Arena-style A-vs-B) is a more reliable LLM-judging format than pointwise/rubric scoring, because comparing two things directly is an easier cognitive task than scoring one thing in isolation."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What empirical evidence, specifically, would need to exist for this claim to be more than a plausible-sounding intuition?
4. Rebuild the argument: using Yang's own stated position in the lecture ("I haven't seen clear evidence that one format is better") and the fact that pairwise comparison has its own documented bias (position bias) that pointwise scoring structurally cannot have (there's no "position" to be biased by when scoring one item), weigh the claim against the counter-evidence.
5. Find the boundary: is there a specific kind of downstream use (e.g., training data collection vs. leaderboard reporting) where one format has a genuine, defensible advantage over the other, even without a universal reliability winner?
