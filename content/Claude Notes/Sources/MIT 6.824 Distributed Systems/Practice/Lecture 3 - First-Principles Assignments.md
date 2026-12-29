---
title: "Lecture 3 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture3]
---

# Lecture 3 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 3 - First-Principles Assignments - Answers]].

## Assignment 1 — Weak consistency as an acceptable tradeoff
Claim to interrogate: **"It's fine for a storage system to sometimes return duplicate or inconsistent data, as long as it's faster than a strongly consistent alternative."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — what has to be true about the *application* using the storage system (not the storage system itself) for this tradeoff to actually be a good deal.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terms ("weak consistency," "record append," etc.).
5. Find the boundary — describe one realistic application for which this claim would be actively dangerous, not just inconvenient.

## Assignment 2 — The single master
Claim to interrogate: **"A single, unreplicated master is a reasonable design choice for a huge distributed storage system."**
1. Restate this claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about failure rates, memory limits, and request volume that determine whether a single master can actually keep up.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — name the specific resource(s) that, per the lecture's own retrospective, eventually ran out, and explain why a single master was fundamentally unable to avoid this outcome just by adding more hardware.

## Assignment 3 — The lease mechanism and split brain
Claim to interrogate: **"The lease mechanism prevents split brain by detecting when the old primary has actually failed."**
1. Restate the claim plainly — and notice carefully whether it's actually describing what the lease does.
2. Name one assumption hidden in this claim's framing, and argue what happens if you examine it closely (hint: does the lease require detecting anything?).
3. Identify the ground truth about asynchronous networks that this mechanism is actually built around.
4. Rebuild a corrected version of the claim in your own words.
5. Find the boundary — describe a timing/clock assumption this mechanism quietly depends on, and what would go wrong if that assumption failed.

## Assignment 4 — The master/chunkserver split
Claim to interrogate: **"Separating 'who knows where data is' (the master) from 'who actually stores the data' (chunkservers) is just an implementation detail — the same guarantees could be achieved with a single kind of server doing both jobs."**
1. Restate the claim plainly.
2. Name one assumption this claim depends on.
3. Identify the ground truth about the relative *size* and *access pattern* of metadata versus data that the lecture's design implicitly relies on.
4. Rebuild the argument for (or against) the claim from that ground truth.
5. Find the boundary — describe a workload or scale at which this separation would stop paying for itself, if any, per the lecture's own retrospective.
