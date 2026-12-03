---
title: "Chapter 13 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 13 — Exercises

No answers here — see [[Chapter 13 - Exercises - Answers]].

1. A 2PC round has 3 cohorts. Cohort 2 votes "no" during the propose phase. Walk through exactly what happens next, and explain why cohorts 1 and 3's prior "yes" votes don't matter in this outcome.

2. Explain precisely why a 2PC coordinator failing AFTER collecting all votes but BEFORE sending any commit/abort message is unrecoverable, while a coordinator failing after sending commit to some (but not all) cohorts is recoverable.

3. Walk through why 3PC's "cohorts default to commit if they've reached prepared and time out" rule is safe in a non-partitioned network, but produces split brain under a partition.

4. Explain why Calvin cannot natively support a transaction whose write set depends on the result of a read performed during that same transaction's execution.

5. In Spanner, explain why a single-shard transaction never needs to invoke the cross-shard transaction manager or perform two-phase commit.

6. A RAMP transaction writes to partitions A and B. Partition A's write becomes visible before partition B's write does. Explain what a reader querying partition A at that exact moment sees, and why this does not violate RAMP's read atomic isolation level.
