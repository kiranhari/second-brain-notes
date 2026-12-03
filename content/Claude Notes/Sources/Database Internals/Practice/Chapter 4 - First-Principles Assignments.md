---
title: "Chapter 4 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 4 — First-Principles Assignments

No answers here — see [[Chapter 4 - First-Principles Assignments - Answers]].

### Assignment 1 — "Breadcrumbs are better than persisted parent pointers"
1. Restate this as a general claim in one sentence.
2. Name the assumption about how often the same root-to-leaf path is reused across different operations.
3. What are the ground truths about in-memory vs. on-disk update cost that this claim depends on?
4. Rebuild the argument for breadcrumbs over persisted parent pointers from those ground truths.
5. Find the boundary: describe a scenario where persisting parent pointers on disk would actually be preferable.

### Assignment 2 — "Fixed-size pages plus overflow pages beat variable-size pages"
1. Restate this claim in one sentence, without using the word "overflow."
2. Name the assumption about the distribution of record sizes (mostly small vs. mostly large) this claim depends on.
3. What are the ground truths about page caching, addressing, and allocation that favor fixed-size pages?
4. Rebuild the argument for fixed-size-plus-overflow from those ground truths.
5. Find the boundary: at what point does this design stop paying for itself, and what does the chapter itself suggest doing instead at that point?
