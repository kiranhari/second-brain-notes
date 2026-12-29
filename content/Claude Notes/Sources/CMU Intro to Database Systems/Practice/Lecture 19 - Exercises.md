# Lecture 19 — Exercises

Related note: [[Lecture 19 - Timestamp Ordering Concurrency Control]] · Answers: [[Lecture 19 - Exercises - Answers]]

1. Walk through basic T/O's read/write rules (§4) for the following sequence on a single object X (initially W-TS(X)=0, R-TS(X)=0): T5 (TS=5) reads X; T3 (TS=3) tries to write X. Determine whether T3's write is applied, ignored, or aborted, and justify your answer using the exact rule from §4.

2. Reproduce the lecture's T1/T2 worked OCC trace from memory (§7): explain why T2, which started running *after* T1, ends up with a *lower* commit timestamp than T1. Use the distinction between physical and logical ordering explicitly in your answer.

3. A transaction Ti is about to validate using forward validation (§10). List, in your own words, the three conditions under which Ti is allowed to commit with respect to another transaction Tj, and explain which one specifically addresses the write-write/write-read conflict case.

4. Explain why backward validation requires consulting only a transaction table, while forward validation requires inspecting the live read/write sets of every other active transaction. Which one creates more interference with concurrently-running transactions, and why does that matter for real system design?

5. A `people` table has an index on `status`. Transaction A runs `SELECT COUNT(*) FROM people WHERE status = 'paid'` and transaction B, running concurrently, inserts a new row with `status = 'paid'`. Using the index-locking concepts from §16 (key-value lock, gap lock, key-range lock), describe exactly what lock transaction A would need to take to prevent this phantom, and why a plain key-value lock on each existing matching row would not be sufficient.

6. Oracle will accept a request to run a transaction at `SERIALIZABLE` isolation but silently give you a weaker guarantee (§17). Explain, using the isolation-level anomaly table from §17, one concrete anomaly a developer could still observe in this scenario that they would not expect if they trusted Oracle's stated isolation level.

7. The lecture claims OCC performs best under low contention and worse than 2PL under high contention (§8, §12). Using the first-principles breakdown's framing of "cost paid unconditionally vs. cost paid conditionally," explain in your own words why this asymmetry exists, and describe one real workload characteristic (not named explicitly in the lecture) that would make you choose OCC over 2PL for a system you're designing.
