---
title: "Chapter 2.2 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 2.2 — Quiz
Unit note: [[Chapter 2.2 - Mergesort]] · Answers: [[Chapter 2.2 - Quiz - Answers]]

## Medium

**M1.** What is mergesort's primary disadvantage compared to the elementary sorts of Section 2.1?
A. It is not guaranteed to produce a correctly sorted result
B. It requires extra space proportional to N
C. It cannot be implemented recursively
D. It only works on arrays of primitive types

**M2.** What recurrence describes top-down mergesort's compare count C(N)?
A. C(N) = C(N-1) + 1
B. C(N) = C(⌊N/2⌋) + C(⌈N/2⌉) + N
C. C(N) = 2·C(N) + N
D. C(N) = C(N/2) × N

**M3.** In bottom-up mergesort, what happens to the subarray size `sz` after each pass?
A. It decreases by 1
B. It doubles
C. It is set to N/2 permanently
D. It is divided by 3

**M4.** What is a "compare-based" sorting algorithm, per this section's definition?
A. One that only learns about items by comparing keys pairwise
B. One that compares the sizes of input arrays before choosing a strategy
C. Any algorithm implemented using the Comparable interface in Java specifically
D. An algorithm that compares its own running time against a benchmark

**M5.** Which sorting improvement, applied to mergesort, makes sorting an already-sorted array run in linear time?
A. Using insertion sort for small subarrays
B. Skipping the merge() call when a[mid] <= a[mid+1]
C. Switching between the array and an auxiliary array at each recursion level
D. Increasing the array's initial capacity

## Hard

**H1.** Why does Proposition F's proof hold "no matter what the input values are and no matter in what order they appear"?
A. Because the recurrence C(N) = C(⌊N/2⌋) + C(⌈N/2⌉) + N is derived purely from the algorithm's recursive structure, not from any assumption about the data's values or order
B. Because mergesort always randomizes the input before sorting
C. Because the proof only applies to arrays of distinct values
D. Because Java's Comparable interface guarantees worst-case behavior

**H2.** What do Propositions F and H have in common, and why?
A. Nothing — they describe unrelated algorithms with different bounds
B. They state identical compare/access bounds for top-down and bottom-up mergesort respectively, because both algorithms perform the same total merging work, just organized differently (recursively vs. iteratively)
C. They both apply only to arrays whose length is a power of 2
D. They both describe mergesort's space usage, not time

**H3.** In the proof of Proposition I, why must the compare tree have at least N! leaves?
A. Because N! is the minimum number of compares needed
B. Because there are N! distinct permutations of N distinct keys, and the algorithm must correctly report each one — missing a leaf means failing on that permutation
C. Because binary trees must have a power-of-2 number of leaves
D. Because N! is the height of a balanced binary tree

**H4.** Why is mergesort called "asymptotically optimal" specifically among compare-based algorithms, rather than optimal in an unqualified sense?
A. Because the term "optimal" is just marketing language with no precise meaning here
B. Because its worst-case compare count (~N lg N, Proposition H) matches the proven lower bound for any compare-based algorithm (~N lg N, Proposition I) — but algorithms that aren't restricted to comparisons (e.g. radix sort) can potentially do better
C. Because mergesort is optimal in every possible respect, including space usage
D. Because no one has yet found a faster algorithm, though one might exist

**H5.** Why does the book avoid tightening the definition of "optimal" to mean "uses precisely lg(N!) compares"?
A. Because lg(N!) is not computable for large N
B. Because the difference between an algorithm using exactly lg(N!) compares and one using ~N lg N (like mergesort) would be indistinguishable in practice for large N
C. Because mergesort never gets close to lg(N!) compares
D. Because lg(N!) is always larger than N lg N

## Very Hard

**V1.** An array of N items contains exactly two distinct values, each appearing N/2 times, arranged so that one value is in all odd positions and the other in all even positions. According to the book's Q&A, what is mergesort's running time on this array (with the "skip merge if already in order" optimization applied), and why?
A. Linear, because there are only two distinct values
B. Linearithmic (N log N) — because this specific arrangement still satisfies the same recurrence as fully distinct keys; the "already sorted" shortcut only helps when a[mid] <= a[mid+1] actually holds at each merge boundary, which this alternating pattern does not guarantee
C. Quadratic, because duplicate values always slow mergesort down
D. Constant, because mergesort detects duplicate values immediately

**V2.** Combining Propositions F, G, and I: suppose someone claims to have invented a new compare-based sorting algorithm that uses only 0.3·N lg N compares in the worst case for all N. Based on this section, what should you conclude?
A. This is plausible and represents a genuine improvement over mergesort
B. This is impossible — Proposition I proves any compare-based algorithm needs at least ~N lg N compares in the worst case (specifically ≥ lg(N!), which is not a constant factor smaller than N lg N for any fixed constant below 1), so no compare-based algorithm can systematically beat mergesort's asymptotic compare count by a constant factor
C. This is possible only if the algorithm doesn't use recursion
D. This is impossible only for arrays with duplicate keys

**V3.** The book notes mergesort is "not optimal with respect to space usage." Explain the precise sense in which Proposition J's "optimality" claim does NOT contradict this.
A. It's a contradiction — the two claims cannot both be true
B. Proposition J's optimality claim is scoped specifically to compare count under the compare-based model, not to space usage or any other resource — an algorithm can be asymptotically optimal along one dimension (compares) while being suboptimal along another (space), since these are entirely separate measures with separate lower-bound arguments
C. Mergesort is actually optimal in space too, and the book is simply wrong
D. "Optimal" always implies optimality across all possible resource dimensions simultaneously, so this is an error in the text

**V4.** Why does natural mergesort (Exercise 2.2.16, which finds existing sorted runs before merging) potentially perform much better than standard bottom-up mergesort on partially-sorted real-world data, despite both sharing the same N lg N worst-case guarantee?
A. They don't differ — both always perform identically on all inputs
B. Natural mergesort's number of passes depends on the number of pre-existing "maximal increasing sequences" in the data rather than being fixed at ⌊lg N⌋ — on data with long natural runs (common in real-world partially-sorted data), it needs far fewer passes, achieving close to linear time, while standard bottom-up mergesort always performs the full ⌊lg N⌋ passes regardless of existing order
C. Natural mergesort uses quicksort internally for extra speed
D. Natural mergesort has a better worst-case bound than standard mergesort
