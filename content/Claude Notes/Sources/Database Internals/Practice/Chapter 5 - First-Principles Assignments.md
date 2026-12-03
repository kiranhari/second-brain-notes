---
title: "Chapter 5 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 5 — First-Principles Assignments

No answers here — see [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - First-Principles Assignments - Answers]].

### Assignment 1 — "Latches can be held briefly because locks already handle the longer-duration concerns"
1. Restate this claim in one sentence, without using the word "latch."
2. Name the assumption about what locks and latches are each actually protecting.
3. What are the ground truths about logical vs. physical consistency that let latches be held for such a short duration safely?
4. Rebuild the argument for why a latch's short hold time doesn't compromise transaction-level correctness.
5. Find the boundary: describe a scenario where a latch held too briefly (released too early) could actually cause a correctness bug, not just a performance one.

### Assignment 2 — "Serializability is the only isolation level that fully prevents write skew, so weaker levels always carry residual risk"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about application invariants this claim depends on.
3. What are the ground truths about what snapshot isolation's conflict check actually examines, versus what a shared multi-record invariant requires?
4. Rebuild the argument for why only serializability closes this specific gap.
5. Find the boundary: describe a realistic application where snapshot isolation (not full serializability) is actually sufficient, because no invariant spans multiple independently-written records.
