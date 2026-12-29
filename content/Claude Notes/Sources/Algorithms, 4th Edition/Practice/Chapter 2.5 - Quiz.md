---
title: "Chapter 2.5 — Quiz"
tags: [book-notes, algorithms, practice, quiz]
---

# Chapter 2.5 — Quiz

## Medium
1. Define stability in a sorting algorithm.
2. Which two sorts covered in this chapter are stable? Which four are not?
3. What is "pointer sorting," and why does it make exchanges inexpensive in Java specifically?
4. What problem does a `Comparator` solve that `Comparable` alone cannot?
5. State Property T in your own words. Is it a proven theorem or an empirical hypothesis?

## Hard
6. What is a "reduction" in algorithm design? Give one concrete example from this section.
7. Explain how the duplicate-counting reduction turns an O(N²) problem into an O(N log N) one.
8. State Proposition U, and explain why finding the median specifically costs `~(2 + 2 ln 2)N` compares on average.
9. Why does Java's `Arrays.sort()` use different algorithms for primitive types versus reference types?
10. Describe how the A* algorithm uses a priority queue, and name the one design choice (besides the queue mechanics) that determines its effectiveness.

## Very Hard
11. The `select()` method and quicksort share the same `partition()` subroutine, yet `select()` runs in linear time on average while quicksort runs in linearithmic time. Explain precisely why discarding one partition (instead of recursing into both) changes the asymptotic complexity class.
12. Property T claims quicksort is the fastest general-purpose sort, yet the book recommends mergesort whenever stability is required and space is available. Reconcile these two statements without treating either as wrong.
13. Longest-processing-time-first scheduling (using a priority queue of M processors) is described as producing "a good schedule" for an NP-hard load-balancing problem, not an optimal one. Explain, from first principles, why an efficient priority-queue-based algorithm can still fail to be optimal for an NP-hard problem, and what "good" is actually guaranteeing instead.
14. Trace through why insertion sort's inner-loop condition (a strict `<`, not `<=`) is specifically what makes it stable, and explain why the same strict-inequality trick would NOT make selection sort stable even if you changed its inner comparison the same way.
