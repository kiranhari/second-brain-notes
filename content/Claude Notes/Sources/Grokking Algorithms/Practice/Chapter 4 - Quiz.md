---
title: "Chapter 4 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 4 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 4 - Quicksort]]. No answers here — see [[Chapter 4 - Quiz - Answers]].

## Medium

**M1.** What are the two steps of divide and conquer, as stated in the chapter?
A. Write the loop version first, then convert it to recursion
B. Figure out the base case, then divide or decrease the problem until it becomes the base case
C. Pick a pivot, then sort the two halves independently
D. Find the smallest element, then the largest element

**M2.** In the book's quicksort code, what is chosen as the pivot?
A. A randomly chosen element
B. The median of the array
C. The first element of the array
D. The last element of the array

**M3.** What is quicksort's base case?
A. An array with exactly two elements
B. An array that is already sorted
C. An array with 0 or 1 elements
D. An array where every element equals the pivot

**M4.** According to the chapter, what is quicksort's worst-case Big O running time?
A. O(log n)
B. O(n log n)
C. O(n)
D. O(n²)

**M5.** What is quicksort's average-case Big O running time, per the chapter?
A. O(n log n)
B. O(n²)
C. O(n)
D. O(log n)

## Hard

**H1.** Why does picking the first element as pivot on an already-sorted array produce quicksort's worst case?
A. Sorted arrays cannot be partitioned at all
B. The first element is always the minimum of what remains, so one sub-array is always empty and only one element is removed per level
C. Sorted arrays require an extra pre-processing step that quicksort doesn't have
D. The pivot ends up being compared against itself, causing an infinite loop

**H2.** The chapter derives quicksort's total running time as (height of the call stack) × (work done per level). What is the work done per level, regardless of how balanced the partition is?
A. O(1)
B. O(log n)
C. O(n)
D. O(n²)

**H3.** Two sorting algorithms are both classified as O(n log n). According to the chapter's "constant factor" discussion, what does this guarantee about their real-world speed?
A. They will always take exactly the same number of seconds
B. Nothing — the hidden constant factor can make one consistently faster than the other even though both share the same Big O class
C. The one with simpler code is always faster
D. Big O notation guarantees the one implemented first will be faster

**H4.** Why does the chapter say quicksort is often faster than merge sort in practice, even though both can be O(n log n)?
A. Merge sort is only O(n log n) in its worst case, not its average case
B. Quicksort has a smaller constant factor in typical implementations and hits its average case far more often than its worst case
C. Merge sort cannot be implemented recursively
D. Quicksort always uses less memory than merge sort, which is the only factor that matters

**H5.** What distinguishes quicksort's best-case call-stack height from its worst-case call-stack height?
A. Best case: O(1); worst case: O(n)
B. Best case: O(log n); worst case: O(n)
C. Best case: O(n); worst case: O(n log n)
D. Best case and worst case always have the same call-stack height

## Very Hard

**V1.** The chapter states "the best case is also the average case" for quicksort when the pivot is chosen randomly. What is the most precise reason this is true?
A. Random pivots always land exactly on the median, guaranteeing a perfect split every time
B. A uniformly random pivot has a high probability of landing within a "good enough" central range on each call, so the typical (expected) split is close enough to balanced that the expected call-stack depth stays O(log n)
C. It isn't actually true — the chapter is simplifying for beginners and the real average case is worse than the best case
D. Random pivots eliminate the possibility of an O(n²) run entirely

**V2.** An array has every element identical (e.g., all `4`s). Using the book's exact Lomuto-style partition (`less` = elements `<=` pivot), what happens even with a randomly chosen pivot?
A. The partition becomes perfectly balanced because randomization fixes all degenerate cases
B. `less` absorbs every other element and `greater` is always empty, regardless of which identical element was chosen as pivot, still producing O(n²)
C. The algorithm throws an error because it cannot compare equal elements
D. `greater` absorbs every other element and `less` is always empty

**V3.** A production system sorts request IDs that arrive in a near-sorted (slightly shuffled but mostly increasing) order, using a hand-rolled quicksort with a fixed first-element pivot. Based on this chapter's reasoning, what's the most likely practical outcome?
A. No risk at all — near-sorted data is the best case for any sorting algorithm
B. Performance close to the worst case (O(n²)-like behavior), because near-sorted input with a fixed-position pivot tends to produce consistently unbalanced partitions, just as with a fully sorted array
C. Performance identical to a fully random array, since quicksort ignores existing order entirely
D. The algorithm will fail to terminate on near-sorted input

**V4.** Given the chapter's own derivation (total time = call-stack height × O(n) work per level), what total running time results from a call-stack height of exactly O(√n) (hypothetically, if a pivot strategy produced this height)?
A. O(n²)
B. O(n log n)
C. O(n × √n), i.e., O(n^1.5)
D. O(√n)

**V5.** Which statement most accurately captures why "divide and conquer" is a technique, not an automatic performance guarantee, based on this chapter?
A. D&C algorithms are always O(log n) by definition
B. A D&C algorithm's actual running time depends entirely on how balanced each division is; an unbalanced division (as with a badly chosen quicksort pivot) can degrade all the way to the same Big O class as a non-D&C algorithm like selection sort
C. D&C only applies to sorting algorithms, not to any other type of problem
D. D&C algorithms never have a worst case, only a best case
