---
title: "Lecture 5 - Exercises"
tags: [practice, exercises, cmu-adb, lecture5]
---

# Lecture 5 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 5 - Exercises - Answers]].

**E1.** You are handed a query plan that joins four tables, and your system currently only implements the "gather" exchange operator. A user complains that one query, which reuses the same subquery result in two different branches of the plan, runs much slower than expected and seems to recompute the subquery twice. Diagnose what exchange-operator capability is missing, name it using the lecture's taxonomy, and describe how adding it would fix the duplication.

**E2.** A colleague argues: "Early materialization is strictly worse than late materialization, so no production system should ever use it." Using the lecture's own reasoning about row stores, OLTP workloads, and wide tables, construct the strongest case for when early materialization is actually the better choice, and say what property of the workload makes it so.

**E3.** Design (in prose, not code) a small experiment that would let you empirically test whether Velox's "not-all-null fast path" (Section 16) is actually paying off on a specific column in your own data pipeline. What would you measure, what would make the fast path *not* worth it, and how would you decide the threshold?

**E4.** Trace through the lecture's R⋈S exchange-operator example (Section 5) but assume table A has 3 partitions and table B has 7 partitions, and the system decides to repartition B's probe-side output to exactly 3 workers to match A's build side. Walk through, stage by stage, which exchange operator type(s) from the taxonomy (Section 6) are actually needed, and where.

**E5.** The lecture says Velox deliberately has no query optimizer, no SQL parser, and no catalog. Propose a minimal architecture (components and their responsibilities, not code) for a small analytics startup that wants to embed Velox as its execution engine, naming what you would need to build or acquire elsewhere to get a usable end-to-end system.

**E6.** German/Umbra-style string storage lets prefix-only operations skip the pointer dereference entirely. Describe a realistic query workload where this optimization would provide almost no benefit, and explain precisely why, tying your answer to the specific byte layout described in Section 11.
