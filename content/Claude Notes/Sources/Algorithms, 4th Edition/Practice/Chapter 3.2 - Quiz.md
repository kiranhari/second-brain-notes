---
title: "Chapter 3.2 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 3.2 — Quiz
Unit note: [[Chapter 3.2 - Binary Search Trees]] · Answers: [[Chapter 3.2 - Quiz - Answers]]

## Medium
**M1.** In a BST, where does a newly inserted key's node get attached?
A. At the root, replacing it
B. At the null link reached by searching for that key
C. As a new leftmost leaf always
D. At a randomly chosen position

**M2.** What does the node-count field `N` primarily enable?
A. Faster `get()` lookups
B. `rank()` and `select()` in time proportional to height
C. Automatic rebalancing
D. Thread-safety

**M3.** Per Proposition C, what is the average number of compares for a search hit in a BST built from N random keys?
A. N
B. log₂N
C. ~1.39 lg N
D. N/2

## Hard
**H1.** Why are BSTs described as "dual to quicksort"?
A. Both use the same Node class
B. The BST root plays the same role as quicksort's first partitioning item — nothing smaller to its right, nothing larger to its left — with subtrees built recursively like quicksort's subarrays
C. Both require O(N log N) extra memory
D. Both are only efficient for already-sorted input

**H2.** What specifically causes a BST's worst-case O(N) performance, rather than the expected O(log N)?
A. A hash collision
B. An insertion order that produces a highly unbalanced (e.g., sorted-order) tree, since nothing in put() actively rebalances
C. Using Comparable keys instead of Object keys
D. Calling delete() more than put()

**H3.** In Hibbard deletion of a two-child node x, what exactly replaces x?
A. x's left child, promoted directly
B. The minimum key in x's right subtree (the successor), with x's right subtree minus that minimum, and all of x's original left subtree, attached beneath it
C. A newly created empty node
D. The maximum key in x's left subtree only

## Very Hard
**V1.** A client repeatedly does `delete(select(random))` followed by `insert(random)` over many iterations, always using plain Hibbard deletion (always successor, never predecessor). What happens to the tree's average path length over time, and why?
A. It stays O(log N) forever, since each operation is individually logarithmic
B. It drifts toward O(√N), because always choosing the successor introduces a structural asymmetry that compounds over repeated delete/insert cycles
C. It becomes exactly balanced, since deletion and insertion cancel out
D. It immediately becomes O(N) after a single delete/insert cycle

**V2.** Why is average BST height (~2.99 lg N for random keys) meaningfully larger than the average search-hit cost (~1.39 lg N)?
A. They measure the same thing and should be numerically identical; a difference indicates an error
B. Average height is dominated by the rare longest paths in the tree, while average search cost averages over all nodes (most of which are much shallower than the single deepest path)
C. Height only applies to balanced trees, not plain BSTs
D. Height is always exactly double the average search cost by a fixed mathematical law
