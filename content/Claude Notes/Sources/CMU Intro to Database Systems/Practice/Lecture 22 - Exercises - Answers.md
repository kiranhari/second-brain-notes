---
tags: [book-notes, course-notes, cmu-db, practice]
---

# Lecture 22 - Exercises - Answers

See [[Lecture 22 - Database Crash Recovery]] for the full note. Exercises: [[Lecture 22 - Exercises]]

1. **Why redo-before-undo.** Because the buffer pool policy is **steal** — dirty pages belonging to *uncommitted* transactions can be evicted to disk before commit. This means that after a crash, the system genuinely cannot tell, from the log alone, which of a losing transaction's changes already made it to physical disk and which didn't (a fuzzy checkpoint never freezes the buffer pool, so any mix is possible). To correctly undo a change, you must first know its *exact current physical value on disk* — undo is a reversal applied to whatever's really there, not a reconstruction from nothing. Redo eliminates this ambiguity by reapplying every logged change unconditionally until the database is provably in the exact pre-crash state, with no remaining doubt about what's on disk. Only then is "undo this specific change" a well-defined, safe operation. If buffer pool policy were **no-steal** instead, uncommitted changes could never reach disk at all, there'd be nothing ambiguous to redo, and undoing first would be perfectly safe — so this ordering is a consequence of steal, not a universal law.

2. **Trace the LSN family.**
   (a) pageLSN (42) > flushedLSN (40): the log record describing P's current content has **not** yet reached disk. P **cannot** be safely flushed right now — doing so would write a page whose change isn't recoverable if a crash happens next, violating the write-ahead rule.
   (b) After the LSN-45 update, pageLSN becomes 45, which is now even farther ahead of flushedLSN (still 40). P still cannot be flushed. What has to happen first: the log buffer containing the LSN-45 record (and the LSN-42 one too) must be flushed to disk, advancing flushedLSN to at least 45. Only after that can P be safely flushed.

3. **Analysis phase by hand.**
   - Start: ATT = {T5: "undo"}, DPT = {} (checkpoint snapshot).
   - `T5 UPDATE page A`: T5 already in ATT (status stays "undo"). Page A not in DPT → add DPT["A"] = (this record's LSN).
   - `T6 BEGIN`: no ATT/DPT change from a BEGIN record itself.
   - `T6 UPDATE page B`: T6 not in ATT → add T6: "undo" (candidate for undo, the default assumption). Page B not in DPT → add DPT["B"] = (this record's LSN).
   - `T5 COMMIT`: update T5's ATT status to "commit"/"will commit" (not removed yet — only END removes it).
   - `T5 END`: remove T5 from ATT entirely — it's fully done.
   - **Final state after analysis**: ATT = {T6: "undo"} (T5 removed, T6 still needs rolling back), DPT = {"A": <lsn>, "B": <lsn>} (both pages flagged as possibly-unflushed and needing a redo check).

4. **Why CLRs are never undone.** If a CLR (itself a reversal) could be undone, undoing it would re-apply the original change — which would then need undoing again, which would need re-reversing, forever. Guaranteeing CLRs are never undone is what makes undo work strictly monotonic and bounded: every transaction's undo chain has a fixed, finite number of original UPDATE records, and each is reversed exactly once. Without this invariant, undo would have no guaranteed termination condition.

5. **Idempotent recovery.** The next recovery attempt's **analysis** phase scans forward from the checkpoint exactly as before, including the two already-written CLRs and the original UPDATE records; the transaction still has no END record, so it's still correctly flagged "undo" in the rebuilt ATT, and its pages are still in the rebuilt DPT. The **redo** phase reapplies all records it sees unconditionally, including the two existing CLRs (which is harmless — reapplying an already-applied reversal just writes the same value again) and the transaction's original updates. The **undo** phase then walks the transaction's chain from its lastLSN backward: when it reaches a CLR record, it does **not** re-undo it (CLRs are never undone) — it simply follows that CLR's undoNextLSN pointer to resume exactly where the previous attempt left off, correctly reversing only the one remaining (third) original update before finally reaching BEGIN and writing END. No work is duplicated and nothing is lost.

6. **ClickHouse vs. an OLTP index.** ClickHouse's sparse index only identifies which 8,192-row *granule* might contain a match — finding one specific row still requires scanning up to 8,192 rows within that granule, which is far too slow for a workload doing single-row point lookups/updates thousands of times per second (an OLTP B+Tree secondary index resolves a single row in O(log n) with no block-scan at all). Conversely, a dense B+Tree indexing every row would be enormous relative to ClickHouse's typical billions-of-rows analytical tables — Pavlo's own lecture 20 numbers and the ClickHouse docs both note a dense index at that scale could be gigabytes, versus a sparse index's single-digit megabytes that fits entirely in memory — and ClickHouse's workload (scan-and-aggregate over huge ranges) never needs single-row resolution in the first place, so the extra precision a dense index buys is wasted cost.
