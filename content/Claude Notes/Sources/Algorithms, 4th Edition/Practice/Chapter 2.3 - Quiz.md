---
title: "Chapter 2.3 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 2.3 — Quiz
Unit note: [[Chapter 2.3 - Quicksort]] · Answers: [[Chapter 2.3 - Quiz - Answers]]

## Medium

**M1.** What two properties does quicksort combine that no previously covered sort in this book combines?
A. Stability and linear time
B. In-place sorting and N log N average time
C. Zero compares and zero exchanges
D. Guaranteed worst-case N log N time and no recursion

**M2.** Why does quicksort shuffle the array before sorting?
A. To make the output appear more random for debugging
B. To eliminate dependence on the input's initial order, protecting against worst-case performance
C. Because Java requires arrays to be randomized before sorting
D. To reduce the number of exchanges needed

**M3.** What is the average number of compares quicksort uses to sort N distinct keys (Proposition K)?
A. ~N lg N
B. ~2N ln N
C. ~N²/2
D. ~N

**M4.** What is quicksort's worst-case compare count (Proposition L)?
A. ~N lg N
B. ~2N ln N
C. ~N²/2
D. ~log N

**M5.** In 3-way partitioning, what happens to an item equal to the pivot during the scan?
A. It is swapped with a[lt] and lt is incremented
B. It is swapped with a[gt] and gt is decremented
C. The scan index i is simply incremented, with no swap
D. It triggers immediate termination of the partition

## Hard

**H1.** Why is quicksort typically faster than mergesort in practice, despite using about 39% more compares on average?
A. Quicksort uses extra memory, which speeds up data access
B. Quicksort's inner loop does far less data movement per compare than mergesort's
C. Mergesort cannot be implemented recursively
D. Quicksort always has a smaller recursion depth

**H2.** Why does stopping the partition's left and right scans at keys equal to the pivot (rather than scanning past them) matter for performance, even though it causes some "unnecessary" exchanges?
A. It has no real performance impact, only cosmetic code simplicity
B. It is what prevents quadratic running time in arrays with many duplicate or equal keys
C. It reduces the number of comparisons needed to exactly N
D. It is required for the recursion to terminate at all, regardless of key distribution

**H3.** What is the Shannon entropy H used for in Propositions M and N?
A. It measures the randomness of the shuffle algorithm
B. It generalizes the N!-based lower bound (Proposition I) to account for the actual frequency distribution of (possibly duplicate) key values
C. It determines the optimal cutoff value M for switching to insertion sort
D. It measures the depth of the recursion tree

**H4.** Why does 3-way quicksort's worst case occur specifically when all keys are distinct?
A. Because distinct keys always produce unbalanced partitions
B. Because with all-distinct keys, the "equal to pivot" region can only ever hold one element (the pivot itself), so 3-way partitioning can't do any better than ordinary 2-way partitioning
C. Because 3-way partitioning requires duplicate keys to function at all
D. Because distinct keys require more memory to store

**H5.** According to Proposition L's statistical argument, why is quicksort's worst case "safe to ignore" in practice despite being mathematically possible?
A. The worst case has been mathematically proven to never occur
B. The standard deviation of the compare count (~0.65N) is small relative to the average, making large deviations from the average (toward the worst case) extremely improbable for sizable N, as shown via Chebyshev's inequality
C. Modern computers are fast enough that even quadratic time is acceptable
D. Random shuffling makes the worst case literally impossible, with zero probability

## Very Hard

**V1.** Combining Propositions I, J, K, and M: explain precisely why 3-way quicksort's entropy-optimality (Proposition N) does not contradict mergesort's proven optimality (Proposition J) from Section 2.2.
A. It does contradict it — one of the two results must be wrong
B. Proposition J addresses worst-case performance across all possible inputs with no assumed structure, while Propositions M and N address optimality given known information about the input's key-value distribution (its entropy) — these are different, compatible notions of optimality answering different questions
C. Proposition J only applies to arrays smaller than a certain size
D. 3-way quicksort is not actually a compare-based algorithm, so Proposition J's lower bound doesn't apply to it

**V2.** An array has N items with only k=2 distinct key values, evenly split. Using H = lg N for distinct keys as a baseline, and the fact that entropy is maximized when probabilities are as spread out as possible, what can you conclude about 3-way quicksort's running time on this array compared to an array of N fully distinct keys?
A. It will take exactly the same time either way, since compares don't depend on key values
B. The entropy H for only 2 equally-frequent distinct values is much smaller than lg N (it's just 1 bit, i.e. H=1), so by Proposition N, 3-way quicksort's ~(2 ln 2)NH compares drops to approximately 2N ln 2 total — linear in N, dramatically faster than the ~2N ln N needed for N fully distinct keys
C. It will always be slower, since duplicate keys always slow down comparison-based sorts
D. The running time is undefined because entropy cannot be computed for non-distinct keys

**V3.** Why does the book say finding the exact median to guarantee a perfectly balanced partition "far exceeds the 39 percent savings available" — what does this reveal about the relationship between a lower bound's existence and whether it's worth chasing in practice?
A. Finding the median is actually impossible, so the comparison is moot
B. Known linear-time median-finding algorithms are themselves built on quicksort-style partitioning and carry significant constant-factor overhead, so the guaranteed-balanced-partition benefit (at most ~39%) is smaller than the cost of achieving it — illustrating that a theoretically available improvement isn't automatically worth implementing if its own overhead exceeds its benefit
C. Median-finding would make quicksort unstable
D. The median only helps for arrays smaller than 1000 elements

**V4.** A systems programmer argues: "Since Proposition L proves quicksort can be O(N²) in the worst case, and mergesort is guaranteed O(N log N) always, we should always prefer mergesort." Identify the flaw in this reasoning, using this section's own statistical argument.
A. There is no flaw — mergesort should always be preferred
B. The argument ignores that, with proper randomization, quicksort's worst case is so statistically improbable (per Chebyshev's inequality bound) that it can be safely disregarded in nearly all practical contexts, while quicksort's typical-case speed advantage (lower constant factor from less data movement) is realized on essentially every run — the "guarantee" mergesort offers protects against a risk that is, practically speaking, negligible for a properly randomized quicksort
C. Quicksort is actually always faster than mergesort with no exceptions
D. Mergesort's O(N log N) bound is also only probabilistic, so the comparison is invalid
