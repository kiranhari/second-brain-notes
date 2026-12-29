---
title: "Lecture 8 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture8]
---

# Lecture 8 — First-Principles Assignments

No answers here — see [[Lecture 8 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — The "more agents, more work" claim
Claim: "Multi-agent systems are better than single-agent systems because more agents means more work gets done."

1. Restate this claim in one sentence, with no jargon from the lecture (no "orchestration," no "control flow").
2. Name one assumption this claim depends on.
3. What more basic, ground-truth facts (about the structure of the task, about coordination costs) would have to be true for this claim to hold?
4. Rebuild the argument in your own words, from those ground truths, without using the lecture's own terminology.
5. Find one realistic task where this claim would give you the wrong advice.

## Assignment 2 — Flat agents stay flat
Claim: "If a group of agents starts with no assigned hierarchy and no orchestrator, they will behave as equals throughout."

1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what changes between the *first* message and the *hundredth* message).
3. What ground truths about repeated interaction, shared incentives, and capability differences would have to hold for this claim to be true?
4. Rebuild the argument: under what conditions would flat starting conditions actually stay flat?
5. Find a boundary case — grounded in something the lecture actually describes — where flat starting conditions produced a non-flat outcome.

## Assignment 3 — Communication always helps coordination
Claim: "Giving two coordinating agents a channel to communicate will improve their joint success rate."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about what a message actually *guarantees* (versus what it merely *claims*) would have to hold for this claim to be true?
4. Rebuild the argument from the ground up: what has to be true about how an agent acts on another agent's message for communication to turn into coordination?
5. Find the boundary — a realistic case (grounded in the lecture's own benchmark evidence) where adding a communication channel did not fix, or barely dented, the underlying failure rate.

## Assignment 4 — Diversity from parallelism
Claim: "Running the same task through multiple independent agent instances gives you a diversity of approaches, the way asking several different human experts gives you diverse perspectives."

1. Restate the claim plainly.
2. Name one assumption behind it.
3. What would have to be true about how the underlying model samples responses for this claim to hold?
4. Rebuild the argument: when does parallel sampling actually produce diverse outputs, and when does it not?
5. Find a realistic boundary case, grounded in the lecture's own evidence, where this claim fails outright.

## Assignment 5 — Multi-agent cost is a fixed tax
Claim: "Multi-agent systems cost more than single-agent systems, so the cost difference is just a fixed tax you pay for using more agents."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What has to be true about *why* multi-agent systems cost more for this to be a "fixed tax" rather than a variable, design-dependent cost?
4. Rebuild the argument: which parts of multi-agent cost are unavoidable given any two separate agents, and which parts are a consequence of specific orchestration/communication choices?
5. Find the boundary — a specific design choice from the lecture that would make this "tax" either much smaller or much larger than a naive estimate would suggest.
