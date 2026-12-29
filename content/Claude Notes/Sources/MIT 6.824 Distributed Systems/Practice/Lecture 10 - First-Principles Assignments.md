---
title: "Lecture 10 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture10]
---

# Lecture 10 — First-Principles Assignments

No answers here — see [[Lecture 10 - First-Principles Assignments - Answers]].

### Assignment 1 — Log records instead of full pages
1. Restate, in one jargon-free sentence, the claim: "shipping only log records instead of full data pages is the main source of Aurora's performance win."
2. Name one assumption this claim depends on.
3. What are the ground truths (about the relationship between a change's actual content and the storage unit it lives inside) that make this true?
4. Rebuild the argument in your own words, without using the words "log" or "page."
5. Find a realistic situation where this advantage would shrink or disappear.

### Assignment 2 — Quorum overlap (R+W>N) for raw data, not log consensus
1. Restate the claim: "requiring R+W>N guarantees a reader always sees the most recent write."
2. Name one assumption this claim depends on (hint: think about what has to be true about how writes are tagged).
3. What are the ground truths about counting/arithmetic that make the overlap guarantee hold?
4. Rebuild the argument in your own words, explaining specifically why version numbers — not majority voting — are the correct way to resolve which returned value is current.
5. Find the boundary: is there a realistic operational situation where N itself could become ambiguous or contested, breaking the guarantee? (Hint: think about what happens during reconfiguration of the replica set.)

### Assignment 3 — Why Aurora's database reads skip the quorum
1. Restate the claim: "the Aurora database server doesn't need to do a quorum read for an ordinary page access."
2. Name one assumption this claim depends on.
3. What are the ground truths about what information the database server already has, and why that information is trustworthy, that make this work?
4. Rebuild the argument in your own words.
5. Find the boundary: under what condition does Aurora's database server fall back to doing a quorum read after all, and why does that specific condition break the assumption you named in step 2?

### Assignment 4 — Parallel re-replication scales with disjoint machine pairs, not data volume
1. Restate the claim: "re-replicating a crashed storage server's lost data takes roughly 1/N the time if you can split it into N independent, disjoint-pair transfers."
2. Name one assumption this claim depends on.
3. What are the ground truths about network bandwidth and machine independence that make this true?
4. Rebuild the argument in your own words, without using the word "parallel."
5. Find the boundary: what happens to this speedup if two of the "disjoint" segment-copy jobs actually end up sharing a network bottleneck (e.g., the same top-of-rack switch)?
