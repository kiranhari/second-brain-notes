---
title: "Chapter 10 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 10 — Exercises

No answers here — see [[Chapter 10 - Exercises - Answers]].

1. A 7-process system (ranks 1-7) uses the bully algorithm. The leader (rank 7) crashes, and processes 2 and 5 simultaneously notice. Walk through what happens, and explain why the final result is still deterministic despite two processes starting elections at once.

2. Explain why the invitation algorithm does not suffer from the "unstable high-rank node repeatedly wins and crashes" problem that plagues the plain bully algorithm.

3. A 5-node ring (nodes A, B, C, D, E in a circle) has its leader (C) crash. Node D detects this and starts an election. Walk through the full traversal, including the case where node A is also unreachable.

4. Explain why a network partition splitting a 6-node bully-algorithm cluster into a 4-node group and a 2-node group results in exactly one split-brain scenario, and what would need to change to prevent it.

5. Explain, using the chapter's own framing, why "leader election" and "consensus" are fundamentally the same problem rather than two separate problems that happen to look similar.

6. A system uses next-in-line failover with a published alternates list {B, C, D} for leader A. A fails, B is unreachable, but C is alive. Walk through exactly what happens, step by step.
