---
title: "Chapter 3.2 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 3.2 — Quiz — Answers
Questions: [[Chapter 3.2 - Quiz]]

**M1. B.** A search for a key not yet in the tree always terminates at a null link (following comparisons down the tree); `put()` simply replaces that null link with a new node. (A), (C), (D) all contradict the book's described mechanism.

**M2. B.** `rank()` and `select()` need to know subtree sizes to decide which direction/offset to recurse into; the cached `N` field makes this O(height) instead of requiring a fresh O(subtree size) count each time. (A) is unaffected by `N` (get/put don't use it). (C)/(D) are unrelated to this field's purpose.

**M3. C.** Proposition C states ~2 ln N, equivalently ~1.39 lg N, average compares for a random search hit. (A) is the worst case; (B)/(D) don't match the stated constant.

**H1. B.** The duality is structural: a BST's root, like quicksort's first partitioning element, has nothing smaller to its right and nothing larger to its left, and both algorithms build the rest recursively from there — this is exactly why the two share nearly the same compare-count recurrence and the same ~1.39 lg N / ~2N ln N style result. (A), (C), (D) are fabricated or irrelevant similarities.

**H2. B.** Nothing in `put()` rebalances the tree — height is purely a byproduct of insertion order, and a sorted (or reverse-sorted) insertion sequence produces a single chain of height N-1. (A) is irrelevant (hashing isn't used by BSTs). (C) is false — Comparable keys are required for any BST regardless of balance. (D) is unrelated to delete call frequency.

**H3. B.** Hibbard's method: find `t = min(x.right)` (the successor); set the replacement node's right link to `deleteMin(x.right)` (x's right subtree with its own minimum removed) and its left link to `x.left` (x's entire original left subtree) — this exact four-step recipe is quoted in the note. (A), (C), (D) all describe incorrect or incomplete replacements that would violate the BST ordering invariant.

**V1. B.** This is the book-documented Hibbard-deletion degradation (Exercise 3.2.42): always choosing the successor (never the predecessor) introduces a one-sided structural bias that compounds over many delete/insert cycles, provably pushing average path length toward being proportional to √N rather than staying logarithmic — a genuine, counterintuitive defect of naive repeated Hibbard deletion. (A) ignores this documented degradation; (C) and (D) describe outcomes with no basis in the source.

**V2. B.** Average height specifically captures the single longest root-to-leaf path (the worst-case-determining quantity), which can be considerably deeper than typical, while average search-hit cost (internal path length divided by N) averages over *every* node, most of which sit far above the tree's deepest point — so the two numbers measure genuinely different things (a maximum-like quantity vs. a true average), and it's expected, not an error, that they differ (2.99 lg N vs. 1.39 lg N). (A) incorrectly assumes they measure the same quantity; (C) and (D) are fabricated constraints not stated by the book.
