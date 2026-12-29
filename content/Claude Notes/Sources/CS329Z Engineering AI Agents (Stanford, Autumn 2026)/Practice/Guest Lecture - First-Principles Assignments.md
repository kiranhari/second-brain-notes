---
title: "Guest Lecture - First-Principles Assignments"
tags: [practice, first-principles, cs329z, guest-terminal-bench]
---

# Guest Lecture — First-Principles Assignments

No answers here — see [[Guest Lecture - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — Evaluation as the new source of truth
Claim: "Evaluation has replaced code-reading as the way we know what a piece of software can do."

1. Restate this claim in one sentence, with no jargon from the lecture.
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about determinism, about stochastic model calls inside a program) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words: why does inserting a model call specifically (as opposed to, say, just making the code longer or more complex) break the "read it and know" property?
5. Find a realistic situation where a program *contains* a model call but you could still, in practice, know what it does just by reading it.

## Assignment 2 — Verifier design as the highest-leverage activity
Claim: "If you're going to spend effort building an eval, spend it on the verifier's decision boundary, not on anything else."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what else competes for that effort).
3. What would have to be true about your existing task coverage and verifier quality for this to actually be the best use of your time, rather than just a generically good-sounding piece of advice?
4. Rebuild the argument: why does a flawed verifier cost you more, at scale, than a flawed task or a missing task?
5. Find a realistic situation where polishing the verifier further would actually be a worse use of time than adding new tasks.

## Assignment 3 — The separate-environment / separate-verifier isolation pattern
Claim: "Tearing down the agent's container before the verifier runs is a sufficient defense against verifier tampering."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about the artifact-transfer mechanism (how the artifact gets from the agent container to the verifier container) for this isolation to actually be airtight?
4. Rebuild the argument from the ground up: what specific attack does container teardown prevent, and what attack (if any) could still get through via the artifact itself?
5. Find the boundary: describe one scenario where this isolation pattern is necessary but not sufficient on its own.

## Assignment 4 — Benchmark generalization (the K-Prize-to-Terminal-Bench move)
Claim: "Generalizing a narrow benchmark format (like SWE-bench's GitHub-issue/PR/unit-test shape) into a maximally general one (like Terminal-Bench's 'any task, any verifier') is a strict improvement."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about task diversity and verification cost would have to hold for "more general" to actually mean "better," rather than just "different"?
4. Rebuild the argument: what does Terminal-Bench gain by generalizing, and what, if anything, does it lose or make harder compared to SWE-bench's narrower, more uniform format?
5. Find the boundary: describe a research question for which the *narrower*, more uniform SWE-bench-style format would actually be the better methodological choice.

## Assignment 5 — Semantic versioning as sufficient benchmark maintenance
Claim: "As long as you can re-grade existing trials without re-running agents, your benchmark's maintenance cost stays low forever, even as models keep improving and reward hacks keep appearing."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about the *kind* of changes needed (verifier-only vs. agent-facing) for this claim to hold, and what kind of change breaks it?
4. Rebuild the argument: using the lecture's own distinction between verifier-only patches and material instruction/environment changes, explain which category of fix this claim actually covers and which it doesn't.
5. Find the boundary: describe a realistic reward-hacking discovery that would force a full agent-facing re-run, defeating the claim's promise of permanently low maintenance cost.
