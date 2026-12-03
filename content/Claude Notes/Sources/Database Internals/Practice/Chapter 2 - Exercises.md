---
title: "Chapter 2 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 2 — Exercises

No answers here — see [[Chapter 2 - Exercises - Answers]].

1. Trace through inserting the keys 5, 3, 8, 1, 4, 7, 9 one at a time into an empty binary search tree, in that order, with no rebalancing. Describe the resulting shape and its search complexity.

2. A B-Tree node has capacity N = 4 (max 4 key-value pairs per leaf). A leaf currently holds [10, 20, 30, 40] and a new key 25 is inserted. Walk through the split: which keys end up in which node, and what gets promoted to the parent?

3. Explain, in terms of block transfers versus comparisons, why a B-Tree with fanout 200 searching 1 billion keys is faster in practice than a binary search tree searching the same 1 billion keys, even though both are "O(log N)."

4. A nonleaf B-Tree node has pointers to 5 children and holds 4 separator keys: [20, 40, 60, 80]. Which child pointer would a lookup for key 55 follow, and why?

5. Describe what happens, step by step, when a leaf-level merge during a deletion causes the parent node to underflow as well. How far can this propagate, and what happens if it reaches the root?

6. Explain why B+-Trees, which only store values at the leaf level, make range scans simpler to implement than a B-Tree variant that can store values at internal nodes too.
