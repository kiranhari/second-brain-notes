---
title: "Chapter 3 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 3 — Exercises

Applied practice questions for [[Chapter 3 - Recursion]]. No answers here — see [[Chapter 3 - Exercises - Answers]].

1. Trace `fact(4)` by hand the way the chapter traces `fact(3)`: write out every stack frame that gets pushed, each frame's own copy of `x`, the order frames get popped, and the final returned value.

2. A teammate writes this function to sum a list recursively:
   ```python
   def sum_list(arr):
       return arr[0] + sum_list(arr[1:])
   ```
   Will this terminate for any input? If not, identify exactly what's missing and fix it.

3. The book's `look_for_key` recursive version has no explicit `pile` variable, yet correctly tracks which boxes remain unsearched. Explain, in your own words, *where* that tracking information actually lives while the function is running, and what would have to go wrong for it to be lost.

4. Rewrite the book's recursive `countdown(i)` function as an iterative version using a `while` loop instead of recursion, and explain in one sentence how its memory usage differs from the recursive version as `i` grows large.

5. Suppose you must recursively process a user-supplied list that could contain anywhere from 10 to 10,000,000 items, one recursive call per item. Walk through what would actually happen when you run this in Python, and what you'd change about the implementation and why.

6. The chapter says recursion's benefit is for "the programmer," not "the program." Describe one realistic situation in your own work (or a hypothetical one) where you would deliberately choose a recursive solution *despite* knowing a loop would perform better, and justify the choice.
