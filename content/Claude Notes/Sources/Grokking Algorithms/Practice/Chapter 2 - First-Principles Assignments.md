---
title: "Chapter 2 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 2 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 2 - First-Principles Assignments - Answers]].

### Assignment 1 — Arrays beat linked lists in practice despite the textbook table
1. Restate, in one jargon-free sentence, the claim that "arrays are used more often than linked lists, even though linked lists look better for inserts/deletes."
2. Name one assumption the standard array-vs-linked-list Big O table is implicitly making that papers over this claim's real justification.
3. Argue what would happen to this claim if that assumption were false (i.e., if all memory accesses genuinely cost the same, regardless of location).
4. Identify the ground truths (more basic facts about hardware, memory, or caching) that must hold for the claim to be true at all.
5. Find one realistic situation where a linked list's theoretical insert/delete advantage would actually dominate and win out in practice, not just on paper.

### Assignment 2 — Selection sort's O(n²) is not a literal operation count
1. Restate the claim "selection sort is O(n²)" in one sentence, without using the word "quadratic."
2. Name an assumption implicit in deriving O(n²) from "O(n) work, done n times."
3. What ground truth about how Big O notation treats constant factors explains why the book is comfortable writing O(n²) even though the true average-case scan length is 1/2 × n, not n?
4. Rebuild the argument, from those ground truths, for why selection sort's *exact* comparison count (n(n−1)/2) and its Big O label (O(n²)) are both correct simultaneously, without contradiction.
5. Find the boundary: describe a realistic situation where knowing the exact comparison count (not just the Big O label) would matter for a real engineering decision.

### Assignment 3 — Selection sort is non-adaptive
1. Restate the claim "selection sort performs the same amount of work regardless of input order" in one plain sentence.
2. Name the specific mechanical feature of `find_smallest`'s code (described in the chapter) that is the direct cause of this non-adaptive behavior.
3. What ground truth about how insertion sort's inner loop works (research this if needed) explains why insertion sort does NOT share this same non-adaptive property?
4. Rebuild, from those ground truths, an argument for when you would actively prefer selection sort's non-adaptive predictability over insertion sort's input-dependent variability.
5. Find a boundary case: a real scenario (hint: think about the chapter's own note on write-costly storage media) where selection sort's specific trade-off profile (many comparisons, few writes) would be the deciding factor over all other O(n²) sorts.

### Assignment 4 — Binary search's random-access requirement rules out linked lists
1. Restate the claim that "you cannot run an efficient binary search directly on a linked list" in one plain sentence.
2. Name the assumption about linked lists (established in this chapter) that directly causes this limitation.
3. What ground truth about how binary search's O(log n) guarantee is derived (from Chapter 1's first-principles breakdown) explains exactly where this guarantee breaks down for a linked list?
4. Rebuild, from first principles, what the *actual* running time would be if you tried to binary-search a linked list anyway (i.e., walk to the midpoint each time using the only access method a linked list offers).
5. Find the boundary: under what circumstances (hint: think about the chapter's own hybrid array-of-linked-lists idea) could you still get a meaningful speedup using "list-like" structures without fully sacrificing random access?
