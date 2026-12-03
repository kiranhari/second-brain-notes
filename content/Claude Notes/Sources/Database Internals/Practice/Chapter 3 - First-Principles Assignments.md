---
title: "Chapter 3 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 3 — First-Principles Assignments

No answers here — see [[Chapter 3 - First-Principles Assignments - Answers]].

### Assignment 1 — "Slotted pages are better than the fixed-size triplet layout"
1. Restate this claim in one sentence, without using the word "slotted."
2. Name the assumption about insert patterns (ordered vs. random) this claim depends on.
3. What are the ground truths about pointer indirection and physical data movement that this claim rests on?
4. Rebuild the argument for slotted pages from those ground truths.
5. Find a boundary: describe a workload where the simpler fixed-size triplet layout would actually be perfectly adequate, and the slotted page's extra indirection would be pure overhead.

### Assignment 2 — "Per-page checksums are sufficient data-integrity protection"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about threat model (accidental vs. deliberate corruption) this claim depends on.
3. What are the ground truths about what a checksum/CRC can and cannot mathematically guarantee?
4. Rebuild the argument for when per-page checksums genuinely are sufficient.
5. Find the boundary: describe a realistic scenario where per-page checksums would give a false sense of security, and name what additional mechanism would actually be needed.
