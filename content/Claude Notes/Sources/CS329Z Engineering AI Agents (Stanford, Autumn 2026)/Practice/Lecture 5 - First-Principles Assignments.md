---
title: "Lecture 5 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture5]
---

# Lecture 5 — First-Principles Assignments

No answers here — see [[Lecture 5 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — The spectrum-of-agency claim
Claim: "The spectrum of agency (model → workflow → agent) is a meaningful engineering distinction, not just a teaching metaphor."

1. Restate this claim in one sentence, with no jargon from the lecture (no "control flow," no "agentic").
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about code, about neural networks, about determinism) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words, from those ground truths, without using the lecture's own terminology.
5. Find one realistic situation where this distinction would stop being useful or would give you the wrong advice.

## Assignment 2 — The optimizer-trustworthiness claim
Claim: "If a DSPy optimizer raises your metric score, your system has gotten better."

1. Restate this claim in one sentence.
2. Name one assumption it depends on.
3. What ground truths about metrics, proxies, and optimization processes would have to hold for this claim to be true?
4. Rebuild the argument in plain language — when does "score went up" actually mean "got better," and when does it not?
5. Find a boundary case (a realistic metric design) where this claim would fail.

## Assignment 3 — "Keep it simple" (workflow over agent)
Claim: "You should prefer a workflow over an agent whenever possible."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what "possible" is doing in that sentence).
3. What has to be true about a task for a workflow to actually be able to handle it?
4. Rebuild the argument: why does fixing the steps in code instead of letting the model decide actually buy you anything?
5. Find a realistic task where this advice would backfire if followed too literally.

## Assignment 4 — Framework composability
Claim: "DSPy and LangGraph solve the same problem, so picking one is mostly a matter of taste."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about what DSPy's optimizers do and what LangGraph's state/nodes/edges do for this claim to hold?
4. Rebuild the argument from the ground up: what, specifically, does each tool actually add that the other doesn't?
5. Find the boundary — a situation where "pick one, it doesn't matter much" would be actively bad advice.

## Assignment 5 — Durable orchestration and reliability
Claim: "Adding Temporal (or an equivalent durable-execution system) to an agent pipeline makes the pipeline more reliable."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about retries, determinism, and failure modes would have to hold for this claim to be fully true, not just partly true?
4. Rebuild the argument: under what conditions does automatic retry actually fix a failure, versus just repeating it?
5. Find a realistic boundary case where adding Temporal would not actually improve, or could even worsen, reliability.
