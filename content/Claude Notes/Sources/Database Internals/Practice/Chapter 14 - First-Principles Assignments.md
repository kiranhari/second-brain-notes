---
title: "Chapter 14 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 14 — First-Principles Assignments

No answers here — see [[Chapter 14 - First-Principles Assignments - Answers]].

### Assignment 1 — "Quorum overlap, not quorum size, is what actually guarantees Paxos's safety"
1. Restate this claim in one sentence, without using the word "quorum."
2. Name the assumption about total membership being fixed and known that this claim depends on.
3. What are the ground truths about set intersection that make overlap (not majority specifically) the real safety mechanism?
4. Rebuild the argument for why Flexible Paxos's Q1+Q2>N condition is a generalization of, not an exception to, classic Paxos's majority rule.
5. Find the boundary: describe a quorum configuration that satisfies Q1+Q2>N but would still be a poor real-world choice, and explain why.

### Assignment 2 — "Byzantine fault tolerance is strictly more general than crash fault tolerance, so a BFT algorithm could always be used in place of a crash-fault-tolerant one"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about cost being irrelevant that this claim depends on.
3. What are the ground truths about message complexity (O(N) vs. O(N²)) that make this substitution costly in practice, even if theoretically valid?
4. Rebuild a more precise version of the claim: when would substituting PBFT for Raft actually make sense, and when would it not?
5. Find the boundary: describe a deployment environment where using a Byzantine-tolerant algorithm by default, despite the cost, is actually the correct choice.
