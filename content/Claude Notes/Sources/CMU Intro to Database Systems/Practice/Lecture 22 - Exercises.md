---
tags: [book-notes, course-notes, cmu-db, practice]
---

# Lecture 22 - Exercises

See [[Lecture 22 - Database Crash Recovery]] for the full note. Answers: [[Lecture 22 - Exercises - Answers]]

1. **Why redo-before-undo.** Explain, from the lecture's own reasoning (not just "because the paper says so"), why ARIES always completes the entire redo phase before starting undo, rather than undoing losing transactions first. Tie your answer to the steal/no-force buffer pool policy.

2. **Trace the LSN family.** A page P has pageLSN = 42. The system's flushedLSN is currently 40. A new update to P is logged at LSN 45. Walk through: (a) can the buffer pool safely evict/flush P right now, before the new update? (b) after the update at LSN 45 is applied to P in memory, can P now be flushed? What has to happen first?

3. **Analysis phase by hand.** A checkpoint begins with ATT = {T5: "undo"} and DPT = {} (empty). After the checkpoint, the log (in order) contains: `T5 UPDATE page A`, `T6 BEGIN`, `T6 UPDATE page B`, `T5 COMMIT`, `T5 END`, then a crash. Walk through the analysis phase step by step and state the final ATT and DPT.

4. **Why CLRs are never undone.** Explain why "a CLR is never itself undone" is not just a convenient optimization but a necessary property for ARIES's undo phase to be guaranteed to terminate.

5. **Idempotent recovery.** A system crashes during the undo phase of a previous recovery attempt, after two of a losing transaction's three changes have been reversed (two CLRs written, no END record yet). Describe exactly what the next recovery attempt's analysis, redo, and undo phases will each do with this transaction, and why no information is lost or duplicated.

6. **ClickHouse vs. an OLTP index.** Explain, in your own words, why ClickHouse's sparse primary index (one entry per 8,192-row granule) would be a poor choice for an OLTP workload doing frequent single-row point lookups and updates — and conversely why a dense B+Tree secondary index (Lecture 7-9 style) would be wasteful for ClickHouse's typical analytical scan workload.
