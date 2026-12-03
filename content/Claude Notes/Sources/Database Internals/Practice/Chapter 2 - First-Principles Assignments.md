---
title: "Chapter 2 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 2 — First-Principles Assignments

No answers here — see [[Chapter 2 - First-Principles Assignments - Answers]].

### Assignment 1 — "High fanout, low height is the ideal shape for an on-disk search tree"
1. Restate this claim in one sentence without using the words "fanout" or "height."
2. Name the assumption this claim makes about the cost of a disk seek relative to an in-memory comparison.
3. What are the hardware-level ground truths (about seeks, blocks, and comparisons) this claim depends on?
4. Rebuild the argument for high fanout + low height from those ground truths, in your own words.
5. Describe a storage medium or scenario where this claim would stop being the dominant consideration.

### Assignment 2 — "B+-Trees are strictly better than B-Trees because values live only at the leaves"
1. Restate this as a general claim in one sentence.
2. Name the assumption about range scans and structural uniformity this claim depends on.
3. What are the ground truths about where "work" happens during a range scan that support this claim?
4. Rebuild the argument for B+-Trees' simplicity from those ground truths.
5. Find the boundary: is there any respect in which storing values at every level (a "true" B-Tree) could ever be an advantage, even a narrow one? Consider point-query-only workloads specifically.
