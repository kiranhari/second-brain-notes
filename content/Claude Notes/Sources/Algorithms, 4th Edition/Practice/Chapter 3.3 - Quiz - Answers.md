---
title: "Chapter 3.3 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 3.3 — Quiz — Answers
Questions: [[Chapter 3.3 - Quiz]]

**M1. B.** A 3-node holds two keys and three links (left: smaller than both; middle: between them; right: larger than both). (A) describes a 4-node (the temporary structure used during splitting). (C)/(D) don't match the book's definitions.

**M2. B.** This is the book's core encoding trick: a 3-node becomes two 2-nodes joined by one left-leaning red link, letting plain BST search code work unmodified. (A), (C), (D) all describe alternate schemes the book does not use.

**M3. C.** `flipColors()` is explicitly described as the code-level equivalent of splitting a temporary 4-node in the 2-3 tree view, turning the children black and the node itself red (passing a red link up to the parent, which mirrors passing the middle key up). (A), (B), (D) describe unrelated operations.

**H1. B.** Proposition F states the height is between `⌊log₃N⌋` (minimum, all 3-nodes) and `⌊lg N⌋` (maximum, all 2-nodes). (A), (C), (D) don't match this stated range.

**H2. B.** Proposition G's proof sketch specifically names this shape: a 2-3 tree of all 2-nodes except one leftmost path of all 3-nodes, where the left path (all 3-nodes, packing 2 keys per level) is exactly twice as long as it would be with 2-nodes alone, giving the 2 lg N bound. (A) describes the *best* case, not the bound being asked about; (C) and (D) don't match the stated proposition.

**H3. B.** A new leaf, colored red, represents "this key is joining an existing node to form a 3-node" in the 2-3 tree view — which by definition doesn't change the 2-3 tree's black-height (height only grows when the *root* splits). Coloring it black immediately would incorrectly represent a brand new 2-node *level* being added, changing black height unnecessarily. (A), (C), (D) are either false or irrelevant explanations.

**V1. B.** In standard (bottom-up) 2-3 tree insertion, 4-nodes are created during the downward search and only split afterward, on the way back up. Moving the color-flip check to happen *before* the recursive calls means any 4-node encountered is split immediately as part of walking down, maintaining the invariant "the current node is never a 4-node" throughout the descent — this is precisely the top-down 2-3-4 tree insertion scheme the book describes, and the book states explicitly that this one-line reordering is sufficient to achieve it. (A), (C), (D) all contradict the book's explicit claim.

**V2. A.** The worst-case shape (described in H2) is a highly specific structural pattern — one single path of all-3-nodes while everything else is all-2-nodes — that requires a very particular relationship among inserted keys to arise. Typical/random insertion sequences essentially never produce this exact lopsided pattern, which is why empirical average path length (~1.00 lg N) sits much closer to the best case than to the proven (but rarely realized) worst-case bound (2 lg N). (B) incorrectly claims the worst case is impossible (it's a valid, provably reachable shape, just an unlikely one); (C) and (D) describe mechanisms the book never claims exist.
