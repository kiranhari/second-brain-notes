---
tags: [book-notes, course-notes, cmu-db, practice, first-principles]
---

# Lecture 20 - First-Principles Assignments

See [[Lecture 20 - MVCC Multi-Version Concurrency Control]] for the full note, including Claude's own first-principles breakdown of the lecture's central claim. Answers: [[Lecture 20 - First-Principles Assignments - Answers]]

These assignments ask you to do the same derivation Claude's "First-principles breakdown" section did in the note — but now it's your turn, before checking the model answers.

## Assignment 1 — The central trade-off
**Claim to examine**: "MVCC trades extra storage and garbage-collection overhead for eliminating reader/writer blocking."
1. Restate this claim in one sentence with no jargon.
2. Name one assumption this claim depends on (something that has to be true about the workload, hardware, or environment for the trade to actually be worth it).
3. What would happen to the value of this trade-off if that assumption were false?
4. Identify the ground truths (about storage cost, CPU cost, or concurrency) this claim ultimately rests on.
5. Find one realistic situation where this trade-off would stop being worth it or would backfire.

## Assignment 2 — Why append-only is "the worst"
**Claim to examine**: "Append-only version storage (Postgres's scheme) is the worst of the three storage options."
1. Restate the claim plainly.
2. Name the specific assumption about *where* garbage collection work happens that makes this true.
3. What ground truth about shared physical resources (pages, latches) does this depend on?
4. Rebuild the argument in your own words, without using the words "append-only," "time-travel," or "delta."
5. Under what realistic workload or hardware assumption would this ranking actually flip, if any?

## Assignment 3 — Write skew as a structural gap, not a bug
**Claim to examine**: "Snapshot isolation guarantees a consistent read, but not serializability — and this gap is structural, not a fixable implementation bug."
1. Restate the claim plainly.
2. What assumption about "consistent" is doing the work here — i.e., what does snapshot isolation's "consistent" actually promise, and what does it deliberately not promise?
3. What ground truth about concurrent, independent decision-making (not specific to databases at all) does write skew depend on?
4. Rebuild the write-skew phenomenon from fundamentals, without referencing marbles, databases, or SQL at all — state it as a general principle about any two independent agents acting on a shared, stale view.
5. Find the boundary: under what condition does write skew become *impossible* even under plain snapshot isolation (hint: think about what kind of operations, not what isolation level, closes the gap)?
