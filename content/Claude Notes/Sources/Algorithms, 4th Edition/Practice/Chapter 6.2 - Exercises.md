---
title: "Chapter 6.2 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 6.2 — Exercises
Unit note: [[Chapter 6.2 - B-Trees]]

1. **Three-level capacity.** (Book Exercise 6.14, adapted) Suppose you can keep `a` links in internal memory, between `b` and `2b` links in pages representing internal nodes, and between `c` and `2c` items in pages representing external nodes, in a three-level B-tree. As a function of `a`, `b`, `c`, what is the maximum number of items the tree can hold?

2. **Extending to an ordered symbol table.** (Book Exercise 6.16) `BTreeSET` only supports `add()`/`contains()`. Sketch, in words, what would need to change to support a full ordered symbol table (`min()`, `max()`, `floor()`, `ceiling()`, `rank()`, `select()`) the way `BST`/`RedBlackBST` do in Chapter 3.

3. **Probes with caching.** (Book Exercise 6.18) If the T most-recently-accessed pages are cached in memory (adding 0 to the probe count when hit), and S random searches are performed with S much larger than T, roughly how does caching affect the average probe count per search, intuitively? Which page is most likely to always be cached, and why?

4. **Order-M choice.** Explain, using Proposition B, why doubling M doesn't simply halve the tree's height — what is the actual relationship between M and height, and why does the benefit of increasing M eventually show diminishing returns?

5. **Why a sentinel.** This unit's worked example found a real bug from NOT using a fixed sentinel key the way the book does. Explain, in your own words, what guarantee a true sentinel (a key defined to be less than every possible real key, never updated after creation) gives that using "the current minimum of the leftmost child" does not.
