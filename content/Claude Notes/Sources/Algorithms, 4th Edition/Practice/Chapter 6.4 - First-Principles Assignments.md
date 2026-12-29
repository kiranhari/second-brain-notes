---
title: "Chapter 6.4 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 6.4 — First-Principles Assignments
Unit note: [[Chapter 6.4 - Network-Flow Algorithms]] · Answers: [[Chapter 6.4 - First-Principles Assignments - Answers]]

**1. "No augmenting path means you've found the maxflow" — why does this actually prove optimality, not just suggest it?**
Restate, in one plain-English sentence, what it means that reaching "no augmenting path" is a *proof* of optimality rather than just a stopping heuristic. Name the assumption this rests on about the relationship between cuts and flows. Identify the ground truth (Proposition E, and its corollary that no flow can exceed any cut's capacity) that makes this a genuine mathematical certificate rather than an empirical observation. Rebuild the argument for why finding a cut whose capacity exactly equals the current flow's value is sufficient to rule out any better flow existing. Find the boundary: is there any flow network, however pathological, where "no augmenting path" could be reached without the flow actually being maximum?

**2. The gap between known bounds and an open question.**
Restate, in your own words, what it means for "whether a linear-time maxflow algorithm exists" to be an open question, as opposed to maxflow simply being an unsolved or intractable problem. Name the assumption someone might wrongly make if they confused "no linear-time algorithm is *known*" with "no linear-time algorithm *exists*." Identify the ground truth about algorithmic lower bounds that explains why these are genuinely different claims (hint: think about what it actually takes to prove a lower bound on a problem's worst-case complexity, versus just failing to find a faster algorithm). Rebuild, from that ground truth, why the book is careful to phrase this as an open research question rather than a settled negative result. Find a concrete example of a different problem (from earlier in this book, or general knowledge) where a long-believed complexity bound was later improved, illustrating that "best known algorithm today" and "true complexity of the problem" are not always the same thing.
