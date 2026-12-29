---
title: "Chapter 2.1 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 2.1 — Quiz
Unit note: [[Chapter 2.1 - Elementary Sorts]] · Answers: [[Chapter 2.1 - Quiz - Answers]]

## Medium

**M1.** How many exchanges does selection sort always use to sort an array of length N, regardless of initial order?
A. 0
B. N
C. N²/2
D. N log N

**M2.** What is the best-case number of compares for insertion sort on an array of length N?
A. 0
B. N-1
C. N²/4
D. N²/2

**M3.** What is an "inversion"?
A. A pair of entries that are equal
B. A pair of entries that are out of order relative to each other
C. The midpoint of an array during a sort
D. Any exchange performed by selection sort

**M4.** What property must a valid `compareTo()` implementation satisfy, besides returning negative/zero/positive values correctly?
A. It must always return 0 for equal objects, regardless of type
B. It must define a total order: reflexive, antisymmetric, and transitive
C. It must use all of an object's instance variables
D. It must run in constant time

**M5.** What does it mean for an array to be "h-sorted"?
A. It has exactly h inversions
B. Every h-th entry, taken as a subsequence, is itself sorted
C. It was sorted using h compares
D. It is sorted except for the first h entries

## Hard

**H1.** Why is selection sort's running time described as "insensitive to input"?
A. Because it always uses exactly N exchanges and ~N²/2 compares regardless of the array's initial order
B. Because it adapts automatically to nearly-sorted input
C. Because its running time depends only on the number of distinct keys
D. Because it is immune to the effects of equal keys

**H2.** According to Proposition C, what is the exact relationship between insertion sort's exchange count and the array's inversion count?
A. They are unrelated
B. The exchange count is always exactly double the inversion count
C. The exchange count equals the inversion count exactly
D. The exchange count is the square root of the inversion count

**H3.** Why does shellsort's implementation reuse insertion sort's code almost unchanged, just with a different step size?
A. Because h-sorting a subsequence with stride h is structurally identical to ordinary insertion sort, just walking through indices spaced by h instead of 1
B. Because the book's authors wanted to minimize the amount of new code shown
C. Because Java requires all sorting algorithms to share a common implementation
D. Because insertion sort and shellsort have provably identical worst-case complexity

**H4.** What is the proven worst-case number of compares for shellsort using the `3h+1` increment sequence?
A. O(N)
B. O(N log N)
C. O(N^3/2)
D. O(N²)

**H5.** Why does the book say Property D (insertion sort vs. selection sort being within a small constant factor) is "intentionally a bit vague"?
A. Because the authors didn't have time to measure it precisely
B. Because the exact constant depends on machine-specific costs of compares/exchanges, and the property is meant to generalize across situations
C. Because the property is actually false in most cases
D. Because Java's JIT compiler makes timing measurements impossible

## Very Hard

**V1.** An array has exactly 3 inversions total. What does Proposition C guarantee about insertion sort's behavior on it, regardless of array size N?
A. It will take exactly 3 compares and 0 exchanges
B. It will use exactly 3 exchanges, and between 3 and (3 + N - 1) compares
C. It will take O(N²) time regardless, since inversions don't affect asymptotic complexity
D. It will use exactly N-1 exchanges, since that's the minimum for any non-sorted array

**V2.** Combining the chapter's input-sensitivity ideas: an array is reverse-sorted. Which statement correctly compares selection sort and insertion sort's exchange counts on it?
A. Both use the same number of exchanges, since both are O(N²) in the worst case
B. Selection sort uses N exchanges; insertion sort uses ~N²/2 exchanges (its own worst case), so selection sort does far fewer exchanges here despite both having the same asymptotic compare complexity
C. Insertion sort uses fewer exchanges than selection sort on any input, since it's generally considered the better algorithm
D. Neither algorithm needs any exchanges since the array is already fully ordered, just in the wrong direction

**V3.** Why can shellsort break the Θ(N²) barrier that both selection sort and insertion sort are stuck with, using what is essentially "insertion sort run several times"?
A. It doesn't actually break the barrier; the book's O(N^3/2) claim is only a theoretical curiosity with no real impact
B. Each h-sorting pass, by moving items long distances early with large h, makes each subsequent pass operate on an array with far fewer inversions than it would face under plain insertion sort — trading many cheap long-distance corrections now for a very cheap final pass, rather than paying for every correction one slot at a time
C. Shellsort secretly uses recursion to divide the array, like mergesort
D. Shellsort avoids compares entirely by using a fixed increment formula

**V4.** The book states no mathematical results are available for shellsort's *average*-case compares on random input, only worst-case bounds and empirical estimates. What does this imply about treating Property E (the ~N × #increments empirical bound) the same way you'd treat Proposition C?
A. Nothing — Properties and Propositions carry identical certainty and can be relied on equally
B. Property E should be trusted only as an empirically-supported hypothesis that could, in principle, be contradicted by a cleverly constructed input or a different machine's measurements, unlike Proposition C which is mathematically proven to hold universally
C. Property E is actually more reliable than Proposition C because it has more experimental support
D. Both are equally unreliable since neither has been verified on modern hardware
