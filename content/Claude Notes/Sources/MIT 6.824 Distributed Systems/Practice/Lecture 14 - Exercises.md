---
title: "Lecture 14 — Exercises"
tags: [practice, exercises, mit-6824, lecture14]
---

# Lecture 14 — Exercises

Applied, open-ended questions. See [[Lecture 14 - Optimistic Concurrency Control]] for the full note. Answers: [[Lecture 14 - Exercises - Answers]].

1. **Why RDMA forces OCC.** Explain, in your own words, why FaRM could not have used a traditional two-phase-locking scheme while still using pure one-sided RDMA for reads. Be specific about which step of two-phase locking breaks down, and why.

2. **Tracing a lock-phase rejection.** Transaction A reads object `K` at version 7 (unlocked). Before A calls `TX_COMMIT`, transaction B reads `K` (also at version 7), writes a new value, and successfully commits (so `K` is now at version 8, unlocked). Now A calls `TX_COMMIT`. Walk through exactly what A's LOCK message will see at the primary, what the primary will reply, and what A's coordinator does next.

3. **Designing a validate-only transaction.** Suppose a transaction reads objects `P` and `Q` and writes neither of them (pure read-only). Describe exactly which messages are sent, to whom, and in what order, from `TX_READ` through `TX_COMMIT`. Contrast this with a transaction that writes `P` but only reads `Q`.

4. **Contention and throughput.** Suppose FaRM's abort rate under a particular workload is 40% (four of every ten transactions abort and must retry). Explain, using the first-principles breakdown's "ground truths" from Claim 2, why this workload would make FaRM's OCC design perform worse than a pessimistic, lock-based design on the exact same hardware. What would have to be true about the workload for OCC to still win despite the 40% abort rate?

5. **What if the version check used the value, not a version number?** Suppose FaRM's validation checked "is the data's current *value* the same as what I read?" instead of "is the *version number* the same?" Construct a concrete scenario (two transactions, an object, a sequence of operations) where this value-based check would incorrectly let a conflicting transaction commit that should have aborted. (Hint: think about what happens if a value is changed and then changed back.)

6. **Designing around FaRM's restrictions.** FaRM requires all data to fit in RAM and all replicas to be in one data center. Suppose you were asked to extend FaRM-like ideas to a dataset too large to fit in one data center's combined RAM. Sketch, at a high level, what you would need to add or change (you do not need to fully solve this — identify the two or three hardest sub-problems).
