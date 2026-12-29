---
title: "Lecture 8 - First-Principles Assignments"
tags: [first-principles, database-systems, scheduling, course-notes]
---

# Lecture 8 — First-Principles Assignments

For [[Lecture 8 - Query Scheduling and Coordination]]. No answers here — see [[Lecture 8 - First-Principles Assignments - Answers]].

1. **Derive the straggler problem from scratch.** Without referencing HyPer, Umbra, or any named system, start from these two primitives alone: (a) a query plan has pipeline stages where a later stage cannot start until all tasks of the stage(s) it depends on have finished, and (b) individual tasks can take different amounts of wall-clock time to complete even when assigned equal-sized chunks of data. Derive, from just these two facts, why *any* static (assign-once, never-rebalance) scheduler must have a worst-case completion time bounded by its single slowest task, and explain why this bound does not depend on how many workers are available.

2. **Build the case for owning your own scheduler from the ground up.** Without citing the lecture's "database systems are beautiful, don't let the OS boss you around" conclusion directly, construct the argument yourself: list the specific pieces of information a database has about its own workload that a general-purpose OS scheduler structurally cannot have access to, and for each piece of information, explain concretely how not having it would cause the OS scheduler to make a worse decision than a database-aware scheduler would.

3. **Reconstruct the push-vs-pool tradeoff as a tradeoff between two more basic costs.** Identify the two fundamental costs in play (hint: one is about keeping state consistent/synchronized, the other is about where decision-making work physically happens) and show how both push and pool are just different allocations of those same two costs to different places in the system, rather than one being strictly "better" in the abstract.

4. **Derive why cooperative (non-preemptive) scheduling requires a different kind of trust than preemptive scheduling, from the definition of preemption alone.** Starting only from "preemptive scheduling means the scheduler can reclaim a resource from a running task without that task's cooperation" and its negation, derive what new invariant a cooperative system's code must satisfy that a preemptive system's code never has to satisfy — and show how SQLOS's explicit yield points, and the "non-yielding scheduler" error condition, are a direct, necessary consequence of that invariant, not an arbitrary design choice.

5. **Derive the right level of task granularity from two opposing cost curves.** Model two costs as functions of task size: (a) per-task scheduling/queue overhead, which the lecture implies falls as tasks get larger (fewer, bigger tasks means less total scheduling work), and (b) the expected cost of a straggler, which rises as tasks get larger (a single slow task wastes more wall-clock time the bigger it is). Using only these two curves (no numbers needed, a qualitative argument suffices), explain why there must exist an optimal task size somewhere in between the extremes, and relate your reasoning to why Umbra's exponential-growth approach is a reasonable way to search for that optimum at runtime rather than fixing it in advance.
