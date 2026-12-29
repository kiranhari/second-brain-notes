---
title: "Chapter 2.4 — First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 2.4 — First-Principles Assignments

1. **Why does completeness matter, and not just heap order?** Suppose you dropped the "complete tree" requirement and allowed *any* heap-ordered binary tree shape (so levels could have gaps). Explain from first principles why `swim()`/`sink()` would no longer be guaranteed O(log N), and why the array representation specifically depends on completeness to work at all (i.e., why a non-complete tree can't be stored gap-free in a flat array using the `k/2`, `2k`, `2k+1` arithmetic).

2. **Derive the "optimal in time AND space" claim from scratch.** Using only Propositions I (from Section 2.2, the N!-leaves compare-tree lower bound), Q, R, and S, construct the argument for why heapsort is asymptotically optimal in compare count AND uses O(1) extra space, and explain precisely what "asymptotically optimal" does and does not claim about real-world wall-clock performance (tie this to the cache-locality discussion in the chapter).

3. **Build the cost-model argument that explains why heapsort "loses" in practice.** Pick concrete numbers (e.g., N = 1,000,000) and estimate, approximately, how many cache misses heapsort's sortdown phase might incur versus quicksort's partitioning phase, based purely on which array indices each algorithm's inner loop touches on each step. You don't need precise hardware numbers — the goal is to make the abstract claim ("heapsort has worse locality") concrete and quantifiable in your own words.
