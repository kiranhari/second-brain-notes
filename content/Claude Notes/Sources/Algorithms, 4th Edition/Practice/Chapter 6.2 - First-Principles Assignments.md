---
title: "Chapter 6.2 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 6.2 — First-Principles Assignments
Unit note: [[Chapter 6.2 - B-Trees]] · Answers: [[Chapter 6.2 - First-Principles Assignments - Answers]]

**1. The "4-5 probes for billions of items" claim.**
Restate Proposition B's headline result in one plain-English sentence. Name the assumption about M (the branching factor) this depends on. Identify the ground truth about logarithms that makes a large base so powerful here. Rebuild the argument for why this specifically exploits the gap between "cost to access a new page" and "cost to scan within a loaded page." Find the boundary: what happens to the advantage as that cost gap shrinks (e.g., on very fast storage)?

**2. Why routing keys must never be compared against a stale value.**
Restate, in your own words, what went wrong in this unit's worked-example bug. Name the assumption the buggy version implicitly (and wrongly) made about a child's recorded minimum key. Identify the ground truth about what a search tree's routing invariant actually requires (hint: think about what guarantee is needed for correctness, not just for "usually working"). Rebuild, from that ground truth, why a fixed sentinel (or an index-based "insert right after the split point" approach) is the principled fix rather than a patch. Find a case (if any) where using the "live minimum" approach would actually still be safe.
