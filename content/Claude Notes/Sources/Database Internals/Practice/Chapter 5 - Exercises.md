---
title: "Chapter 5 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 5 — Exercises

No answers here — see [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Exercises - Answers]].

1. Two transactions T1 and T2 both read account balance V=$500. T1 adds $100 and commits (V=$600). T2, unaware of T1's change, subtracts $50 from its own original read of $500 and commits (V=$450). Name this anomaly and explain exactly what went wrong.

2. Explain why a no-steal/force policy needs neither undo nor redo logging for committed transactions, and why this combination is rarely used in practice despite that simplicity.

3. Walk through ARIES's three recovery phases (analysis, redo, undo) for a crash that occurs while one transaction is mid-commit and another is mid-rollback.

4. A B-Tree insert operation descends through the root, one internal node, and a leaf. Using latch crabbing, at what point can each latch be released, assuming no node is full?

5. Explain why a Blink-Tree's "half-split" state is safe for readers, even though the parent doesn't yet point to the new sibling node.

6. Using the wait-die deadlock avoidance scheme, transaction T1 (timestamp 10, older) requests a lock held by T2 (timestamp 20, younger). What happens? Now reverse it: T2 (timestamp 20) requests a lock held by T1 (timestamp 10). What happens in this case?
