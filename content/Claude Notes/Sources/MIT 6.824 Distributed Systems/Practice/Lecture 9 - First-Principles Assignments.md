---
title: "Lecture 9 — First-Principles Assignments"
tags: [book-notes, practice, mit-6824, lecture9, first-principles]
---

# Lecture 9 — First-Principles Assignments

Derivation/assumption-challenging assignments mirroring the note's own first-principles breakdowns. No answers here — see [[Lecture 9 - First-Principles Assignments - Answers]]. Unit note: [[Lecture 9 - More Replication, CRAQ]].

## Assignment 1 — Chain replication's safety claim

1. **Restate the claim** "chain replication is linearizable" in one sentence, with no jargon from the lecture (no "head," "tail," or "commit").
2. **Name one assumption** this claim depends on, and argue what would happen to the claim if that assumption were false.
3. **Identify the ground truths** — the more basic facts about message ordering, delivery, and authority that would have to hold for the claim to be true.
4. **Rebuild the argument** in your own words, from those ground truths, without using the words "chain," "head," or "tail."
5. **Find the boundary** — one realistic situation where chain replication's safety claim would stop holding.

## Assignment 2 — The configuration manager's necessity

1. **Restate the claim** "chain replication needs an external configuration manager to be safe" in one plain sentence.
2. **Name one assumption** behind this claim (something about what the configuration manager itself must be built from).
3. **Identify the ground truths** that would have to be true about the configuration manager's own fault-tolerance for this claim to hold.
4. **Rebuild the argument**, in your own words, for why a chain of servers with no voting mechanism of their own can still be made safe under partitions by deferring to an outside authority.
5. **Find the boundary** — describe a specific configuration-manager failure mode (not just "it crashes") that would break this safety story.

## Assignment 3 — CRAQ's dirty/clean mechanism

1. **Restate the claim** "CRAQ lets any node serve reads without sacrificing linearizability" in one plain sentence, without using the words "dirty" or "clean."
2. **Name one assumption** this claim depends on, regarding how reliably acknowledgment messages travel backward through the chain.
3. **Identify the ground truths** about what "committed" actually means in chain replication that make the dirty/clean tag a sufficient (not just convenient) signal.
4. **Rebuild the argument**, in your own words, for why asking the tail for a version *number* is enough information, without needing the tail to send the actual data.
5. **Find the boundary** — one workload or deployment shape where CRAQ's read-scaling benefit would almost entirely disappear.

## Assignment 4 — The scalable ZooKeeper lock's O(1) claim

1. **Restate the claim** "the sequential+ephemeral ZooKeeper lock costs O(1) per acquire/release, no matter how many clients are waiting" in one plain sentence.
2. **Name one assumption** this claim depends on (something about what each waiting client is watching).
3. **Identify the ground truths** about ZooKeeper's watch mechanism that make this true.
4. **Rebuild the argument**, in your own words, for why this differs fundamentally from the naive lock's O(n²) behavior.
5. **Find the boundary** — describe a situation (e.g., involving crashed clients) where the "O(1) per transition" claim needs an extra step, and explain what that step is and why it's still bounded, not unbounded.

## Related
- Unit note: [[Lecture 9 - More Replication, CRAQ]]
- Answers: [[Lecture 9 - First-Principles Assignments - Answers]]
