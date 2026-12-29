---
title: "Lecture 9 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture9]
---

# Lecture 9 — First-Principles Assignments

No answers here — see [[Lecture 9 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — The optimizer-trustworthiness claim
Claim: "If your optimizer raises your metric score, your system has gotten genuinely better."

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about optimization processes, about metrics as proxies) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words: when does "score went up" actually mean "got better," and when does it not?
5. Find one realistic situation (not necessarily from the lecture) where this claim would fail.

## Assignment 2 — Weight optimization as "strictly more powerful"
Claim: "Weight optimization is strictly more powerful than context optimization, so you should prefer it whenever you're able to."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what "able to" is hiding).
3. What would have to be true about access, compute, and data for this claim to actually be good practical advice, not just true in some abstract limit?
4. Rebuild the argument: in what sense might weight optimization be "more powerful," and why doesn't that settle the practical question?
5. Find a realistic situation where following this advice literally would be a mistake.

## Assignment 3 — Pareto-frontier candidate selection
Claim: "Keeping multiple Pareto-optimal prompts, instead of just the single highest-scoring one, is a better way to search for good prompts."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about the devset's tasks (their diversity, their difficulty) for Pareto-frontier filtering to actually help, versus just adding overhead?
4. Rebuild the argument from the ground up: why would keeping a "worse on average" prompt ever be the right call?
5. Find a boundary case — a devset or task distribution — where Pareto-frontier filtering would stop being useful or would actively mislead the search.

## Assignment 4 — On-policy sampling as the key ingredient
Claim: "The reason on-policy distillation outperforms SFT is that it uses on-policy sampling."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about reward density and sampling source would have to hold for this claim to be the *correct* explanation (as opposed to a different explanation, like reward density, doing the real work)?
4. Rebuild the argument: using the lecture's own comparison table (SFT vs. RL vs. on-policy distillation), isolate which variable — sampling policy or reward density — each of SFT's and RL's individual weaknesses is actually attributable to.
5. Find the boundary: is on-policy sampling alone (without dense reward) sufficient to get on-policy distillation's benefits? What does the lecture's own three-way comparison table suggest about this?

## Assignment 5 — Agents as optimizers
Claim: "Letting an agent optimize itself (Darwin Gödel Machine, meta-harness, auto-research) is just a more convenient version of the optimization methods earlier in the lecture, not a fundamentally different approach."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about *what varies* and *who decides what varies* for self-optimizing agents to be meaningfully different from GEPA/GRPO, rather than just automation layered on top of them?
4. Rebuild the argument: what, specifically, can a self-modifying agent (editing its own harness code) do that GEPA (editing only prompt text) structurally cannot?
5. Find the boundary: is there a point at which "agent as optimizer" collapses back into being just another instance of "run variants, score them, keep what works" — the same core pattern as every other method in this lecture?
</content>
