---
title: "Lecture 9 - First-Principles Assignments"
tags: [first-principles, database-systems, joins, course-notes]
---

# Lecture 9 — First-Principles Assignments

For [[Lecture 9 - Parallel Hash Join Algorithms]]. No answers here — see [[Lecture 9 - First-Principles Assignments - Answers]].

1. **Derive why partitioning can be a net win despite doing strictly more total work, from the distinction between instruction count and cycle cost alone.** Starting only from the fact that a memory access local to a core's own cache costs far fewer CPU cycles than one that crosses a NUMA interconnect, and the fact that partitioning adds an entire extra pass over the data, derive — without naming HyPer, Umbra, or any specific paper — the general condition under which adding a "wasteful-looking" extra pass should still reduce total wall-clock time. State the condition as a relationship between the number of partitioning-pass instructions and the number of build/probe-phase memory accesses it makes cheaper.

2. **Reconstruct the push/pool-style tradeoff underlying shared vs. private non-blocking partitioning, from two more basic costs.** Identify the two fundamental costs in tension (one is about synchronization overhead paid *during* the operation, the other is about consolidation overhead paid *after* it) and show that shared and private partitioning are just two different allocations of those same two costs, rather than one being strictly superior in the abstract — similar in spirit to how [[Lecture 8 - Query Scheduling and Coordination]] treats push vs. pool task assignment as a tradeoff, not a strict ranking.

3. **Derive the correctness requirement behind "a hash join must behave as a single logical hash table," from the definition of a false negative alone.** Starting only from the definition "a false negative is a probe that should have found a match but didn't," derive what property any partitioning scheme (shared, private, or radix) must satisfy to avoid introducing false negatives, and show why this property is actually about the *partitioning function*, not about how many physical hash tables exist underneath it.

4. **Derive the existence of a build-time/probe-time tradeoff frontier for hashing schemes, from first principles.** Model hash table "effort" as splittable between the insert/build step and the lookup/probe step. Using only the fact that total information about where a key is stored must be established either at insert time (by the data structure's layout) or at lookup time (by search effort), argue why no hashing scheme can minimize both insert cost and lookup cost simultaneously for an arbitrary workload, and use this to explain why chaining, linear probing, Robin Hood hashing, Hopscotch hashing, and cuckoo hashing can all coexist as "the right choice" for different workloads rather than one simply dominating the others.

5. **Derive why a benchmark that skips output materialization systematically favors certain join implementations, from the definition of materialization cost alone.** Starting only from "materialization requires copying matched tuple data from two separate memory locations into a combined output location," derive which categories of join-algorithm optimizations (partitioning-related, hash-table-related, or both) would have their *relative* benefit overstated by a benchmark that omits this cost, and explain the mechanism (not just "it's unfair") by which omitting materialization changes the apparent ranking between implementations.
