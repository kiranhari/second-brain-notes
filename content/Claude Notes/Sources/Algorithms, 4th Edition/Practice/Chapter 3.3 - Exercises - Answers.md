---
title: "Chapter 3.3 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 3.3 — Exercises — Answers
Questions: [[Chapter 3.3 - Exercises]]

1. Following the book's own traced example (page 430) for this exact string: the tree starts as a single 2-node (S), becomes a 3-node (E,S) on inserting E, splits into a 2-3 tree rooted at E with children containing A and S on inserting A, and continues growing upward via splits as R, C, H, X, M, P, L, E(update) are inserted — ending as a height-2 tree rooted at E with children J/M-ish structure matching the book's traced diagram exactly (see the note's "2-3 construction traces" reference).
2. Height is between `⌊log₃(1,000,000)⌋ = 12` (all 3-nodes) and `⌊lg(1,000,000)⌋ = 19` (all 2-nodes) — so between 12 and 19.
3. The order matters because each rule's precondition can be *created* by an earlier rule firing in the same call. Checking right-lean first ensures a right-leaning 3-node is corrected before the second rule (which checks for two left-leaning reds) is evaluated — if checked out of order, the code could miss a case or misinterpret tree shape, since the first rotation changes which nodes are where. The rules are explicitly designed as a sequential pipeline, not independent conditions.
4. Because `put()`'s recursive color-flip logic can legitimately color the root red (e.g., inserting into a single 3-node, or any color-flip occurring at the root during upward propagation) — but a red root has no meaning (there's no parent link for it to be "leaning" off of), so it's explicitly reset to black after every insertion. This costs nothing extra (black height can only increase, never decrease, from this reset) and keeps the red-black invariants well-defined.
5. In the 1-1 correspondence, a red link represents "these two nodes are actually one 3-node." Two red links in a row would represent a node with *three* keys glued together (a 4-node) permanently existing in the tree — but that's exactly the structure 2-3 trees never allow to persist (4-nodes are always immediately split). So "no two red links in a row" is just the red-black encoding's way of saying "there's no persisting 4-node in this 2-3 tree," consistent with 2-3 trees' own definition.
