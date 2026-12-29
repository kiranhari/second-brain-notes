---
title: "Lecture 8 - Quiz"
tags: [quiz, database-systems, scheduling, course-notes]
---

# Lecture 8 — Quiz

Multiple choice, three difficulty tiers. No answers here — see [[Lecture 8 - Quiz - Answers]].

## Medium

**M1.** In this lecture's terminology, what is a "task"?
A. A single relational operator defined in the logical query plan
B. A computational unit containing multiple operator instances, typically within the same pipeline, handed to a worker
C. The complete collection of all work needed to execute one query
D. A single row group or morsel of raw table data

**M2.** Why does the lecture argue pool-based (pull) task assignment is generally preferred over push-based dispatch?
A. Pool-based assignment guarantees strict FIFO ordering of tasks
B. Pool-based assignment eliminates the need for any locking on the task queue
C. Pool-based assignment distributes scheduling-decision logic across workers and tolerates a worker dying without requiring dispatcher-side reconciliation
D. Pool-based assignment always has lower total CPU overhead than push-based assignment

**M3.** What was the lecture's stated reason for the database community favoring vectorization with SIMD over JIT query compilation in most modern systems?
A. Vectorization produces faster queries in every benchmark the lecture cites
B. JIT compilation requires hardware not available in most production data centers
C. Maintaining a JIT-compiled engine requires a small number of specialized engineers, while many engineers can incrementally improve SIMD code
D. SIMD instructions are portable across all CPU architectures while JIT output is not

**M4.** According to the lecture, why does HyPer's morsel-driven design turn off hyperthreading?
A. Hyperthreading is not supported on the NUMA architectures HyPer targets
B. For CPU-bound, cache-conscious workloads, a second hyperthread mostly adds contention for the same core's cache/pipeline rather than useful extra parallelism
C. Hyperthreading introduces nondeterministic query results in multi-threaded execution
D. Hyperthreading prevents the use of atomic compare-and-swap instructions

**M5.** What is the default partitioning/placement approach the lecture recommends for a lakehouse architecture where the system does not control how source files were originally written?
A. Range partitioning based on primary key, recomputed on every write
B. Consistent hashing at the individual-row level
C. Round-robin assignment at the file level, assuming roughly uniform file sizes
D. A centralized index mapping every row to its owning worker

**M6.** In the morsel-driven model, what happens to a task's output when work stealing occurs?
A. The stolen task merges its partial output directly into the original owning worker's buffer
B. Output always goes to a local buffer, regardless of which worker is running the (disjoint) morsel
C. Output is discarded and the query restarts from the last checkpoint
D. Output is written synchronously to the object store before the next pipeline can start

**M7.** Why does the lecture say a database system generally should not just let the operating system handle thread scheduling?
A. Operating systems cannot run more than one thread per process
B. The OS scheduler lacks domain knowledge like operator dependencies, data locality, and per-query latency sensitivity that the database itself has
C. Operating systems do not support multi-core execution on modern hardware
D. The OS scheduler only supports FIFO queues, which are too slow for analytical workloads

## Hard

**H1.** The lecture identifies a specific weakness in HyPer's morsel-driven scheduler regarding its global task queue's implementation. What is that weakness?
A. The queue is implemented as a blocking linked list requiring a global mutex
B. The lock-free hash table's synchronization cost is hand-waved in the paper, and lock-free does not guarantee the absence of contention, only the absence of blocking
C. The queue cannot support more than one query running concurrently
D. The queue requires a full table scan to find the next available task

**H2.** How does Umbra's scheduler avoid requiring every worker to lock a single global task queue on every scheduling decision?
A. Each worker maintains its own fully independent task queue with no shared state at all
B. A single dedicated dispatcher thread pushes assignments to each worker directly
C. A global array of pointers to task-set metadata is paired with per-worker thread-local "change" and "return" masks updated via atomic compare-and-swap, so workers only re-check shared state when notified a bit changed
D. Workers communicate exclusively through the operating system's inter-process message queue

**H3.** What mechanism does Umbra use to keep long-running queries from starving newly-arrived short queries, while still guaranteeing the long-running query eventually completes?
A. Long-running queries are forcibly paused and restarted from scratch if a shorter query arrives
B. A fixed, static priority is assigned per query type and never changes during execution
C. A stride-scheduling-derived mechanism where a query's priority exponentially decays as it runs, governed by a globally advancing watermark that every query eventually crosses
D. Short queries are always routed to a separate, dedicated hardware partition

**H4.** Per the lecture, what did SAP HANA's own experiments reportedly find about work stealing on very large, many-socket machines, and how does this compare to HyPer's design assumptions?
A. Work stealing performed identically regardless of socket count, matching HyPer's assumption that stealing always helps
B. Disabling work stealing outright performed better at very large socket counts, the opposite of what HyPer's smaller target machines would suggest
C. HANA could not implement work stealing at all due to hardware limitations
D. HANA found work stealing only helped when combined with push-based dispatch

**H5.** In SQLOS's cooperative scheduling model, what distinguishes a database-controlled "yield" from an operating system's standard thread yield, per the lecture's description?
A. SQLOS yields can specify a precise wait condition (e.g., wait until a specific lock is available) rather than yielding unconditionally
B. SQLOS yields are always interruptible by the OS at any instruction boundary
C. SQLOS yields can only occur at the start of a new query, not mid-operator
D. SQLOS yields automatically terminate the yielding task rather than suspending it

**H6.** What does the lecture say distinguishes a "hard queue" from a "soft queue" in the SAP HANA scheduler design?
A. Hard-queue tasks are always higher priority than soft-queue tasks regardless of content
B. Soft-queue tasks are pinned to a specific socket/NUMA region and cannot be stolen, while hard-queue tasks can be stolen by any worker
C. Hard-queue tasks must run on a specific socket/NUMA region and cannot be stolen (e.g., region-local garbage collection); soft-queue tasks are stealable
D. Hard queues are used only for OLTP workloads and soft queues only for OLAP workloads

## Very Hard

**V1.** The lecture describes HyPer's morsel paper as treating the cost of processing every tuple within a morsel as equal. Which of the following scenarios would most directly expose this assumption as false, in a way distinct from ordinary data skew across morsels?
A. Two morsels of equal size but one stored on a different NUMA node, resulting in different access latency
B. A single morsel where most rows are filtered out cheaply by an early predicate, but a minority of rows additionally trigger a much more expensive downstream predicate evaluation within that same morsel
C. Two morsels from two different tables being joined together
D. A morsel whose size was set too large during static scheduling, causing a straggler across workers

**V2.** The lecture draws an explicit comparison between HyPer's and Umbra's authorship and lineage. Which statement best reflects what the lecture actually says about this relationship?
A. HyPer and Umbra were developed by entirely unrelated research groups with no shared design influence
B. Thomas Neumann's team built Umbra from scratch after losing control of HyPer through an acquisition chain, explicitly without reusing HyPer's source code, as a direct response to HyPer's scheduling deficiencies
C. Umbra is a direct fork of HyPer's codebase maintained by the same company that acquired HyPer
D. HyPer was built as a successor to Umbra to address NUMA-awareness gaps

**V3.** Suppose a system uses Umbra-style exponentially-growing morsel sizes with a one-millisecond target, and a particular query's data has a cost distribution where the first 90% of rows process near-instantly but the final 10% each take 50x longer than the earlier ones. What is the most likely practical consequence, per the mechanisms the lecture describes?
A. No consequence — Umbra's priority decay mechanism directly compensates for per-row cost variance within a task
B. The exponentially growing morsel size means later-created, larger morsels are more likely to land in the expensive 10%, risking a longer single task even though the target was tuned using the cheaper early rows
C. Umbra would statically reassign the morsel boundary of an already-running task to compensate
D. The scheduler would automatically route the final 10% of rows to a separate hard queue

**V4.** The lecture distinguishes between "logical" and "physical" query plans when discussing how tasks are generated. Why does this distinction matter specifically for task generation, per the lecture?
A. Logical plans cannot be converted into tasks at all; only physical plans contain pipeline-breaker information
B. Logical plans specify what to compute (e.g., "join A and B") without specifying how (e.g., which join algorithm), so task generation — which needs the concrete algorithm/operator to run — must operate on the physical plan, not the logical one
C. Physical plans are only used for distributed scheduling, while logical plans are used for single-node scheduling
D. The distinction is purely cosmetic and the lecture corrects itself to say either plan works equivalently for task generation

**V5.** Based on the lecture's framing of scheduler design goals (throughput, fairness, responsiveness, low overhead), which pair of these goals is most directly in tension with each other when a scheduler must decide whether to let a newly-arrived short query preempt resources from an already-running long query?
A. Throughput and low overhead — preemption always reduces both simultaneously
B. Fairness/responsiveness (favoring the short query so it doesn't suffer noticeable latency) versus throughput and the long query's own guarantee of eventual completion (fairness toward the long query, which must not be fully starved)
C. There is no real tension; the goals are fully independent and can all be maximized simultaneously
D. Low overhead and responsiveness, because responsiveness requires zero scheduling computation
