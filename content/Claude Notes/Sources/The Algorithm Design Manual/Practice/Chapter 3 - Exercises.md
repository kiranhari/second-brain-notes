---
title: "Chapter 3 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 3 — Exercises
Unit note: [[Chapter 3 - Data Structures]]

1. **Trace dynamic-array doubling.** Starting from an array of capacity 1, trace the capacity after each of 10 sequential insertions (doubling whenever full). At which insertions does a doubling (full copy) occur? Using the chapter's `M = Σ i·n/2^i` argument, explain in your own words why the *total* copying work across all 10 insertions is still bounded by roughly `2n`, even though individual insertions that trigger doubling are expensive.

2. **Pick the right dictionary backing structure.** For each of these three access patterns, name the cheapest backing structure from Section 3.3's tables (unsorted array, sorted array, singly-linked list, doubly-linked list) and justify using the specific operation costs: (a) you only ever append new items and periodically dump everything in insertion order; (b) you need fast `Minimum` and `Successor` but insertions are rare; (c) you need frequent arbitrary deletions given a direct pointer to the node, and don't care about order.

3. **Walk a two-child BST deletion by hand.** Build a BST by inserting, in order: `50, 30, 70, 20, 40, 60, 80`. Delete `50` (the root, which has two children). Show which node relabels the root, and draw (or describe) the resulting tree. Confirm an in-order traversal of the result is still sorted.

4. **Design a collision-handling strategy.** You're hashing 1,000 strings into a table of size 101 using chaining. Explain what happens to expected search time as more items are inserted (per the expected-time table in Section 3.7.1), and state one concrete way you could keep expected search time low as the table fills up, referencing the `n/m` ratio.

5. **Apply the Rabin-Karp rolling-hash update.** Given the rolling-hash update formula `H(S,j+1) = α·(H(S,j) − α^(m-1)·char(s_j)) + char(s_(j+m))`, explain in one or two sentences why this update takes constant time regardless of the pattern length `m`, and what would break if you instead recomputed the hash from scratch at every window position.

6. **Apply the "String 'em Up" escalation lesson.** Describe a situation from your own work (or a hypothetical one) where a dictionary/lookup structure that worked fine at small scale started dominating runtime as data grew. Using the chapter's own escalation pattern (profile → identify what's actually being searched for and why it's slow → pick a structure whose strengths match that specific access pattern), sketch what your next upgrade step would be and why.
