---
title: "Chapter 6.5 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 6.5 — First-Principles Assignments
Unit note: [[Chapter 6.5 - Reductions]] · Answers: [[Chapter 6.5 - First-Principles Assignments - Answers]]

**1. Why reduction works even when problems "look nothing alike."**
Restate, in one plain-English sentence, why bipartite matching (a problem about students and job offers) can be solved using an algorithm built for oil flowing through pipes. Name the assumption the reduction relies on about integer-valued solutions. Identify the ground truth (a specific theorem from [[Chapter 6.4 - Network-Flow Algorithms]]) that makes that assumption actually true, rather than a lucky coincidence for this one example. Rebuild the argument for why the resulting flow, once found, can always be read back as a valid matching with no extra checking required. Find the boundary: what would go wrong with this exact reduction if edge capacities were allowed to be non-integers (e.g., "0.5 units of interest")?

**2. Linear programming as the "parent" model — what does that actually buy you?**
Restate, in your own words, what it means for LP to be the "parent" of sorting, shortest paths, and maxflow as problem-solving models (note precisely which of these the book actually proves reduce to LP). Name the assumption underlying the claim that "if you can model your problem as an LP, you're likely to be able to solve it." Identify the ground truth about LP solvers (simplex, ellipsoid/interior-point methods) that makes this assumption true in practice, not just in theory. Rebuild why reduction's transitivity specifically matters here — i.e., why proving just two reductions (shortest paths to LP, maxflow to LP) effectively grants you access to solving dozens of other problems "for free." Find the boundary: the book names load balancing as a problem that does not reduce to LP — what does this tell you about the limits of "parent" models in general, and why might an even more general model (explored in the next section) be needed?
