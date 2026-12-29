---
title: "Lecture 5 - First-Principles Assignments"
tags: [first-principles, cmu-db, lecture5]
---

# Lecture 5 — First-Principles Assignments

1. **Derive the compaction cost bound from scratch.** Starting only from the premises "SS-tables are immutable" and "a merged SS-table must be sorted and de-duplicated across all its sources," prove that compacting a set of SS-tables totaling N bytes must read at least N bytes and write at least (post-dedup size) bytes. Then explain why leveled compaction's own range-splitting requirement (non-overlapping output ranges) forces reading the *entire* overlapping input set per compaction pass, rather than letting the system process a smaller partial subset.

2. **Ground the read/write trade-off in a single inequality.** Define R = expected number of SS-tables a point read must check, and W = expected number of bytes written per logical application write (across all compactions). Argue, from first principles (not from the lecture's specific numbers), why driving R toward 1 (leveled compaction's goal) necessarily increases W, and why driving W toward its theoretical minimum (append once, never touch again — universal/no compaction) necessarily increases R. Is there a configuration that minimizes both simultaneously? Justify your answer from the structure of the problem, not from a specific system's benchmark.

3. **Identify the boundary condition under which log-structured storage stops being a win.** The lecture's entire case for LSM trees rests on "sequential appends are cheaper than random in-place writes." Construct a workload description (in terms of read/write ratio, key distribution, and update pattern) under which this premise's benefit is small enough that a tuple-oriented, in-place-update architecture would outperform an LSM tree overall, and explain precisely which part of the LSM-tree cost model (write amplification, read amplification, or compaction CPU) dominates in your constructed scenario.
