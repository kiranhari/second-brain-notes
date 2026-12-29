---
title: "Chapter 2 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 2 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 2 - Selection Sort]]. No answers here — see [[Chapter 2 - Quiz - Answers]].

## Medium

**M1.** What is the defining structural difference between an array and a linked list?
A. Arrays can only store numbers; linked lists can store any type
B. Arrays store elements contiguously in memory; linked lists scatter elements, each storing the next one's address
C. Linked lists are always sorted; arrays are never sorted
D. Arrays are a Python-only concept; linked lists exist in every language

**M2.** What is the Big O running time of reading an arbitrary element by index from an array?
A. O(n)
B. O(log n)
C. O(1)
D. O(n²)

**M3.** What is the Big O running time of inserting an element at a known node in a linked list (where you already hold a reference to that node)?
A. O(1)
B. O(n)
C. O(log n)
D. O(n²)

**M4.** According to the chapter, what is selection sort's overall Big O running time?
A. O(n)
B. O(log n)
C. O(n log n)
D. O(n²)

**M5.** In the chapter's reasoning for selection sort's running time, why does an O(n) scan "done n times" become O(n²) rather than something smaller, even though each successive scan is over a shrinking list?
A. Because Big O always rounds up to the next-highest common class
B. Because Big O notation ignores constant factors, so the true O(n × 1/2 × n) collapses to O(n²)
C. Because the shrinking doesn't actually happen in the book's code
D. Because selection sort re-scans elements it has already sorted

## Hard

**H1.** Why does the chapter say arrays are used more often than linked lists in practice, beyond the random-access point?
A. Linked lists are harder to implement correctly in any language
B. Arrays benefit from CPU caching because their elements are contiguous, letting the computer read ahead efficiently; linked lists can't benefit the same way because the next address isn't known until the current node is read
C. Linked lists always use less memory, so arrays are preferred only for speed
D. Arrays are the only structure that supports the `pop()` operation

**H2.** The chapter notes linked-list insertions/deletions are O(1) only under a specific condition. What is that condition?
A. The list must contain fewer than 100 elements
B. You must already have instant (direct) access to the node where the insertion/deletion happens
C. The list must be doubly linked, not singly linked
D. The elements must already be sorted

**H3.** A colleague benchmarks selection sort on an already-sorted 1,000-element list and on a randomly-shuffled 1,000-element list, expecting the sorted case to run noticeably faster. What does the chapter's own description of `find_smallest` imply about this expectation?
A. The expectation is correct — selection sort skips elements it detects are already in order
B. The expectation is incorrect — `find_smallest` always scans every remaining element regardless of order, so selection sort does the same amount of work either way
C. The expectation is correct, but only for lists under 100 elements
D. Selection sort cannot run on already-sorted input at all

**H4.** Facebook's hybrid structure from the chapter (an array of 26 slots, each pointing to a linked list of usernames by first letter) is best described as a conceptual precursor to which data structure covered later in the book?
A. A binary search tree
B. A hash table
C. A graph
D. A queue

**H5.** Which pair correctly matches a run-time class to the chapter's own array/linked-list comparison table?
A. Array reading → O(n); Array insertion → O(1)
B. Linked list reading → O(1); Linked list insertion → O(n)
C. Array reading → O(1); Linked list insertion → O(1)
D. Array insertion → O(1); Linked list reading → O(1)

## Very Hard

**V1.** You need to store a dataset that is searched via binary search extremely frequently but only rarely has new elements added (and when added, a batch of many new elements is appended and re-sorted all at once, not one at a time). Given the chapter's reasoning, which structure best fits this workload?
A. A linked list, because linked lists are always the safer default
B. An array, because the workload is read-random-access-dominated, and the costly insert operation happens rarely and in batch rather than one at a time
C. Neither — binary search cannot be performed on any structure covered in this chapter
D. It doesn't matter; both structures perform identically for this workload

**V2.** The chapter's own worked numbers show that checking a shrinking list (n, then n−1, then n−2, ..., 1) averages out to checking 1/2 × n elements per pass. Given that selection sort does this average-sized scan n times, which of the following is the most precise reason the final classification is still written as O(n²) and not O(n²/2)?
A. O(n²/2) and O(n²) describe fundamentally different growth rates
B. Big O notation is defined to discard constant multiplicative factors (like 1/2), since they don't affect how the running time scales as n grows — both describe the same growth class, conventionally written O(n²)
C. The book made an arithmetic error that later editions correct
D. O(n²/2) is only valid for even values of n

**V3.** Given what the chapter establishes about caching and contiguous memory, which scenario would most undermine an array's practical (not just Big O) read-speed advantage over a linked list?
A. Storing very large elements where each individual element already exceeds a full cache line, so prefetching adjacent elements provides little additional benefit
B. Using an array of exactly 10 elements
C. Sorting the array before reading from it
D. Switching the array's element type from integers to floating-point numbers

**V4.** Selection sort and a hypothetical "selection sort variant" that also tracks the *second*-smallest element on every pass (to save one future comparison) would still be classified with which Big O running time, and why?
A. O(n), because tracking two values instead of one halves the work
B. O(n²), because Big O ignores constant-factor optimizations like this one — the dominant n-times-n scanning structure is unchanged
C. O(log n), because tracking more information always improves the growth class
D. O(n³), because tracking two values triples the comparisons

**V5.** Per this chapter and Chapter 1's shared framing of Big O, which statement correctly relates selection sort's O(n²) classification to the *actual* number of comparisons it performs on a list of exactly 10 elements?
A. It performs exactly 100 comparisons, because 10² = 100
B. It performs n(n−1)/2 = 45 comparisons (the real formula), and O(n²) is the asymptotic growth-rate classification of that formula — not a literal operation count for any specific n
C. O(n²) guarantees exactly n² operations for every input, by definition
D. The number of comparisons cannot be determined without running the code
