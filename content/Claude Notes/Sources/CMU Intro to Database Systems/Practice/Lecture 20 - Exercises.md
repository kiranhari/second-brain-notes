---
tags: [book-notes, course-notes, cmu-db, practice]
---

# Lecture 20 - Exercises

See [[Lecture 20 - MVCC Multi-Version Concurrency Control]] for the full note. Answers: [[Lecture 20 - Exercises - Answers]]

1. **Orthogonality.** Explain why MVCC is described in the lecture as "not a concurrency control protocol" even though its name contains the words "concurrency control." What two things would still need to be decided even after you commit to using MVCC?

2. **Trace a version chain.** Object `B` starts with a single committed version `B0` (begin=0, end=∞, creator T0, already committed). Transaction T5 begins and reads `B` — what does it see? Transaction T8 begins, writes `B` (creating `B1`), and commits. Transaction T5 (still running) reads `B` again. What does it see, and why — walk through exactly what the transaction status table and timestamps tell T5.

3. **Design under constraints.** You are building a new OLTP database for a workload that is 95% single-row primary-key point reads and writes, has very few secondary indexes, and runs on fast NVMe storage where space is cheap but CPU/latch contention is the bottleneck. Which version storage scheme (append-only, time-travel, or delta storage) would you pick, and why, reasoning from the lecture's own trade-offs rather than just naming the "best" one Pavlo recommends?

4. **Write skew, by hand.** Design your own two-transaction write-skew scenario (different from the marbles example) drawn from a realistic application domain (e.g., on-call scheduling, available inventory, room booking). Write out what each transaction reads, what each independently decides is safe, and why the combined result is impossible under a true serial execution.

5. **Secondary index trade-off.** Explain, in your own words, why MySQL/InnoDB storing a row's primary key (rather than a physical pointer) inside every secondary index avoids the "update every secondary index on every write" problem that a scheme using literal physical pointers would face. What's the cost MySQL pays in exchange for this benefit?

6. **Garbage collection failure mode.** A single analytics transaction starts and then runs, untouched, for six hours against a live, heavily-updated append-only MVCC table. Explain precisely what happens to the table's storage during those six hours and why, using the watermark concept from the lecture.
