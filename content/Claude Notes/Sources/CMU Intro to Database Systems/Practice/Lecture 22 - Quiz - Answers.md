---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 22 - Quiz - Answers

See [[Lecture 22 - Database Crash Recovery]] for the full note. Quiz: [[Lecture 22 - Quiz]]

## Medium

**M1.** B. Algorithms for Recovery and Isolation Exploiting Semantics; developed at IBM Research as part of the DB2 project.

**M2.** C. Analysis, then redo, then undo — always in that fixed order, regardless of which transactions ultimately committed.

**M3.** B. The LSN of the most recent log record that modified that page's contents.

**M4.** B. Only when the page's pageLSN is less than or equal to the global flushedLSN — this guarantees the log record describing the page's last change is already safely on disk.

**M5.** B. A log record, written during undo, describing the reversal of a prior logged change (same structure as an update record, with before/after swapped).

## Hard

**H1.** B. A commit's effects are already fully captured by the earlier update and commit log records, so transaction-end is just a bookkeeping marker that can be deferred; an aborted transaction is not actually "done" until every change it made has been physically reversed and that reversal itself logged (via CLRs), since otherwise the system wouldn't know whether rollback had fully completed.

**H2.** B. A transaction could be paused mid-execution, have the checkpoint capture a page containing only half its changes, then resume and make additional changes afterward — leaving no record of exactly what state the checkpoint captured, which breaks the checkpoint's usefulness as a reliable starting point.

**H3.** C. The change already made it to disk before the crash, so no reapplication or disk access is needed — a page not in the DPT was, by construction, not dirty/unflushed at checkpoint time.

**H4.** B. Undoing a reversal would simply reapply the original change, which would then need undoing again — an unbounded regress with no guaranteed termination. Never undoing a CLR is what guarantees undo always terminates.

**H5.** B. ClickHouse parts are not organized into tiered levels the way LSM-tree levels are — any parts can be merged with any others (not just adjacent-level ones), and scans can parallelize across all parts freely since there's no implicit chronological ordering between them constraining concurrency.

## Very Hard

**V1.** B. It skips reversing the CLR itself (CLRs are never undone) and instead follows that CLR's undoNextLSN pointer to resume undoing exactly where the prior, crashed attempt left off — no work is duplicated or lost.

**V2.** B. Under no-steal, an uncommitted transaction's dirty pages could never be evicted/written to disk before commit — meaning any change still needing undo by definition never reached disk at all. This eliminates the "what's really on disk?" ambiguity that redo-first exists to resolve, so undo-first would be perfectly safe under no-steal. ARIES's redo-before-undo ordering is therefore a direct consequence of choosing steal, not a universal recovery law.

**V3.** B. Undoing in reverse-chronological (most-recent-first) order lets the algorithm walk strictly backward through physical log history via lastLSN/prevLSN/undoNextLSN chains without ever needing to jump around, re-sort, or revisit records out of their natural backward order — it's a direct consequence of how the log's own linked-list structure is built to be traversed.

**V4.** B. Binary search over the sparse index to locate a candidate granule is only correct if rows are already in primary-key order both within and across granules — the search works by assuming any row with a given key value could only live within a specific sorted range. If that sorting assumption were violated, a matching row could appear in any granule regardless of the index's recorded first-row values, forcing a full scan of every granule and destroying the entire pruning benefit.

**V5.** B. Undo operates by reversing the transaction's changes starting from a known, unambiguous current state — but after a crash, whether a loser's change actually reached disk is unknown without first redoing it. If redo skipped a known loser's changes, the page's true current state (disk vs. log) could be inconsistent, making any subsequent CLR-based reversal computed against an uncertain starting point. Redo's entire purpose is to eliminate that uncertainty for every transaction, winner or loser, before any reversal is attempted.
