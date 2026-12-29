---
title: "Chapter 1 - Quiz"
tags: [book-notes, algorithms, practice, trial-unit]
---

# Chapter 1 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 1 - Introduction to Algorithms]]. No answers here — see [[Chapter 1 - Quiz - Answers]].

## Medium

**M1.** What is the precondition binary search requires of its input list?
A. The list must contain only integers
B. The list must already be sorted
C. The list must have an even number of elements
D. The list must fit entirely in memory

**M2.** In the book's number-guessing example, what is the maximum number of guesses needed to find a number between 1 and 100 using binary search?
A. 100
B. 50
C. 10
D. 7

**M3.** What does Big O notation primarily measure?
A. The exact number of seconds an algorithm takes to run
B. How the number of operations grows as input size grows
C. The amount of memory an algorithm consumes
D. How many lines of code the algorithm requires

**M4.** What is the Big O running time of simple (linear) search?
A. O(1)
B. O(log n)
C. O(n)
D. O(n²)

**M5.** According to the chapter, log₂ 8 equals which value, and why?
A. 4, because 8 ÷ 2 = 4
B. 3, because 2³ = 8
C. 8, because log is always equal to the input
D. 2, because 8 ÷ 4 = 2

## Hard

**H1.** Bob benchmarks simple search and binary search on a 100-element list and gets 100 ms and 7 ms respectively. He concludes binary search is always "about 15× faster." What is the core error in this reasoning?
A. His millisecond measurements must be wrong
B. He assumed a ratio measured at one input size holds at other input sizes, which doesn't apply when the two algorithms belong to different Big O classes
C. Simple search is actually faster than binary search in all cases
D. Big O notation cannot be used to compare two different algorithms

**H2.** A list of 1,024 sorted elements is searched with binary search. Doubling the list to 2,048 elements changes the worst-case number of steps from 10 to approximately:
A. 20
B. 11
C. 1,024
D. 5

**H3.** Which of these best explains why binary search cannot be meaningfully applied to a singly linked list in O(log n) time, even if the linked list's values are sorted?
A. Linked lists cannot store sorted data
B. Reaching the "middle" element of a linked list requires walking through roughly half its nodes, so the random-access assumption binary search depends on doesn't hold
C. Linked lists do not support comparison operators
D. Binary search only works on data types that support indexing syntax like `arr[i]`

**H4.** You found your target on the very first guess while running simple search. What is the correct Big O classification of that specific run, per the chapter's own worst-case framing?
A. O(1), because that's what actually happened
B. O(log n), because you got lucky
C. O(n), because Big O describes the algorithm's worst-case guarantee, not this run's actual outcome
D. Big O doesn't apply to individual runs, only to the algorithm as an abstract concept

**H5.** Which pair correctly matches a Big O class to the chapter's own example algorithm for it?
A. O(n log n) → selection sort
B. O(n²) → quicksort
C. O(n!) → the traveling salesperson problem (brute force)
D. O(log n) → simple search

## Very Hard

**V1.** You need to sort an unsorted list of 50 items and then perform exactly **one** lookup against it. Using the chapter's own run-time reasoning (sorting costs O(n log n); binary search costs O(log n); linear scan costs O(n)), which approach is actually cheaper in total operations for this one-off case?
A. Sort then binary-search, because O(log n) always beats O(n)
B. A single linear scan, because the one-time sorting cost (O(n log n)) is not amortized across multiple lookups and dominates the total
C. They are mathematically identical in total cost
D. Neither — you must always sort data before searching it, regardless of how many lookups will occur

**V2.** The chapter states average-case vs. worst-case analysis is deferred to a later chapter. Given that, which statement about this chapter's Big O claims is most accurate?
A. This chapter's O(n) and O(log n) labels for simple/binary search already describe average-case behavior
B. This chapter's O(n) and O(log n) labels describe worst-case behavior only; average-case analysis for other algorithms (like quicksort) is introduced later
C. Big O notation is only ever used for average-case analysis
D. Worst-case and average-case are always identical for search algorithms

**V3.** Two different O(n) algorithms, Algorithm X and Algorithm Y, are run on inputs of increasing size. Algorithm X is measured as being 3× faster than Algorithm Y at n=1,000. Based purely on their shared Big O class (not on this chapter's binary-vs-simple-search scenario), what would you expect at n=1,000,000?
A. The ratio would grow dramatically, similar to the binary-vs-simple-search case
B. The ratio would roughly stay around 3×, since both belong to the same O(n) class and differ only by a constant factor
C. Algorithm Y would become faster than Algorithm X
D. It's impossible to predict anything about two O(n) algorithms

**V4.** The chapter shows that folding paper in half 4 times produces 16 boxes from 4 operations (O(log n)). If you needed 1,048,576 boxes (2²⁰) using the same folding approach, how many folds (operations) would it take?
A. 1,048,576
B. 524,288
C. 20
D. 10

**V5.** Which scenario would most directly *break* binary search's O(log n) guarantee, even though the underlying list is technically sorted?
A. The list contains negative numbers
B. The list is stored on a medium where accessing any arbitrary index costs O(n) instead of O(1) (e.g., reading sequentially from a tape or a slow network stream)
C. The list has duplicate values
D. The list has more than 1,000 elements
