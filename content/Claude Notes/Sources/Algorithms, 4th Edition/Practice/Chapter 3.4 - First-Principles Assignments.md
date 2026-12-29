---
title: "Chapter 3.4 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 3.4 — First-Principles Assignments
Unit note: [[Chapter 3.4 - Hash Tables]] · Answers: [[Chapter 3.4 - First-Principles Assignments - Answers]]

1. **Assumption J's role.** Restate why "expected O(1)" for a hash table is a probabilistic claim, not an absolute one, without using the word "assumption." Name what has to actually be true about real key sets for this claim to hold in practice. Identify the ground truth about deterministic functions and pigeonholing that makes a perfectly uniform hash function for all possible inputs impossible. Rebuild why this matters for security-sensitive applications. Find a scenario where Assumption J is trivially satisfied with no real risk.

2. **Why hashing destroys order.** Restate why no hash table design, however clever, can efficiently support floor/ceiling without betraying the whole point of hashing. Name the assumption that hashing's speed depends on. Identify the ground truth about what "uniform dispersal" structurally requires. Rebuild why preserving order would undermine the dispersal goal. Find a hybrid design (real or hypothetical) that tries to get both.
