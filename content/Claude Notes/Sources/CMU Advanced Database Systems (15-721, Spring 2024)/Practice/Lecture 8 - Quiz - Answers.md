---
title: "Lecture 8 - Quiz - Answers"
tags: [quiz, database-systems, scheduling, course-notes]
---

# Lecture 8 — Quiz — Answers

Answers and explanations for [[Lecture 8 - Quiz]].

## Medium

**M1. Correct: B.** A task is a computational unit bundling multiple operator instances (typically within one pipeline) that gets handed to a worker. A is wrong — that describes an operator instance, a finer-grained concept than a task. C describes a task *set*, the full collection of tasks for a query, not a single task. D describes a morsel, the data chunk a task operates on, not the task itself.

**M2. Correct: C.** The lecture's stated reasons for favoring pool are that scheduling logic gets distributed across workers (more scalable) and that a worker dying doesn't require the dispatcher to reconcile outstanding pushed assignments. A is wrong — HyPer's own pool implementation is a hash table, not FIFO, and the lecture explicitly notes pool need not guarantee FIFO ordering. B is wrong — the lecture explicitly says the pool queue is a global structure still requiring latches/locks. D is wrong — the lecture explicitly flags pool's own overhead (workers burning cycles polling) as a real cost, not claiming it's unconditionally cheaper.

**M3. Correct: C.** The lecture cites the Photon/Databricks paper's argument: many engineers can incrementally improve SIMD/vectorized code, while JIT-compiled engines require a small number of specialists to maintain, making vectorization the lower-overhead engineering choice. A is wrong — the lecture frames this as an engineering-cost argument, not a universal performance claim. B and D are not claims made in the lecture.

**M4. Correct: B.** The lecture's reasoning: for CPU-bound, cache-conscious database workloads, cores rarely stall, so a second hyperthread sharing the same core's pipeline mostly adds contention (polluting shared caches) rather than filling genuinely idle cycles. A, C, and D are not reasons given in the lecture.

**M5. Correct: C.** The lecture states round-robin, file-level partitioning (files assumed roughly uniform size) is the pragmatic default for lakehouse architectures, since the system doesn't control how files were originally written and finer-grained partitioning adds catalog metadata overhead for little benefit. A, B, and D describe mechanisms the lecture discusses in other contexts (range/hash/consistent hashing) but not as the lakehouse default.

**M6. Correct: B.** Because morsels are disjoint, a stolen task's output goes to its own local buffer just like any other task — there's no merging of partial results between the stealing worker and the original owner, since they're processing entirely separate data. A, C, and D describe mechanisms not present in the lecture's description.

**M7. Correct: B.** The lecture's recurring argument is that the OS scheduler has no visibility into database-specific structure: which operators depend on which, which data is NUMA-local, and which queries are latency-sensitive — knowledge only the database itself has. A, C, and D are factually wrong claims about operating systems in general.

## Hard

**H1. Correct: B.** The lecture explicitly says HyPer's paper is "hand-wavy" about the lock-free global hash table's synchronization cost, and clarifies that lock-free only means a thread never blocks waiting to acquire a lock — it can still spin, i.e., contention is not eliminated. A misdescribes the actual implementation (a hash table, not a blocking linked list with a global mutex). C and D are not claims the lecture makes.

**H2. Correct: C.** Umbra keeps one global array of pointers to per-query task metadata, but relies on thread-local "change mask" and "return mask" bits updated via atomic compare-and-swap so a worker only needs to re-examine the global structure when notified something changed, rather than locking it on every decision. A is wrong — there is still a shared global task-set-slot structure. B is wrong — the lecture is explicit that no single dispatcher thread assigns work in this cooperative model. D is not described anywhere in the lecture.

**H3. Correct: C.** Umbra adapts stride scheduling: priority decays exponentially the longer a query runs, and a globally advancing watermark ensures every query, even a heavily decayed one, eventually becomes eligible to run again — so starvation doesn't occur even though short queries get proportionally more resources in the short term. A, B, and D are not mechanisms the lecture describes.

**H4. Correct: B.** The lecture states HANA's experiments found it better to disable work stealing entirely on very large, many-socket machines — directly the opposite conclusion from HyPer's smaller target machines, where work stealing is a core part of the design. A, C, and D misstate or invent claims not made in the lecture.

**H5. Correct: A.** The lecture emphasizes that because the database owns its own scheduling, a yield can carry context — specifically, a thread can yield while telling the scheduler exactly which condition (e.g., a specific lock becoming free) should wake it, something a generic OS yield cannot express. B is the opposite of cooperative/non-preemptive scheduling's whole point. C and D are not described in the lecture.

**H6. Correct: C.** The lecture's description: hard-queue tasks are pinned to a specific socket/NUMA region and cannot be stolen (example given: region-local garbage collection), while soft-queue tasks are stealable, similar in spirit to HyPer's model. B reverses the definitions. A and D are not claims the lecture makes — HANA is explicitly described as supporting both OLAP and OLTP with both queue types available regardless of workload type.

## Very Hard

**V1. Correct: B.** This is precisely the uneven-predicate-selectivity scenario the lecture uses to motivate the straggler problem: a cheap predicate filters most rows quickly, but the rows that pass additionally require a far more expensive predicate, inflating cost unevenly *within* what is nominally one unit of "equal-cost" work. A describes a locality/NUMA cost difference, not a within-morsel tuple-cost assumption failure. C describes a join scenario not specifically tied to the uniform-cost assumption. D describes a sizing/static-scheduling issue, a related but distinct failure mode from the uniform-tuple-cost assumption specifically.

**V2. Correct: B.** The lecture states Neumann's team lost control of HyPer through a startup-then-acquisition chain (Tableau, then Salesforce) and built Umbra entirely from scratch, explicitly without reusing HyPer's source code, in part to fix HyPer's scheduling deficiencies. A is wrong — there is a direct lineage (same lead author). C and D invert or fabricate the relationship described.

**V3. Correct: B.** Because morsel size grows exponentially based on *previously observed* task durations, sizing calibrated against the cheap early 90% of rows would produce progressively larger morsels — and if the final 10% (processed later, once morsels are already large) turn out to be 50x more expensive per row, those later, larger morsels risk running far longer than the 1ms target, since the growth logic has no way to anticipate the cost shift ahead of time. A is wrong — priority decay addresses cross-query fairness, not within-task per-row cost variance. C is wrong — the lecture is explicit that already-running/already-created morsel boundaries are never retroactively changed. D is not a real mechanism described in the lecture.

**V4. Correct: B.** The lecture directly addresses a classroom question about this: the logical plan says what to compute (e.g., "join A and B") without specifying the algorithm, while the physical plan specifies the actual operators/algorithms to run — and since task generation needs to know exactly what code to execute, it operates on the physical plan. A overstates the claim (logical plans aren't literally impossible to use, they're just the wrong abstraction level for this purpose). C is not a distinction the lecture draws. D misrepresents the classroom exchange, where the instructor confirms the distinction matters and corrects a slide typo, rather than declaring the two plans equivalent.

**V5. Correct: B.** The scheduler must balance favoring the short query (serving responsiveness/fairness-to-the-short-query) against not permanently starving the long query (fairness/eventual-completion guarantee for the long query) and against overall throughput, since constantly preempting reduces total useful work done. A, C, and D misstate or oversimplify the relationship between these goals as described across the lecture's Section 2 discussion and the later priority-decay mechanisms.
