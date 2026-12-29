---
title: "Lecture 14 — First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture14]
---

# Lecture 14 — First-Principles Assignments

Derivation/assumption-challenging assignments, mirroring the note's own first-principles breakdown. See [[Lecture 14 - Optimistic Concurrency Control]]. Answers: [[Lecture 14 - First-Principles Assignments - Answers]].

Each assignment follows the same five-step shape: restate the claim plainly, name an assumption it depends on, identify the ground truths, rebuild the argument in your own words, and find a boundary where it breaks.

## Assignment 1 — "RDMA forces OCC"
Claim: "FaRM is forced into optimistic concurrency control because of its choice to use one-sided RDMA for reads."
1. Restate this claim in one sentence, using no jargon from the lecture (no "RDMA," "OCC," "pessimistic/optimistic" — describe the actual mechanisms in plain terms).
2. Name one assumption this claim depends on, and argue what would happen to FaRM's design if that assumption were false.
3. Identify the ground truths (the more basic facts about hardware, software, and protocols) that would have to hold for this claim to be true.
4. Rebuild the argument from those ground truths in your own words, without using FaRM's own terminology.
5. Find a realistic boundary condition — a situation, hardware change, or workload — where this claim would stop holding or would need to be revisited.

## Assignment 2 — "Serializability is preserved by comparing version+lock state, not by comparing values"
Claim: "FaRM's validation (re-checking an object's version number and lock bit at commit time) is sufficient to guarantee serializability, even for objects a transaction only read."
1. Restate the claim plainly.
2. Name one assumption this claim depends on (hint: think about what the version number is actually guaranteed to capture, and what it is not).
3. Identify the ground truths about what a version number does and does not tell you.
4. Rebuild, in your own words, why checking version+lock state (rather than, say, comparing the actual data values) is both necessary and sufficient for catching a conflicting write.
5. Find the boundary: is there a scenario (even a contrived one) where comparing version+lock state could still miss a real conflict, or falsely reject a safe transaction?

## Assignment 3 — "OCC trades wasted compute for wasted wait-time, and the trade is workload-dependent"
Claim: "Whether OCC (FaRM's approach) or pessimistic locking performs better is purely a function of the workload's contention level, not an inherent property of either scheme."
1. Restate the claim plainly.
2. Name one assumption this claim depends on (hint: think about whether "contention level" alone fully determines the outcome, or whether other workload properties matter too).
3. Identify the ground truths about what each scheme actually costs when a conflict occurs.
4. Rebuild the argument in your own words: under what conditions does each scheme's cost grow, and how do they compare?
5. Find the boundary: describe a workload where this claim's "it's purely about contention" framing breaks down — i.e., where some other factor (not contention level alone) determines which scheme wins.

## Assignment 4 — "FaRM's fault-tolerance model (F+1 replicas, one live replica suffices) is a deliberately weaker guarantee than Raft's majority requirement"
Claim: "FaRM's choice to require only one live replica (rather than a majority) is safe specifically because FaRM operates inside a single data center with a trusted configuration manager — the same choice would be unsafe in a wide-area, partition-prone setting like the one Raft is designed for."
1. Restate the claim plainly.
2. Name one assumption this claim depends on.
3. Identify the ground truths about what majority-based replication (Raft, Lecture 6) actually protects against, that "any one live replica is enough" does not.
4. Rebuild the argument: explain, from fundamentals, what could go wrong if FaRM's one-live-replica model were used across a wide-area network instead of within one data center.
5. Find the boundary: is there a failure scenario, even within a single data center, where FaRM's weaker guarantee could still cause a problem that Raft's majority-overlap guarantee would have prevented?
