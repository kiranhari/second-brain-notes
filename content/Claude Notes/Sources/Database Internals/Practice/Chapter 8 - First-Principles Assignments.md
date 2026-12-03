---
title: "Chapter 8 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 8 — First-Principles Assignments

No answers here — see [[Chapter 8 - First-Principles Assignments - Answers]].

### Assignment 1 — "A synchronous timing model is strictly better than an asynchronous one, since it enables timeouts and richer abstractions"
1. Restate this claim in one sentence, without using the word "synchronous."
2. Name the assumption about real network behavior this claim depends on.
3. What are the ground truths about what happens when a synchrony assumption is violated that complicate "strictly better"?
4. Rebuild a more precise version of the claim from those ground truths.
5. Find the boundary: describe a situation where assuming synchrony is actively worse than designing for pure asynchrony.

### Assignment 2 — "Idempotence is a sufficient substitute for exactly-once delivery"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about what "sufficient" means here — sufficient for what specific goal?
3. What are the ground truths about retransmission and duplication that make idempotence (or deduplication) necessary in the first place?
4. Rebuild the argument for why idempotence closes the practical gap left by the impossibility of true exactly-once delivery.
5. Find the boundary: describe an operation where idempotence alone (without additional deduplication) is NOT sufficient, and explain what's missing.
