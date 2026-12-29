---
title: "Lecture 1 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture1]
---

# Lecture 1 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 1 - First-Principles Assignments - Answers]].

## Assignment 1 — Scalable speedup
Claim to interrogate: **"Adding more computers to a system proportionally increases its performance."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about workloads, shared resources, or coordination that would have to hold for this claim to be true.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology ("scalable speedup," etc.).
5. Find the boundary — describe one realistic situation where adding more computers would *not* help, or would even make things worse.

## Assignment 2 — Strong consistency's cost
Claim to interrogate: **"A distributed store should always offer strong consistency, since it's the 'correct' behavior for any reasonable application."**
1. Restate this claim in one sentence, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths — what has to be physically or practically true for strong consistency to be achievable at a given cost.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — name a realistic kind of operation where this claim would stop making sense, and explain why.

## Assignment 3 — Fault tolerance via replication
Claim to interrogate: **"Having two replicas of your data makes your system fault-tolerant."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what the lecture says can go wrong if both replicas aren't truly independent).
3. Identify the ground truths about failure probability and correlation that this claim quietly relies on.
4. Rebuild the argument in your own words.
5. Find the boundary — a realistic deployment choice that would silently undermine this claim's truth.

## Assignment 4 — MapReduce's parallelism guarantee
Claim to interrogate: **"MapReduce can safely run your Map function on any number of machines, in any order, without changing the result."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about what kind of function a Map function must be for this claim to hold.
4. Rebuild the argument from that ground truth.
5. Find the boundary — describe a Map function that would violate this claim's assumption, and what would go wrong if you ran it anyway.
