---
title: "Lecture 8 - Exercises"
tags: [exercises, database-systems, scheduling, course-notes]
---

# Lecture 8 — Exercises

Open-ended exercises for [[Lecture 8 - Query Scheduling and Coordination]]. No answers here — see [[Lecture 8 - Exercises - Answers]].

1. HyPer's morsel-driven scheduler assumes every tuple in a morsel costs the same to process, which the lecture flags as a known weakness. Design a concrete query and data distribution where this assumption breaks badly enough to create a severe straggler, and describe (in words, no code needed) what information the scheduler would need to avoid it.

2. The lecture argues pool-based (pull) task assignment "wins" over push-based dispatch. Construct a scenario — a workload shape, cluster size, or failure pattern — where push-based assignment would actually outperform pool-based assignment. Be specific about why.

3. Umbra's exponentially-growing morsel size targets roughly one millisecond of processing time per task. Walk through what would go wrong, mechanically, if that target were set to 1 second instead, and separately what would go wrong if it were set to 1 microsecond.

4. SAP HANA found that disabling work stealing outright was better on very large multi-socket machines, while HyPer's work-stealing design helps on smaller machines. Propose a rule of thumb (even an informal one) a systems engineer could use to decide, for a new multi-socket machine, whether work stealing is likely to help or hurt — and explain what measurement you'd actually want to take to validate it.

5. The lecture describes round-robin, file-level partitioning as the pragmatic default for lakehouse architectures where the system doesn't control how source files were written. Describe a realistic data-ingestion pattern that would make this default perform badly, and propose a minimal change to the partitioning or placement policy that would fix it without requiring a full data rewrite.

6. SQLOS's cooperative scheduling model depends entirely on every piece of operator code voluntarily yielding. Identify two different kinds of bugs (not just "forgetting to yield") that this dependency on voluntary cooperation makes possible, that a fully preemptive OS-level scheduler would not be vulnerable to.
