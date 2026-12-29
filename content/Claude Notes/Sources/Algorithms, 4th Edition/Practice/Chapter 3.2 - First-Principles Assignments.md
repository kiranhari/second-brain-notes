---
title: "Chapter 3.2 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 3.2 — First-Principles Assignments
Unit note: [[Chapter 3.2 - Binary Search Trees]] · Answers: [[Chapter 3.2 - First-Principles Assignments - Answers]]

1. **BST's average-case vs worst-case gap.** Restate why a BST's performance depends on insertion order, without naming "balance." Name the assumption the ~1.39 lg N average-case result depends on. Identify the ground truth about binary trees and node count that defines the theoretical best and worst possible heights. Rebuild why average height (2.99 lg N) differs from average search cost (1.39 lg N). Find a realistic case where the random-key assumption clearly fails.

2. **Hibbard deletion's asymmetry.** Restate why always picking the successor (never the predecessor) causes long-run degradation, without using the word "bias." Name the assumption about delete/insert workload this depends on to matter in practice. Identify the ground truth about structural symmetry that the fix (random choice) restores. Rebuild the argument for why the fix works. Find a workload where this asymmetry wouldn't matter at all.
