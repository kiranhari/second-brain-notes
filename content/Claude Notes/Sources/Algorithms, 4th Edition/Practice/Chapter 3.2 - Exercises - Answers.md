---
title: "Chapter 3.2 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 3.2 — Exercises — Answers
Questions: [[Chapter 3.2 - Exercises]]

1. Inserting `E A S Y Q U E S T I O N` builds a tree rooted at E, with A as E's left child; S as E's right child; Y,Q,U,T,I,O,N distributed under S based on comparisons. Total distinct keys = 10 (E,A,S,Y,Q,U,T,I,O,N — the second E and S are updates, not new nodes). Compare count is close to but not exactly the sequential-search figure, since each insertion only costs O(depth-at-insertion-time) rather than O(table-size) — the total is well under the ~55-60 compares `SequentialSearchST` would need for the same sequence, illustrating Proposition D's ~1.39 lg N average.
2. Insert in already-sorted order: `A C E H R S X`. Each new key is always greater than everything inserted so far, so each one becomes the right child of the previous one — producing a single right-leaning chain of height 7 (N-1), the worst case.
3. If a node x has two children, its successor is `min(x.right)` — by definition of `min()`, that node is reached by following left links until none remain, so it cannot have a left child (if it did, that child would be smaller and `min()` would have continued into it). Symmetric argument for the predecessor (`max(x.left)`) having no right child.
4. Generally **no**, `delete()` is not commutative. Deleting a node with two children replaces it with its successor (changing the tree's shape), so the tree after deleting x-then-y can differ structurally from deleting y-then-x — even though both orders remove the same two keys, the intermediate tree shape (and hence which specific node ends up as the ultimate replacement structure) can differ, especially when x and y interact (e.g., y is in the subtree affected by x's deletion).
5. A naive recursive `size()` that walks and counts every node costs `O(N)` per call. A client who treats `size()` as an innocuous, presumably-cheap query (as its name and signature suggest) might call it inside a loop or frequently during normal operation, unknowingly turning what should be a fast size check into a hidden `O(N)` operation each time — exactly the "performance trap" pattern flagged in 3.1: a method that looks cheap by its interface but is secretly expensive, with no way for the client to know without reading the implementation.
