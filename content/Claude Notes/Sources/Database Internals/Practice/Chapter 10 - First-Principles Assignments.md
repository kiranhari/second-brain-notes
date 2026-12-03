---
title: "Chapter 10 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 10 — First-Principles Assignments

No answers here — see [[Chapter 10 - First-Principles Assignments - Answers]].

### Assignment 1 — "A quorum requirement is the minimum structural addition needed to prevent split brain"
1. Restate this claim in one sentence, without using the word "quorum."
2. Name the assumption about cluster membership (fixed and known in advance) this claim depends on.
3. What are the ground truths about disjoint majorities that make this the minimal fix, rather than just one possible fix among many?
4. Rebuild the argument for why a majority requirement specifically (not just "more participants required") rules out split brain.
5. Find the boundary: describe a scenario where even a majority-based quorum requirement would NOT prevent two leaders from being elected.

### Assignment 2 — "Long-lived, stable leaders are always preferable to frequently-rotating ones"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about the cost of leader transitions this claim depends on.
3. What are the ground truths about coordination overhead that make stability generally desirable?
4. Rebuild the argument for why the book treats "biased toward stability" as a feature for leader election, in direct contrast to how it treats the same bias as a liveness violation for locking.
5. Find the boundary: describe a scenario where a long-lived, stable leader is actually undesirable, even assuming no instability/crash risk.
