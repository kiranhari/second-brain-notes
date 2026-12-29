---
tags: [course-notes, cmu-db, practice, first-principles]
---

# Lecture 23 — Distributed Databases Pt. 1 — First-Principles Assignments

See [[Lecture 23 - Distributed Databases Part 1]] for the full note. Answers: [[Lecture 23 - First-Principles Assignments - Answers]]

**Assignment 1 — The shared-nothing/shared-disk trade-off is a conservation law, not an engineering gap.**
The lecture claims shared-nothing gets "the best performance you can have" while being hard to scale, and shared-disk is elastic but pays a network cost on most accesses. Argue from first principles why no clever engineering can make a system that is simultaneously as fast as pure shared-nothing on steady-state queries *and* as elastically rebalanceable as pure shared-disk, without caching narrowing (not eliminating) the gap. What would have to be physically true about data for both properties to hold simultaneously, and why can't it be true?

**Assignment 2 — Why does K-safety imply a trade-off between availability and consistency that CAP-theorem reasoning predicts, even though the lecture never says "CAP theorem"?**
Using only the mechanics described in the lecture (K-safety, synchronous vs. asynchronous propagation, leader election), construct the argument for why a system cannot simultaneously guarantee (a) it will always accept a write, (b) every replica is always fully consistent with every other replica, and (c) it will keep operating even when the network partitions nodes from each other. Identify which of the lecture's design choices (K-safety value, sync vs. async) corresponds to choosing which of these three properties to sacrifice.
