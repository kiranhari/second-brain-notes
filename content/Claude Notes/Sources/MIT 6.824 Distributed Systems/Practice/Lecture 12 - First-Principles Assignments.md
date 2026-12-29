---
title: "Lecture 12 - First-Principles Assignments"
tags: [book-notes, practice, mit-6824, lecture12, first-principles]
---

# Lecture 12 — First-Principles Assignments

Derive and defend this lecture's core claims from fundamentals, mirroring the first-principles breakdown in [[Lecture 12 - Distributed Transactions]]. No answers here — see [[Lecture 12 - First-Principles Assignments - Answers]].

## Assignment 1 — Serializability as a correctness contract
1. Restate, in one jargon-free sentence, what it means for a concurrent execution to be "serializable."
2. Name one assumption this definition depends on (hint: think about what "result" has to include for the definition to be checkable at all).
3. Identify the ground truths — the more basic facts about reads, writes, and ordering — that would have to hold for "serializable" to actually guarantee programmers can reason about their transactions as if nothing else were running.
4. Rebuild the argument for why serializability is useful, in your own words, without using the word "serializable" or "isolation."
5. Find the boundary: describe one realistic situation where a system could be serializable by this definition and yet still surprise or disappoint an application developer.

## Assignment 2 — Why two-phase locking's "hold until the end" rule is load-bearing
1. Restate the rule ("hold all locks until commit or abort") in one sentence, with no reference to "2PL" by name.
2. Name one assumption this rule depends on to actually produce correct (serializable) behavior.
3. Identify the ground truth about *when information becomes permanent* that makes early lock release dangerous specifically for a transaction that might still abort.
4. Rebuild, from those fundamentals, an explanation for why a transaction that releases a lock right after writing — but before it's sure it will commit — can let another transaction observe a value that, by the rules, never truly existed.
5. Find the boundary: is there any realistic case where releasing a lock earlier than "after commit or abort" would actually still be safe? What would have to be true about the transaction for that to hold?

## Assignment 3 — The structural source of 2PC's blocking
1. Restate, in one sentence with no protocol jargon, why a participant that has voted "yes" and is waiting for the coordinator's decision cannot safely do anything but wait.
2. Name the two specific pieces of information this participant is missing, and explain why *either one alone* would resolve its dilemma.
3. Identify the ground truth about how many entities are allowed to make the actual commit/abort decision in base 2PC, and explain why that number (not two, not "a majority") is the root cause of the blocking problem.
4. Rebuild the argument for why replicating the coordinator with Raft (as described in the lecture's closing minutes) reduces how *often* this problem bites, without eliminating the underlying logical dilemma from step 1-2.
5. Find the boundary: describe one concrete real-world constraint (e.g. a latency SLA, a cross-organization trust boundary) under which even a Raft-replicated coordinator's reduced-probability blocking would still be unacceptable, and name what guarantee you'd have to give up instead.

## Assignment 4 — Why 2PC and Raft are not "the same protocol with a different name"
1. Restate, in one sentence, the single most important structural difference between what 2PC's participants are doing versus what Raft's replicas are doing.
2. Name the assumption about participant interchangeability that Raft relies on, and that 2PC's participants explicitly violate.
3. Identify the ground truth about majorities (from your prior Raft lecture notes, if you have them) that explains why Raft can tolerate a minority of unreachable replicas, and explain precisely why the analogous move is *not* available to 2PC.
4. Rebuild, from those fundamentals, an explanation for why "wait for enough replies" means something fundamentally different in each protocol even though both involve a leader/coordinator waiting for responses.
5. Find the boundary: describe a hypothetical modification to 2PC's participant model (not the one in the lecture's "combined system") that *would* let it tolerate losing some participants without blocking — and explain what real guarantee it would have to sacrifice to get there.
