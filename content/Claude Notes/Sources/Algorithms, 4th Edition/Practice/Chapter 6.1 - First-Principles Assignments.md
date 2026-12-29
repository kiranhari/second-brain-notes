---
title: "Chapter 6.1 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 6.1 — First-Principles Assignments
Unit note: [[Chapter 6.1 - Event-Driven Simulation]] · Answers: [[Chapter 6.1 - First-Principles Assignments - Answers]]

**1. Event-driven beats time-driven simulation.**
Restate, in one jargon-free sentence, why computing exactly when something will happen beats repeatedly checking whether it has happened yet. Name one assumption this depends on (something about the physical model). Identify the ground truth (a basic computational fact, not physics-specific) that the whole argument rests on. Rebuild the argument in your own words from that ground truth. Find a realistic case where this assumption fails and the advantage disappears.

**2. Lazy invalidation.**
Restate why the simulation doesn't need to actively search for and delete stale events when a particle's trajectory changes. Name the assumption that makes "just check a counter when the event is popped" a correct (not just convenient) substitute for "actively remove it now." Identify the ground truth about the cost of searching vs. the cost of a cheap per-item check that this trades off. Rebuild the argument. Find a situation where lazy invalidation would stop being a good trade (hint: think about queue growth over a very long-running simulation).

**3. Why the heap specifically matters.**
Restate why Proposition A's operation counts (`O(N²)` init, `O(N)` per collision) require a *logarithmic*-time priority queue, not just "a" priority queue. Name the assumption about scale (what has to be true about `N` for this to matter in practice). Identify the ground truth about how operation-count bounds compose with per-operation cost bounds. Rebuild the argument for why a linear-time-per-operation PQ would defeat the whole point of switching to event-driven simulation. Find the boundary: for what range of `N` would the PQ implementation choice barely matter at all?
