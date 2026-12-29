---
title: "Chapter 4 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 4 — Exercises

Applied practice questions for [[Chapter 4 - Quicksort]]. No answers here — see [[Chapter 4 - Exercises - Answers]].

1. Write out the code for the recursive `sum()` function described in the chapter (not the loop version) and trace it by hand for `sum([2, 4, 6])`.

2. Write a recursive function `count(list)` to count the number of items in a list, without using `len()`.

3. Write a recursive function `max_num(list)` to find the maximum number in a list, using divide and conquer.

4. Binary search (chapter 1) is also a D&C algorithm. State its base case and its recursive case, in the same style the chapter uses for quicksort.

5. Trace `quicksort([5, 2, 9, 1, 7])` by hand using the book's exact algorithm (pivot = first element of each (sub-)array). Show the pivot, `less`, and `greater` at every recursive call, down to the base case.

6. You're told an array is already sorted in **descending** order, and your quicksort implementation always picks the **last** element as the pivot. Will this hit the best case, the worst case, or something in between? Justify your answer using the chapter's own call-stack reasoning.

7. Big-O practice (from the book's own end-of-section exercises) — state the Big O running time for each of the following, where `n` is the array length:
   a. Printing the value of each element in an array.
   b. Doubling the value of each element in an array.
   c. Doubling the value of just the first element in an array.
   d. Creating a multiplication table using all elements in the array (multiply every element by the first element, then by the second, then by the third, and so on).

8. Explain, using the chapter's "constant factor" discussion, why two algorithms both classified as O(n log n) can still have meaningfully different real-world running times — and name the pair of algorithms the chapter uses to illustrate this.

9. An array consists entirely of the same repeated value (e.g., `[4, 4, 4, 4, 4, 4]`). Using the book's exact `quicksort()` code (pivot = first element, `less` defined as `<=` pivot), what happens to the partition at every level? What Big O class does this produce, and why does randomizing the pivot *not* fix it?
