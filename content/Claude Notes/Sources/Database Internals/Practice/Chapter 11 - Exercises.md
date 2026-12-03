---
title: "Chapter 11 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 11 — Exercises

No answers here — see [[Chapter 11 - Exercises - Answers]].

1. A system has N=5, W=3, R=3. Explain whether this satisfies R+W>N, and what failure scenario (number of simultaneous node failures) it can tolerate while still serving consistent reads.

2. Two writes, write(x,1) and write(x,2), overlap in time (both are in-flight simultaneously) before a third process reads x. Under linearizability, list every value the read could legitimately return, and explain why.

3. Explain why sequentially consistent histories are not composable, while linearizable histories are, using a concrete two-object example.

4. A grow-only CRDT counter has three nodes with state vectors [2,0,0], [0,1,0], and [0,0,3]. Walk through merging all three and state the final converged vector and total count.

5. Explain why a quorum read (R+W>N) can return a stale value immediately after a write that only partially completed, even though the quorum requirement was technically satisfied.

6. A causally consistent system receives messages M2 (depends on M1) before M1 arrives. Explain exactly what the receiving process does, and why this differs from how a plain eventually consistent system would handle the same situation.
