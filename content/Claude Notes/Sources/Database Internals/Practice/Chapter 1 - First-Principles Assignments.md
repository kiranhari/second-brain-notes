---
title: "Chapter 1 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 1 — First-Principles Assignments

No answers here — see [[Chapter 1 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, name the ground truths, rebuild the argument, find the boundary.

### Assignment 1 — "Column-oriented storage is better for analytics"
1. Restate this claim in one sentence, without using the words "column," "row," or "analytics."
2. Name one assumption this claim depends on (hint: about what "analytics" queries actually touch).
3. What are the more basic, hardware-level facts that would have to be true for this claim to hold?
4. Rebuild the argument from those facts, in your own words.
5. Describe one realistic query pattern where "analytics" would NOT benefit from column-oriented storage, breaking the claim.

### Assignment 2 — "In-memory databases are just disk databases with everything cached"
1. Restate the chapter's counter-claim ("this is unfair to say") in one plain sentence.
2. Name one assumption someone would have to be making to believe the original claim is true.
3. What are the ground truths about serialization, pointers, and data layout that make the counter-claim hold?
4. Rebuild the counter-argument from those ground truths, without using the word "cache."
5. Describe a boundary case where a disk-based database with a large page cache would actually behave almost identically to an in-memory one.

### Assignment 3 — "Secondary indexes should always use primary-key indirection, not direct offsets"
1. Restate this as a general claim in one sentence.
2. Name the assumption about workload shape (read-heavy vs. write-heavy) this claim depends on.
3. What are the ground truths about disk seeks, index fan-out, and record mobility that this claim rests on?
4. Rebuild the argument for indirection from those ground truths.
5. Find the boundary: describe a realistic workload where direct offsets would actually be the better choice, and explain why indirection's extra cost isn't justified there.
