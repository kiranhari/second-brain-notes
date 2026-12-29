---
title: "Chapter 4 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 4 — Quiz — Answers

Answer key and explanations for [[Chapter 4 - Quiz]].

## Medium

**M1. B — Figure out the base case, then divide or decrease the problem until it becomes the base case.**
This is the chapter's explicit two-step definition of D&C, illustrated with the farmland example. A describes general software practice, not D&C specifically. C describes quicksort specifically, which is one *instance* of D&C, not the general definition. D describes a different, unrelated algorithm.

**M2. C — The first element of the array.**
The book's own code sets `pivot = array[0]`, explicitly deferring "how to pick a good pivot" to later discussion. A (random) is the strategy the chapter *recommends* for real use, but is not what the book's printed code actually does. B and D don't match the book's code.

**M3. C — An array with 0 or 1 elements.**
Stated directly: `if len(array) < 2: return array`. A and D describe specific scenarios relevant to worst-case analysis, not the base case. B is incorrect — an already-sorted array still goes through the same partitioning logic; it isn't treated as a base case.

**M4. D — O(n²).**
The chapter states this directly, comparing it to selection sort's speed: "In the worst case, quicksort takes O(n²) time. It's as slow as selection sort!" A, B, and C don't match the chapter's stated worst case.

**M5. A — O(n log n).**
Stated directly, and the chapter's central surprising claim is that this average case equals the best case. B is the worst case, not the average. C and D don't match any case the chapter discusses for quicksort.

## Hard

**H1. B.**
On an already-sorted array, the first element is always the smallest value remaining in the current sub-array (by definition of ascending sorted order), so every other element ends up in `greater` and `less` is always empty — only the pivot itself is removed from the problem at each level. A is false (sorted arrays can absolutely be partitioned, just unevenly). C is not something the book describes. D is false — there's no infinite loop, just an inefficient but terminating recursion.

**H2. C — O(n).**
The chapter states this explicitly: "you touch O(n) elements on every level of the call stack," regardless of how the partition splits at that level, because every remaining element must be compared against some pivot at every level it survives to. A, B, and D don't match the chapter's stated per-level work.

**H3. B.**
This is the chapter's core point about the hidden constant: two algorithms with the same Big O class can differ substantially in real speed because Big O deliberately ignores the constant factor multiplying the growth rate. A, C, and D are all false generalizations the chapter explicitly contradicts (code simplicity and implementation order have nothing to do with the constant factor the chapter describes).

**H4. B.**
The chapter states quicksort "is faster in practice because it hits the average case way more often than the worst case," combined with its typically smaller constant factor versus merge sort. A is false — merge sort is O(n log n) in all cases, not just average (this is exactly why it's presented as "always O(n log n)" in contrast to quicksort). C is false — merge sort is commonly implemented recursively. D is false — memory usage isn't the factor the chapter discusses for this specific comparison (and merge sort typically uses *more* memory, not less, due to needing auxiliary arrays for merging).

**H5. B — Best case: O(log n); worst case: O(n).**
Directly stated and illustrated by the chapter's own call-stack figures: a balanced (middle-element) pivot produces a call stack as short as O(log n), while a consistently extreme pivot (first element on sorted data) produces a call stack as long as O(n). A, C, and D don't match the chapter's figures or stated reasoning.

## Very Hard

**V1. B.**
The chapter asserts "the best case is also the average case" without deriving it in full, but the precise mechanism (elaborated in this note's first-principles breakdown, drawing on the formal average-case proof cited in Sources) is that a uniformly random pivot has a high probability of landing in a "good enough" central range on any given call — not a *guaranteed* perfect median (A is too strong), and not a guarantee that O(n²) is impossible (D is too strong — it's merely made unlikely, not eliminated, as the chapter's own all-duplicates exception shows). C is false; the chapter's claim is correct, just under-derived in the text itself.

**V2. B.**
This is the chapter's own explicitly flagged exception: with the Lomuto-style `<=` partition, any identical-valued array sends every other element into `less` and leaves `greater` empty, regardless of which (necessarily identical) element was randomly selected as pivot — randomization only changes *which* element plays the role of pivot, not the fact that all other elements still satisfy `<= pivot`. A is exactly what the chapter says does *not* happen here ("you will always hit the worst-case run time without some additional logic"). C and D don't match the book's partition logic (nothing errors, and `greater`, not `less`, is the one left empty).

**V3. B.**
Near-sorted data with a fixed-position (first-element) pivot reproduces the same degenerate pattern as fully sorted data: the pivot is very likely to be close to the minimum (or maximum) of what remains at most levels, producing consistently unbalanced partitions and call-stack depth approaching O(n) — this is exactly the production risk this note's "real-world implementation guide" and "community perspective" sections warn about (timestamps, IDs, and logs are commonly near-sorted in practice). A and C ignore the chapter's own worked example showing sorted input is specifically bad for a fixed first-element pivot. D is false — the algorithm terminates regardless, just slowly.

**V4. C — O(n × √n), i.e., O(n^1.5).**
Applying the chapter's own formula directly: total time = (call-stack height) × (O(n) work per level) = O(√n) × O(n) = O(n^1.5). This question tests whether the "levels × work per level" derivation was understood as a general formula, not just memorized for the specific O(log n) and O(n) cases the chapter shows. A, B, and D each misapply the formula (A assumes O(n) height, B assumes O(log n) height, D drops the per-level O(n) factor entirely).

**V5. B.**
This is the chapter's quiet but central lesson, most directly visible in its worst-case-vs-best-case call-stack figures: D&C's Big O benefit is conditional on balanced division, not automatic. A badly chosen pivot can make quicksort (a D&C algorithm) just as slow, in Big O terms, as selection sort (not a D&C algorithm) — O(n²) either way. A is false (plenty of D&C algorithms, including quicksort's worst case, are not O(log n)). C is false — the farmland and `sum()` examples in this same chapter are D&C applied to non-sorting problems. D is false — this chapter is largely *about* quicksort's worst case.
