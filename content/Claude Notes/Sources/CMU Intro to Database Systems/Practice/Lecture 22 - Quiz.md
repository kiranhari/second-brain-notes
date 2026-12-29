---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 22 - Quiz

See [[Lecture 22 - Database Crash Recovery]] for the full note. Answers: [[Lecture 22 - Quiz - Answers]]

## Medium

**M1.** What does ARIES stand for, and where was it developed?
A. Automated Recovery and Isolation Engine System; developed at Oracle
B. Algorithms for Recovery and Isolation Exploiting Semantics; developed at IBM Research (DB2 project)
C. Atomic Recovery via Isolated Event Sequencing; developed at Microsoft Research
D. Asynchronous Recovery and Index Exchange System; developed at Berkeley

**M2.** What is the fixed, defining phase order of ARIES recovery?
A. Undo, then redo, then analysis
B. Redo, then analysis, then undo
C. Analysis, then redo, then undo
D. The order varies depending on which transactions committed

**M3.** What does a page's `pageLSN` record?
A. The LSN of the oldest log record that ever modified that page
B. The LSN of the most recent log record that modified that page's contents
C. The global LSN of the last completed checkpoint
D. The LSN at which the page was first allocated

**M4.** Under the buffer pool eviction rule described in the lecture, when is it safe to flush a dirty page to disk?
A. Always — any dirty page can be flushed at any time
B. Only when the page's pageLSN is less than or equal to the global flushedLSN
C. Only when the transaction that last modified the page has aborted
D. Only during a checkpoint

**M5.** What is a compensation log record (CLR)?
A. A log record written during the analysis phase to mark a page as dirty
B. A log record, written during undo, describing the reversal of a prior logged change
C. A checkpoint record summarizing all active transactions
D. A record used only to mark successful commits

## Hard

**H1.** Why does the lecture say transaction-end can be written immediately after a commit record without waiting for a flush, but transaction-end for an aborted transaction can only be written once rollback fully completes?
A. There is no real difference; both can always be written immediately
B. A commit's effects are already captured by the earlier update/commit records, but an aborted transaction isn't "done" until every one of its changes has actually been reversed and logged
C. Commits are flushed synchronously while aborts never need to be logged at all
D. Transaction-end for aborts must wait for the next checkpoint to occur

**H2.** During the fuzzy checkpoint's design evolution in the lecture, what specific problem did the "pause-in-place" (non-blocking-finish but still blocking) checkpoint design have that the true fuzzy checkpoint fixes?
A. It never recorded which transactions were active
B. A transaction could be paused mid-execution, have the checkpoint capture a page with only half its changes applied, then resume and make further changes with no record of exactly what the checkpoint actually captured
C. It required unlimited memory to store the DPT
D. It could not run on single-core machines

**H3.** During the redo phase, if a page referenced by an update record is NOT present in the Dirty Page Table at all, what does the recovery algorithm conclude?
A. The page was corrupted and must be rebuilt from scratch
B. The change was never actually applied during normal operation
C. The change already made it to disk before the crash, so no reapplication or disk access is needed
D. The transaction that made the change must be aborted immediately

**H4.** Why are CLRs never themselves undone during the undo phase?
A. Because CLRs are not written to the log, only held in memory
B. Because undoing a reversal would just reapply the original change, creating an unbounded regress with no guaranteed termination
C. Because CLRs only apply to committed transactions
D. Because the active transaction table ignores all CLR records

**H5.** Why is ClickHouse's merge/compaction process for its storage "parts" compared to, but not identical to, a classic LSM-tree?
A. ClickHouse parts are never merged at all, unlike LSM-tree levels
B. ClickHouse parts are not organized into tiered levels — any parts can be merged with any others, and scans can parallelize across all parts without an implicit chronological ordering constraint
C. ClickHouse uses hash-based merging instead of sorted merging
D. LSM-trees only support point lookups, which ClickHouse does not support at all

## Very Hard

**V1.** A recovery process crashes a second time partway through the undo phase, after one CLR has been written for a losing transaction T but before T's earlier changes are reversed or its END record is written. On the next recovery attempt, what does the undo phase do when it reaches that already-written CLR while walking T's chain backward?
A. It undoes the CLR, since every record found during undo must be reversed
B. It skips reversing the CLR itself and instead follows the CLR's undoNextLSN pointer to resume undoing from where the prior attempt left off
C. It aborts recovery entirely and requires manual intervention
D. It treats the CLR as a new transaction and begins undoing it from scratch

**V2.** Relating this lecture's buffer pool assumptions to a first-principles argument: if a hypothetical system used a no-steal (rather than steal) buffer pool policy, what would change about the necessity of ARIES's redo-before-undo ordering?
A. Nothing would change; redo-before-undo would still be strictly necessary
B. Under no-steal, uncommitted transactions' dirty pages could never reach disk before commit, eliminating the ambiguity about what's on disk that redo-first exists to resolve — so undo-first would become safe
C. No-steal would require skipping the undo phase entirely
D. No-steal has no relationship to buffer pool eviction and therefore no relationship to recovery ordering

**V3.** In the lecture's own worked trace, after a crash, the Active Transaction Table from the end of analysis contains two transactions still marked "undo," one of which has a later lastLSN than the other. Why does the lecture undo the transaction with the more recent lastLSN first rather than in, say, transaction-ID order?
A. Transaction ID order is actually what's used; recency is irrelevant
B. Undoing in reverse-chronological (most-recent-first) order lets the algorithm walk strictly backward through physical log history without needing to re-sort or revisit earlier records out of order
C. The more recent transaction is always the one that will be allowed to commit
D. Order doesn't matter at all for correctness or performance

**V4.** ClickHouse's sparse primary index stores one entry per 8,192-row granule rather than one entry per row. Why does this design choice specifically depend on rows within a part already being physically sorted by the primary key, and what would break if that sorting assumption were violated?
A. Nothing depends on sorting; the sparse index works identically either way
B. Binary search over the sparse index to find a candidate granule only correctly narrows the search range if all rows within and across granules are in primary-key order; without sorting, a matching row could be anywhere, forcing a full scan of all granules instead of a pruned subset
C. Sorting is only needed for the skipping indices, not the primary sparse index
D. The granule size would need to shrink to 1 row if sorting were removed, eliminating the sparsity benefit entirely

**V5.** The lecture argues redo must reapply changes from transactions that will later be undone. Explain why skipping redo for a transaction already known (from analysis) to be a definite loser would NOT actually save correctness-relevant work, given how undo itself operates.
A. It would save work; redo should skip known losers as an optimization
B. Undo operates by reversing whatever the CURRENT physical page state is; if redo skipped a loser's changes, the page's actual on-disk/in-memory state could be ambiguous or inconsistent with what the log describes, making the subsequent CLR-based reversal unreliable — redo's job is to pin down a known, unambiguous starting state before any reversal is attempted
C. It would save work because undo never actually reads page state, only log records
D. Skipping redo for losers is exactly what real ARIES implementations do, contradicting the lecture
