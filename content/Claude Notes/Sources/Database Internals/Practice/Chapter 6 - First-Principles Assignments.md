---
title: "Chapter 6 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 6 — First-Principles Assignments

No answers here — see [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - First-Principles Assignments - Answers]].

### Assignment 1 — "Copy-on-write B-Trees trade space and CPU for concurrency simplicity, and this trade is usually worth it"
1. Restate this claim in one sentence, without using the word "copy."
2. Name the assumption about tree height and update frequency this claim depends on.
3. What are the ground truths about B-Tree shallowness and page-copy cost that make the trade favorable?
4. Rebuild the argument for why this trade is "usually" worth it from those ground truths.
5. Find the boundary: describe a workload where the copying cost would actually dominate and make this a poor trade.

### Assignment 2 — "Bw-Trees relocate concurrency cost rather than eliminating it"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about read frequency and update frequency this claim depends on.
3. What are the ground truths about delta-chain length and read cost that support this claim?
4. Rebuild the argument for why "latch-free" doesn't mean "free."
5. Find the boundary: describe a workload (in terms of read/write ratio and update rate) where a Bw-Tree's tradeoff would clearly beat a latch-based B-Tree's, and one where it clearly would not.
