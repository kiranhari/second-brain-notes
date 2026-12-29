---
title: "Chapter 4 — Exercises — Answers"
tags: [book-notes, algorithm-design-manual, exercises, answers]
---

# Chapter 4 — Exercises — Answers
Questions: [[Chapter 4 - Exercises]]

1. **Trace heap construction.** Starting from an empty 1-indexed array (`q[0]` unused):
   - Insert `5`: `[_,5]`. No parent to compare against — no swap.
   - Insert `3`: `[_,5,3]`. `parent(2)=1`, `q[1]=5 > 3` → swap → `[_,3,5]`. At index 1, no parent — stop.
   - Insert `8`: `[_,3,5,8]`. `parent(3)=1`, `q[1]=3 < 8` — no swap needed.
   - Insert `1`: `[_,3,5,8,1]`. `parent(4)=2`, `q[2]=5 > 1` → swap → `[_,3,1,8,5]`. Now at index 2: `parent(2)=1`, `q[1]=3 > 1` → swap → `[_,1,3,8,5]`. At index 1 — stop.
   - Insert `9`: `[_,1,3,8,5,9]`. `parent(5)=2`, `q[2]=3 < 9` — no swap.
   - Insert `2`: `[_,1,3,8,5,9,2]`. `parent(6)=3`, `q[3]=8 > 2` → swap → `[_,1,3,2,5,9,8]`. Now at index 3: `parent(3)=1`, `q[1]=1 < 2` — no swap, stop.
   **Final heap array: `[1, 3, 2, 5, 9, 8]`** (indices 1–6). Three of the six insertions (`3`, `1`, `2`) triggered at least one `bubble_up` swap; `8` and `9` needed none.

2. **Prove the partition invariant.** `partition` does a single linear scan, moving every element smaller than the pivot into a growing "low" region (tracked by `firsthigh`), then places the pivot immediately after that region. By construction, every element to the left of the pivot's final slot is `< pivot` and every element to the right is `≥ pivot` — which is *exactly* the condition for the pivot to sit in its correct final sorted position, since nothing on either side will ever need to cross to the other side again. Because this invariant holds absolutely (not probabilistically) after every partition call, the two recursive calls on the left and right sub-ranges can proceed in total isolation: no element from the left sub-array can ever belong in the final sorted position of an element in the right sub-array, or vice versa. This is also precisely why quicksort's correctness doesn't depend on the pivot being well-chosen — a bad pivot only hurts *efficiency* (recursion tree height), never correctness, since the invariant holds for every possible pivot choice.

3. **Construct an adversarial instance.** Use the already-sorted array `[1, 2, 3, 4, 5, 6]` with the book's fixed last-element pivot rule:
   - Level 0: `partition([1,2,3,4,5,6])` picks pivot `6` (the last element). Every other element is `< 6`, so `firsthigh` walks all the way to index 5 (0-indexed), and the final swap places `6` at the end, unchanged. Result: pivot `6` settles at position 5; left sub-array is `[1,2,3,4,5]` (size 5), right sub-array is empty (size 0).
   - Level 1: `partition([1,2,3,4,5])` picks pivot `5`. Same pattern: everything else is smaller, so `5` settles at the end, left sub-array becomes `[1,2,3,4]` (size 4), right sub-array empty.
   - This continues identically at every level — `partition` always picks the current maximum (since the remaining sub-array is always a sorted prefix) and does zero "real" partitioning work beyond shrinking the problem by exactly one element. The recursion tree is a straight line of height `n-1 = 5`, matching Figure 4.6(r) exactly, and total comparisons sum to `5+4+3+2+1 = 15 = n(n-1)/2`, confirming `Θ(n²)`.

4. **Apply the sorting-reduces-to problems list.**
   - **(a) pair-sum-to-x**: Section 4.1's "closest pair"-style technique generalizes directly — sort the array (`O(n log n)`), then use two pointers starting at each end, moving the low pointer up if the current sum is too small and the high pointer down if too large. This is `O(n log n)` total (dominated by the sort; the two-pointer scan itself is `O(n)`). Sorting *is* required to get this exact two-pointer trick to work, though the book notes elsewhere (its own Exercise 4-8) that hashing can solve this in expected `O(n)` without sorting at all — sorting is the *reliable*, not the only, route.
   - **(b) mode-finding**: directly from Section 4.1's "Frequency distribution" bullet — sort (`O(n log n)`), then one linear sweep counting run-lengths of identical adjacent elements, tracking the longest run seen. Sorting is required here because, without any assumption on the value range, there's no way to group identical elements together except by establishing a total order first (or using a hash table, which trades the ordering guarantee for expected-case-only linear time).
   - **(c) closest pair on a line**: this is Section 4.1's "Closest pair" bullet verbatim — sort the numbers (`O(n log n)`), then the closest pair must be adjacent in sorted order, so one linear scan over adjacent pairs (`O(n)`) finds it. Total `O(n log n)`, and the *proof* that adjacency suffices (any two non-adjacent sorted elements have something closer sitting between them) is exactly why this reduction is correct, not just convenient.

5. **Derive a recurrence.** `T(n) = 3T(n/3) + O(n)`, so `a = 3`, `b = 3`, `f(n) = O(n)`. Here `log_b(a) = log_3(3) = 1`, so `n^(log_b a) = n^1 = n`. Since `f(n) = Θ(n) = Θ(n^(log_b a))`, this is **Master Theorem Case 2** (equal work per level), giving `T(n) = Θ(n^(log_b a) · lg n) = Θ(n log n)` — the same asymptotic bound as mergesort, despite splitting into 3 pieces instead of 2, because the extra branching factor is exactly offset by each piece being proportionally smaller.

6. **Explain the external-sorting shift.** Once a dataset is too large to fit in main memory, the dominant cost stops being the number of comparisons an algorithm makes and becomes the number of disk block reads/writes, because disk seek time is enormous relative to in-memory comparison time and reading one byte costs about the same as reading an entire block once the disk head is positioned. This makes the in-memory comparison-count differences between heapsort and quicksort essentially irrelevant at that scale — the real engineering problem is keeping the algorithm fed from disk without ever stalling waiting for I/O. The data structure that remains central is the **priority queue / heap**: practical external sorting is a multiway mergesort where a heap holding the current top block of each of `k` sorted runs (kept entirely in RAM) lets you repeatedly extract the next globally-smallest element cheaply, reloading a run's next disk block only once its current in-memory block is exhausted.
