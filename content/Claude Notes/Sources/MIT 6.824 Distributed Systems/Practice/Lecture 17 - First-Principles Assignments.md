---
title: "Lecture 17 - First-Principles Assignments"
tags: [book-notes, practice, first-principles, mit-6824, lecture17]
---

# Lecture 17 — First-Principles Assignments (COPS, Causal Consistency)

No answers here — see [[Lecture 17 - First-Principles Assignments - Answers]]. Note: [[Lecture 17 - COPS Causal Consistency]]. Mirrors the note's own "First-principles breakdown" section — now it's your turn to do the derivation.

## Assignment 1 — On Claim 1: "Writes can be local with zero cross-datacenter wait, and still respect ordering."
1. Restate the claim in one sentence, with no COPS-specific jargon.
2. Name one assumption the claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts that would have to hold for the claim to be true.
4. Rebuild the argument from those ground truths, in your own words, without using the words "COPS," "dependency," or "causal."
5. Find the boundary — one realistic situation where this approach would stop working or backfire.

## Assignment 2 — On Claim 2: "Causal consistency is a genuinely useful middle ground between eventual consistency and linearizability."
1. Restate the claim in one sentence.
2. Name one assumption the claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths.
4. Rebuild the argument in your own words.
5. Find the boundary — a realistic situation where "causal consistency is enough" turns out to be false.

## Assignment 3 — On the context-collapse optimization (section 9)
1. Restate, in one sentence, what the optimization claims is always safe to do.
2. Name one assumption this optimization depends on (hint: think about what would have to be guaranteed about how remote shards process dependencies in order for dropping old context to be lossless).
3. Identify the ground truths that make the claim true.
4. Rebuild the argument from those ground truths in your own words.
5. Find the boundary — describe a (hypothetical) change to the system's delivery guarantees that would make this optimization unsafe.

## Assignment 4 — On last-writer-wins as a conflict-resolution policy
1. Restate the claim "last-writer-wins guarantees convergence" in one sentence, with no jargon.
2. Name one assumption it depends on.
3. Identify the ground truths that make convergence (not correctness of outcome, just convergence) provable.
4. Rebuild the argument in your own words.
5. Find the boundary — a realistic case where convergence is achieved but the *result* is still wrong from the application's point of view (this is explicitly different from finding a case where convergence fails).
