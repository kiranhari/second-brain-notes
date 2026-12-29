---
tags: [book-notes, course-notes, cmu-db, practice, first-principles]
---

# Lecture 22 - First-Principles Assignments

See [[Lecture 22 - Database Crash Recovery]] for the full note, including Claude's own first-principles breakdown of the lecture's central claim. Answers: [[Lecture 22 - First-Principles Assignments - Answers]]

These assignments ask you to do the same derivation Claude's "First-principles breakdown" section did in the note — but now it's your turn, before checking the model answers.

## Assignment 1 — Redo-before-undo as a consequence, not an axiom
**Claim to examine**: "ARIES always redoes everything before undoing anything, because that's simply how the algorithm is defined."
1. Restate this claim in one sentence, then explain why "that's how it's defined" is an unsatisfying answer on its own.
2. Name the specific buffer pool policy decision (from Lecture 21) that this ordering is a direct consequence of.
3. What would happen to the necessity of this ordering if that policy decision were different?
4. Identify the ground truth about "knowing the current physical state of a page" that undo fundamentally depends on, and why redo is what establishes it.
5. Find one concrete moment in this lecture's own worked trace where skipping redo for a losing transaction would have made the subsequent undo step unreliable.

## Assignment 2 — Why CLRs exist at all
**Claim to examine**: "The compensation log record (CLR) mechanism is necessary overhead, not just conservative paranoia."
1. Restate the claim plainly.
2. Name the specific design decision (fuzzy checkpointing) that makes it impossible to know, after a crash, what made it to disk — and therefore makes CLRs necessary rather than optional.
3. What ground truth about "a crash during recovery itself" does the CLR mechanism's own logging depend on, to remain safe?
4. Rebuild the argument for why undo must be logged, in your own words, without using the word "checkpoint" at all.
5. Under what hypothetical system design would CLRs become entirely unnecessary (hint: think about what would have to be true of checkpointing, not of logging)?

## Assignment 3 — Sparse indexing as a workload bet, not a universal improvement
**Claim to examine**: "ClickHouse's sparse primary index is simply a better index design than a dense B+Tree."
1. Restate the claim plainly, then identify the hidden assumption about workload that makes "better" meaningless without qualification.
2. What ground truth about memory size vs. index entry count does the sparse index's "pin the whole index in memory" benefit depend on?
3. What ground truth about row *sorting* does the entire sparse-index scheme depend on (see also Exercise 6 and Quiz V4)?
4. Rebuild the trade-off from fundamentals: under what read/write pattern does a dense index's extra precision actually pay for its extra size, making it the better choice instead?
5. Find the boundary: what workload change (described or implied in the lecture) would make ClickHouse's own engineers add a *different* indexing structure on top of the sparse index, and which structure did the lecture say they added for exactly that reason?
