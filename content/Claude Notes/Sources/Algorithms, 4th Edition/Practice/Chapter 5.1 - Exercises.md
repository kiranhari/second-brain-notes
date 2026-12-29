---
title: "Chapter 5.1 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 5.1 — Exercises
Unit note: [[Chapter 5.1 - String Sorts]]

1. **Trace LSD.** Give the state of the array after each pass of LSD string sort on the keys: `no is th ti fo al go pe to co to th ai of th pa` (each key has 2 characters, so there are 2 passes).
2. **Trace MSD.** Trace the top-level recursive calls MSD string sort makes sorting the same keys from Q1 (no cutoff to insertion sort).
3. **Why stability matters for LSD.** Explain, using the proof structure from the note, why LSD string sort would produce incorrect results if key-indexed counting were not stable.
4. **MSD worst case.** Explain why a file of N copies of the exact same string is MSD string sort's worst case, in terms of both time and extra space.
5. **Design check.** A colleague sorting IP addresses (stored as 4 dot-separated byte values, fixed format) is deciding between LSD and 3-way string quicksort. Which should they pick, and why?
6. **3-way string quicksort trace.** Trace the top-level 3-way partition 3-way string quicksort performs on the keys: `she sells seashells by the sea shore`.
