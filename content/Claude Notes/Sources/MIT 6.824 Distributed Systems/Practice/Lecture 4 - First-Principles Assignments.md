---
title: "Lecture 4 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture4]
---

# Lecture 4 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 4 - First-Principles Assignments - Answers]].

## Assignment 1 — "Replication protects you against failures"
Claim to interrogate: **"Replicating a server protects you against failures."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about failure types and failure independence that would have to hold for this claim to be true.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology ("fail-stop," "RSM," etc.).
5. Find the boundary — describe one realistic situation where replicating a server would *not* actually protect you, despite appearing to.

## Assignment 2 — "A failover scheme can be anomaly-free"
Claim to interrogate: **"A well-designed failover scheme can guarantee that clients never observe any anomaly during a primary-to-backup cutover."**
1. Restate this claim in one sentence, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths — what has to be physically or practically true about communication delay for this claim to be achievable at zero cost.
4. Rebuild the argument in plain language, independent of the lecture's own terms (output rule, logging channel, etc.).
5. Find the boundary — name the specific moment (relative to when output is released) where an anomaly becomes possible no matter how carefully the system is designed.

## Assignment 3 — "The output rule makes the system anomaly-proof"
Claim to interrogate: **"Because VMware FT enforces the output rule, clients can never observe an inconsistent or duplicate result."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what the lecture says actually happens to the client when the backup catches up and re-executes the last request).
3. Identify the ground truth about what the output rule *actually* guarantees versus what a reader might assume it guarantees.
4. Rebuild the argument in your own words, being precise about the difference between "no anomaly ever occurs" and "any anomaly that occurs is one a lower layer can absorb."
5. Find the boundary — describe a hypothetical transport layer (unlike TCP) under which the output rule's guarantee would no longer be enough to protect the client.

## Assignment 4 — "Replicating the whole machine is strictly safer than application-level replication"
Claim to interrogate: **"Because VMware FT replicates everything — all memory and registers — rather than just application-level state, it must be a strictly safer/more complete fault-tolerance mechanism than something like GFS's chunk-table replication."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about what kinds of divergence machine-level replication can and cannot prevent (hint: consider section 1/section 2 of the note — what replication of any kind cannot cover).
4. Rebuild the argument from that ground truth, in your own words.
5. Find the boundary — name a concrete failure mode that machine-level replication (VMware FT) is *equally* vulnerable to as application-level replication (GFS), despite replicating "everything."
