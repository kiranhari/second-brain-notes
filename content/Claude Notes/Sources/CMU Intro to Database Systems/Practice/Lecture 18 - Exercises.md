# Lecture 18 — Exercises

Related note: [[Lecture 18 - Transactions with Two-Phase Locking]] · Answers: [[Lecture 18 - Exercises - Answers]]

1. Transaction T1 runs `X-lock(A); read(A); write(A); unlock(A); X-lock(B); read(B); write(B); unlock(B); commit`. Is this valid under basic two-phase locking? Is it valid under strong strict 2PL? Explain the difference in what each protocol would require T1 to do differently (if anything).

2. Design a schedule involving three transactions, T1, T2, and T3, each requesting locks on objects A, B, and C, such that a three-way deadlock occurs (i.e., no two-transaction cycle exists, but a three-transaction cycle does). Draw the resulting waits-for graph.

3. A transaction wants to update every row in a 2-billion-row table, plus read-only scan the whole table first to validate a constraint. Walk through what lock(s) it should acquire at the table level and the tuple level under the intention-lock hierarchy from the lecture, and explain why acquiring 2 billion individual tuple locks would be the wrong design.

4. Explain why SQL has no explicit `UNLOCK` command, and how this fact alone forces every practical two-phase-locking implementation toward "strong strict" 2PL rather than the more permissive, textbook version of the protocol.

5. A job-queue table has a `status` column (`pending`/`taken`/`done`). Two worker processes poll it concurrently with `SELECT ... FOR UPDATE SKIP LOCKED LIMIT 1`. Trace through, using the lock manager concepts from this lecture, why this query pattern avoids both (a) workers blocking each other and (b) two workers claiming the same row.

6. Suppose a database only supports Wait-Die (not Wound-Wait) for deadlock prevention. A very old, long-running analytics transaction T_old keeps requesting locks that are held by newer, short OLTP transactions. What happens to T_old under Wait-Die, and is this good or bad for the analytics workload? Would Wound-Wait change the outcome?
