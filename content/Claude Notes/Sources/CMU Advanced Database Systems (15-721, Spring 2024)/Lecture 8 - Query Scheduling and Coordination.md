---
title: "Lecture 8 — Query Scheduling and Coordination"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 8
tags: [book-notes, database-systems, scheduling, coordination, course-notes]
status: done
---

# Lecture 8 — Query Scheduling and Coordination

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #08: "Query Scheduling & Coordination." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #08 - Query Scheduling & Coordination](https://www.youtube.com/watch?v=VZjzKVfU46k), CMU Database Group channel, published 2 years ago, 4.8k+ views, 1:24:32 runtime. Slides/Notes: linked from [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/). Fetched (full transcript extracted) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A scheduler's real job is deciding which tasks run on which workers and where their output goes, and every design in this lecture — HyPer's morsel-driven model, Umbra's self-tuning stride scheduler, and SAP HANA's soft/hard-queue approach — is a different answer to the same tension: static, simple, low-overhead assignment is easy to build but lets one straggler task stall everyone, while dynamic, adaptive assignment fixes that at the cost of real bookkeeping complexity.

## Why this matters
Lecture 0 named the **scheduler** as one of five semester-project components — the piece that "breaks incoming queries into tasks, distributes them across nodes, and keeps feeding tasks to nodes to keep them saturated." This lecture is the direct technical foundation for that component: it defines the vocabulary a scheduler project must use (operator instance, task, task set), the two assignment models (push vs. pool) it must choose between, and three concrete reference implementations (HyPer/morsel, Umbra, SAP HANA) a group building this component would study or borrow from. It also marks a pivot in the course's own arc: Lectures 4-7 were about accelerating a *single* query's execution (vectorization, JIT compilation) on a single core; this lecture moves up a level, to coordinating *many* tasks of a query (and many concurrent queries) across *many* cores or nodes — a system-level concern rather than a single-operator one. The lecture explicitly treats single-node, multi-core scheduling and distributed, multi-node scheduling as the same underlying problem ("what task do I want to run where, and where should the output go"), which sets up [[Lecture 9 - Parallel Hash Join Algorithms]]'s treatment of join algorithms that must be scheduled using exactly these task/morsel primitives.

## Direct quotes from the source
> [!quote] On what a scheduler must decide
> "the idea of of the scheduler in our system is that we want to know for a given query how many tasks should we use... keeping track of how many tasks we want to use, how many CPU cores we're going to farm them out on, and then when a task generates some kind of output... where should we actually store that."

> [!quote] On why every database rolls its own scheduler
> "the main takeaway is going to be that we're always going to want to do this ourselves especially on a single node and not the operating system... every database system is going to want to do all the scheduling stuff itself."

> [!quote] On the push vs. pool tradeoff
> "the pool based approach, which is going to be the better approach which everyone's going to do, is going to be that... the workers, when they need something to do, they come to this queue and get the next thing to do... it's less coordination of... where each worker is in its computation."

> [!quote] On the core problem with static (morsel-only) scheduling
> "there's going to be some tasks are going to be slower... so now all the other workers have to then wait until that task actually finishes before they can move on to the next pipeline... there's no dynamicism in any of the decisions that we're making here, everything's figured out ahead of time."

> [!quote] On the philosophy behind building your own scheduler instead of trusting the OS
> "database systems are beautiful — don't let the operating system boss you around, don't let the operating system do anything, we want to do everything ourself."

## The chapter in full (so you never need to go back to the source)

### 1. Recap and terminology: operator, task, and task set (0:00–5:19)
Pavlo opens by tying this lecture to the previous two on query execution acceleration (vectorization/SIMD and JIT compilation), noting that most production systems favor vectorization over compilation because of lower engineering overhead (citing the Photon/Databricks paper's argument that many engineers can incrementally improve SIMD code, whereas only a few can productively work on a JIT compiler). Today's topic shifts to **scheduling**: how a query plan — formally a DAG of operators — gets divided among workers. Precise vocabulary for the rest of the lecture:
- **Operator instance**: one invocation of a relational operator on some portion of the data (e.g., scanning one row group of a table).
- **Task**: a unit of computational work containing multiple operator instances, typically within the same pipeline, handed out to a worker to execute.
- **Task set** (sometimes "resource set" in papers): the full collection of tasks needed to execute a given query, computed because the optimizer/system already knows where the pipeline breakers are.
- **Worker**: a deliberately generic term — a core, thread, process, or node; the high-level scheduling problem ("what task runs where, and where does the output go") is the same regardless of which of these a worker actually is.
The lecture explicitly scopes itself to single-node scheduling (matching the semester's assigned HyPer paper), arguing the single-node and distributed problems are the same at a conceptual level, though some techniques (e.g., post-pipeline-breaker shuffle stages, covered later for BigQuery/Dremel) are distributed-only and deferred.

### 2. Scheduler design goals (5:19–8:52)
Four goals for a high-performance scheduler:
1. **Throughput** — maximize the number of queries processed; keep the system continuously consuming input and producing output.
2. **Fairness** — subjective across queries, but at minimum no query should be starved of resources indefinitely, even if deprioritized.
3. **Responsiveness / low tail latency** — reducing P99 latency matters disproportionately for *short* queries: a jump from 100ms to 1000ms is noticeable, but a 10-minute query taking 20 seconds longer is not. The lecture notes HyPer's morsel paper has no explicit mechanism for this (treats all queries equally), though its authors gesture at wanting a QoS mechanism in a follow-up (Umbra) rather than in HyPer itself.
4. **Low overhead** — an optimal schedule computed via expensive analysis is worthless if computing it takes longer than just running the query suboptimally; most system time should go to computing queries, not scheduling them.

### 3. Background: process models and worker-to-core assignment (8:52–23:20)
**Process model recap** (from the intro course): Early-1980s/90s database systems used one OS process per worker because portable threading (POSIX threads) didn't yet exist across Unix variants. Every modern system is multi-threaded except Postgres, which is still process-per-worker for historical reasons (inherited from before threading was portable). Pavlo recounts his own group's early-CMU attempt to fork Postgres into a multi-threaded, C++11 execution engine rather than using Postgres's extension-hook mechanism (as TimescaleDB, Citus, and Cstore do) — in hindsight, he says he "failed to see what the research contribution would have been" and would use extension hooks if redoing it.

**Worker-to-core assignment — two models:**
1. **One dedicated worker per core.** Prevents cache contention from two threads fighting over the same core's caches (L3 thrashing). This also motivates turning off **hyperthreading** entirely for database workloads: if the system is CPU-bound and carefully avoids cache misses and branch mispredictions, a core should rarely stall, so a second hyperthread sharing that core's pipeline only adds contention (competing for the same L3 bandwidth) without adding useful parallelism. A CMU student experiment (toy in-memory engine) is cited showing performance plateaus once hyperthreading kicks in, versus continued scaling when the database controls data placement and hyperthreading is off. The class discussion distinguishes this from desktop workloads (where idle/stalled cycles from browsing/video are harmless to "waste" on a second hyperthread) — a database server that's CPU-bound and free of incidental background OS work benefits from denying hyperthreading any contention to exploit.
2. **Multiple workers per core.** Useful when one worker stalls on disk I/O or an L3 cache miss — another thread can use the idle cycles. SAP HANA's design (covered later) argues this is the better approach specifically for machines with many sockets.

### 4. Task assignment: push vs. pool (23:20–32:27)
Two models for getting tasks to workers:
- **Push.** A centralized dispatcher has a global view of all workers and their current task, and pushes new tasks to idle workers as they become available.
- **Pool (pull-based).** A scheduler component maintains a queue of all currently runnable tasks (with metadata about what data they need and where it's located); workers pull from this queue themselves when idle. This is the model "everyone" (all three systems covered later) chooses.

**Why pool wins**, worked out through class discussion:
- It avoids needing to track exact worker liveness/state — a worker can die mid-task without requiring the dispatcher to reconcile bookkeeping, because no outstanding assignment was pushed to it.
- The scheduling *logic* ("what should I do next") is distributed across workers rather than concentrated in one potentially-overloaded coordinator — more scalable as core counts grow.
- Tradeoff: the queue itself is a global data structure requiring latches/locks, so workers can contend on it; and workers "wasting" cycles polling/pulling is itself overhead. Pool is not necessarily less intelligent than push — a pool-based queue can still be a priority queue (not strict FIFO), as HyPer's implementation (a hash table, not literally pop-from-head) demonstrates; **work stealing** (pulling a task for data that isn't local, to avoid idling) is one source of this intelligence and is itself a design choice some systems (HyPer) make and others (Umbra, HANA) restrict or avoid.
- A pool scheduler does *not* generally need a cost model mapping to wall-clock time — HyPer's doesn't. High-end enterprise systems that do give relative cost numbers still find such estimates "always widely off" (to be revisited when the course covers optimizers). Umbra instead *measures* how long a task actually ran and uses that observed history to estimate future scheduling.

### 5. Data placement, partitioning, and caching (29:03–38:11)
Regardless of push/pool, data locality matters: ideally a worker processes data already local to it. In HyPer (in-memory), "local" means same NUMA region; in a distributed, shared-disk lakehouse architecture, reading from an object store like S3 costs roughly the same from any node in the same region — until local caching is introduced, at which point each compute node may hold its own cached copy of files it previously read, and task assignment should prefer the node already holding that cache.

**Partitioning vs. placement**, revisited from the intro course: partitioning policy (hash, range, round robin) decides how to split data; placement policy decides where each partition physically goes. In a modern lakehouse/data-lake setting, the system doesn't control how files were written (another process dumped Parquet/ORC into S3), so the pragmatic default is **round-robin partitioning at the file level**, with files assumed roughly uniform size — file 1 to worker 1, file 2 to worker 2, etc. This is deliberately coarse: subdividing within a file (e.g., by row group) is possible but adds catalog metadata overhead for little benefit, since files are already similarly sized; round robin at file granularity needs no extra metadata beyond "this worker owns this file" (unlike range partitioning, which needs range boundaries, or Snowflake's internal consistent-hashing micro-partitions). Local NVMe or ephemeral node-local caches of files pulled from S3 are explicitly valuable but disposable (lost on crash, no retention needed); Snowflake is cited as the most aggressive adopter of this because of S3 egress-cost pressure. Systems generally avoid "stealing" data from another node's cache even when technically reachable — if that node is a candidate to steal *work* from, it's likely already slow, and adding read traffic would make it slower.

### 6. Static scheduling and its failure mode (38:11–41:40)
Before building tasks, the physical (not logical) query plan is converted into tasks at pipeline-breaker boundaries. OLTP-style queries with a single pipeline are trivial to schedule — hand them out and let them run. OLAP queries are harder: dependent pipelines cannot start before pipelines they depend on finish (to avoid reading incomplete intermediate results), limiting parallelism across stages.

**Static scheduling**: the optimizer assigns tasks to workers once, up front — e.g., one task per core — with no further adaptation. Its failure mode is **stragglers**: if a predicate's selectivity is uneven across chunks (e.g., a cheap first predicate filters most data in most tasks, but one unlucky task's chunk satisfies it and must additionally evaluate an expensive remaining predicate), that one task runs far longer, and every other worker idles waiting for it before the next pipeline can start. Static scheduling has "no dynamicism" to compensate.

### 7. Morsel-driven parallelism: the HyPer approach (39:49–57:17)
This is the paper assigned for the semester's optimized-execution unit, and the foundational answer to the straggler problem.

**Naming**: "morsel" was chosen by the HyPer authors simply as a fresh synonym for "chunk of data" (avoiding "partition," "shard," "block" — "morsel" implies something a bit bigger); conceptually equivalent to a Parquet row group, though the paper predates row groups' widespread use.

**Design, published 2014:**
- One worker (thread) per core; hyperthreading off.
- One morsel per task — a fixed assignment of task granularity to data chunk.
- Pool-based (pull) task assignment from a single global queue (implemented as a hash table, not a strict FIFO).
- Simple round-robin data placement; each morsel is tagged with its NUMA region.
- Workers prefer to pull a task whose morsel is local to them; if none is available, they **work-steal** — taking a non-local task rather than idling, accepting the cost of crossing the NUMA interconnect because idle resources are worse. In-flight output always lands first in a local buffer (never written to remote memory directly) to minimize interconnect traffic; when a worker finishes a task, the next task that reads that output is preferentially scheduled on the *same* core for affinity.
- **Morsel sizing**: the HyPer paper used 100,000 tuples per morsel as their chosen "right amount" — large enough to amortize scheduling overhead (too small → the queue becomes the bottleneck), small enough to bound straggler damage (too large → one worker can stall everyone). Pavlo notes his own past systems used different sizes tuned to their own architectures (1 TB-per-morsel in the Peloton-era system; 10 MB morsels in the follow-up NoisePage system, enabling a pointer-compression trick using 20-bit offsets).
- Because morsels are **disjoint**, work stealing never creates partial-result synchronization problems — a stolen task is a completely separate unit of data from whatever the "owning" worker already processed.
- Exchange operators (the points where parallel pipelines must coalesce, e.g. before an aggregation) are explicitly *not* parallelizable: one thread is responsible for pulling and merging all children's output.

**Known weaknesses in HyPer's design**, as the lecture frames them (several directly motivating Umbra's redesign):
- The global lock-free hash table's synchronization cost is "hand-wavy" in the paper — lock-free does not mean contention-free, just that a thread never *blocks* waiting for a lock (it may still spin).
- Every tuple in a morsel is assumed to cost the same to process — false whenever predicates have uneven selectivity or cost.
- No notion of query priority or QoS: a long-running query can monopolize all workers, starving short queries that would otherwise complete and return results quickly — exactly the responsiveness goal from Section 2 above.
- The task-to-morsel binding is fixed once created; there is no rebalancing of in-flight work, only the fallback of stealing an entirely separate, not-yet-started task.

### 8. Umbra's self-tuning stride scheduler (57:17–1:14:28)
HyPer's creator (Thomas Neumann, TU Munich) lost control of HyPer after a startup-then-acquisition chain (Tableau, then Salesforce) and built a new system, **Umbra**, from scratch, including a new scheduler explicitly designed to fix HyPer's gaps (paper: 2021).

**Key design changes from HyPer:**
- Tasks are created **dynamically at runtime**, not statically up front, and there is no fixed 1:1 task-to-morsel relationship — one task can process multiple morsels if time allows.
- **Quantum-based time slicing**: morsel boundaries are purely logical cut points (no data copying), and the morsel size assigned to upcoming, not-yet-started data **grows exponentially** until the time to process one hits a target of roughly **one millisecond** — the goal being fine-grained enough adaptivity to avoid the straggler problem without excessive per-task scheduling overhead. (The boundary for data already being processed is never retroactively changed; only future morsel sizes adjust.) It can shrink again if a starting size happened to be too large.
- **Priority decay via stride scheduling**: adapted from a decades-old OS scheduling technique (first proposed in the 1980s/90s, not covered in CMU's own intro OS course per classroom discussion). Each query is assigned increasing priority "passes" as it runs; a global watermark advances over time, and any query whose pass counter is below the watermark may run. Long-running queries' priority **exponentially decays** the longer they run, so they get proportionally fewer resources per time slice than a newly-arrived short query — without ever being fully starved, since they still eventually cross the watermark. The original stride-scheduling algorithm assumed a fixed workload with one global priority list; Umbra adapts it to a workload where queries continuously arrive and depart.
- **Avoiding the global queue bottleneck with thread-local state + atomic bit flags**: Umbra still has one global array of pointers ("task set slots," bounded — the example used 4 slots, the paper uses 128) pointing to per-query task metadata, but whether a worker needs to re-check that array is tracked via **thread-local "change mask" and "return mask" bits**, updated via atomic compare-and-swap (not locks). When a task set changes (a query finishes, a new query arrives), the responsible thread flips a bit for every other worker's mask via one atomic instruction — not a full message, just a notification "something changed, go look." This purely cooperative design — no single dispatcher thread decides what each worker should do; workers decide for themselves by consulting the shared state and local masks — the lecture argues scales better than centralizing the bookkeeping, specifically for large core counts, even though a single dispatcher could in principle be more efficient at small scale.
- **Work stealing in Umbra also incorporates priority**, not just locality: a worker choosing its next task weighs both data locality and the query's current priority, unlike HyPer's purely-locality-driven stealing.

### 9. SAP HANA's scheduler: the complexity extreme (1:14:28–1:18:51)
Presented as the opposite end of the complexity spectrum from "let the OS do it" (Postgres). Reportedly originated as a PhD dissertation at SAP; the lecture notes it likely never shipped in HANA's actual (later largely rewritten, late-2010s) production system, but is useful as a design-space extreme.

- Supports **both** pool-based pulling and work stealing *within* a single NUMA region/socket, and can dynamically add more worker threads per core (not strictly one-thread-per-core as in HyPer).
- **Two queue types**: a **hard queue** for tasks that must run on a specific socket/NUMA region and cannot be stolen (e.g., garbage collection for data resident in that region, or a networking task tied to a specific socket); a **soft queue** for stealable tasks (e.g., scans), similar in spirit to HyPer's model.
- **Four worker-thread states**: active (running), inactive (blocked in the kernel on a lock/condition variable, expected to wake soon), free (spinning, actively polling for work), and parked (fully descheduled back to the OS kernel, like a sleep/yield, cheaper to resume than spinning up a brand-new thread from scratch).
- Supports both OLAP and OLTP workloads (unlike HyPer/Umbra's OLAP focus), which justifies the extra machinery — MVCC garbage collection tasks are an example of hard-queue work motivated by the OLTP side.
- HANA's own experiments reportedly found it was *better to disable work stealing entirely* on large, many-socket machines — i.e., for the largest machines, the overhead/NUMA-crossing cost of stealing outweighed its straggler-avoidance benefit, the opposite conclusion from HyPer's smaller target machines (described in-lecture as roughly 4-socket/32-core class machines vs. HANA customer deployments reportedly approaching or exceeding 48-bit (256 TB) virtual address space limits on x86-64).

### 10. SQLOS: SQL Server's full scheduling abstraction (1:18:51–1:22:55)
Presented as a bonus illustration of "owning the scheduling layer" taken to its logical extreme, relevant to system design generally, not just this course's project scope.

**SQLOS** is an abstraction layer (not a full OS) that Microsoft built into SQL Server in 2006 to hide low-level hardware/OS differences from the rest of the database, because every new hardware generation (more cores, new NUMA topologies) previously forced rewrites of operator implementations. It implements **non-preemptive (cooperative) thread scheduling** inside the database process itself — conceptually equivalent to coroutines: since the database's own internal "threads" aren't visible to the OS as separate schedulable entities the OS can interrupt, the database's own code must contain **explicit yield points**. A worked pseudocode example: a sequential scan operator checks elapsed time against a fixed **quantum of 4 milliseconds** at intervals and voluntarily yields back to the SQLOS scheduler if it has run longer — real SQLOS uses cheaper hardware-assisted timing rather than literal clock checks, but the logic is the same. Critically, a yield can carry context: rather than yielding unconditionally (as to the OS), code can yield *and* specify "don't reschedule me until this specific lock becomes available," giving the database complete control over exactly when a stalled task resumes.

Other systems doing versions of this: DuckDB's internal task-interruption framework ("Sear" per the lecture's pronunciation); a document-oriented system (the lecture names "FV") that yields before every disk read as a simpler, "poor man's" version; and an experimental system from Simon Fraser University ("Corobase") built explicitly around C++ coroutines for this purpose.

### 11. Closing: distributed scheduling preview and takeaway (1:22:55–1:23:42)
Distributed scheduling is framed as "basically all the same problems... but now we're over the network" — to be covered later alongside work stealing and dynamic scaling in a distributed context (noting Snowflake can do either). The lecture's one-line takeaway, repeated verbatim in the quotes section above: don't let the operating system make scheduling decisions for you — database systems should own scheduling themselves, even though (per Pavlo) doing it as thoroughly as SQLOS is likely overkill for the course's own project scope. Next class covers hash join algorithms ([[Lecture 9 - Parallel Hash Join Algorithms]]).

> **Editorial note on transcript quality**: the auto-generated transcript's final ~35 seconds (approximately 1:23:51–1:24:29, after the lecture's substantive close) consists of unrelated song lyrics — almost certainly bleed-through from background/outro music misrecognized as speech by YouTube's captioning, not actual lecture content. It contains no instruction-like text and was not acted on; it is omitted from the summary above.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| Operator instance / task / task set | One operator invocation on part of the data; a bundle of operator instances (same pipeline) given to a worker; the full set of tasks for one query. |
| Scheduler goals | Throughput, fairness (no starvation), responsiveness (low tail latency, esp. for short queries), low overhead. |
| Push vs. pool task assignment | Push: central dispatcher assigns tasks to known-idle workers. Pool: workers pull from a shared queue. Pool wins — more scalable, tolerant of worker failure, less central-dispatcher load. |
| Work stealing | A worker takes a task whose data isn't local to it rather than sit idle; avoids worst-case stalls at the cost of interconnect traffic. |
| Static scheduling | Tasks assigned to workers once, up front, with no runtime adaptation; vulnerable to stragglers. |
| Morsel-driven parallelism (HyPer, 2014) | One worker/core, one morsel/task, pool-based global queue, NUMA-aware placement, work stealing; ~100,000 tuples/morsel in the original paper. |
| Umbra's self-tuning stride scheduler (2021) | Dynamic task creation, no fixed task↔morsel binding, exponentially growing morsel sizes targeting ~1ms/task, stride-scheduling-based priority decay, lock-free thread-local change/return masks instead of a locked global queue. |
| SAP HANA scheduler | Soft (stealable) vs. hard (pinned) queues; four worker states (active/inactive/free/parked); found work stealing worse than disabling it on very large multi-socket machines. |
| SQLOS (SQL Server) | Full cooperative/non-preemptive in-process scheduling abstraction; explicit yield points (4ms quantum), yield-with-wait-condition, hides hardware/OS differences from operator code. |
| NUMA-aware scheduling | Preferring to schedule a task on the core/socket where its data already resides, to avoid interconnect latency (up to ~2x). |
| Round-robin file-level partitioning | The pragmatic default for lakehouse/data-lake architectures where the system doesn't control how source files were written; low metadata overhead vs. range/hash partitioning. |

## Explain it simply (the Feynman test)
Imagine a restaurant kitchen during a dinner rush. "Scheduling" is just: which cook makes which dish, and where does the finished plate go next? The dumbest approach is for the head chef to hand out every assignment at the start of the night and never adjust — if one cook gets stuck on a complicated dish, everyone else just stands around waiting, because the plan was fixed in advance. HyPer's morsel approach says: instead, put all the prep tickets in a rack, and any free cook grabs the next ticket themselves — if your station runs out of nearby ingredients, you're allowed to walk across the kitchen and grab the next ticket anyway rather than stand idle. Umbra adds: keep making the ticket batches bigger over time so cooks aren't constantly walking back to the rack, and give a quietly decaying priority to huge all-night catering orders so a VIP's quick two-top order doesn't get stuck behind them forever. SAP HANA's version adds a second rack for jobs that *must* stay at one station (like cleaning a specific grill) and lets cooks nap at the counter instead of fully clocking out when there's nothing to do, so they can jump back in fast. SQLOS takes the idea furthest: the kitchen itself decides exactly when each cook may pause — a cook never gets interrupted mid-stir by an outside manager; the cook chooses the exact safe moment to pause and say what they're waiting for.

## First-principles breakdown
**Claim**: database systems should implement their own task scheduler rather than relying on the operating system's thread/process scheduler.

**Decomposition into more basic truths**:
1. *The OS scheduler optimizes for a different objective than a database does.* A general-purpose OS scheduler is built to fairly multiplex arbitrary, unrelated programs (a browser, a compiler, a database) with no knowledge of a specific program's internal data dependencies, NUMA locality needs, or deadline-sensitivity differences between a 100ms query and a 10-minute one. It cannot know that one "thread" (operator instance) depends on another's output, or that a particular memory region is NUMA-local to a particular core for this specific dataset.
2. *A database has domain knowledge an OS scheduler structurally cannot have.* It knows the DAG of operator dependencies (which lets it decide exactly when a pipeline-dependent task may safely start), it knows which data morsels are local to which core (letting it minimize interconnect traffic deliberately rather than by OS happenstance), and it knows which queries are short-running and worth prioritizing.
3. *Preemption at the wrong moment is actively harmful inside a database's own control structures*, not just suboptimal — this is the deeper argument behind SQLOS's cooperative model: if the OS preempts a thread holding a latch at an arbitrary instruction boundary, every other thread waiting on that latch stalls for an unpredictable duration, whereas a database-controlled yield point can guarantee it only yields at safe, known boundaries (and can even yield with "wake me only when X is ready" semantics the OS's yield() cannot express).
4. *This is empirically supported by convergent design*, not merely theoretical: three systems from different research/commercial lineages (HyPer/academic, Umbra/academic, SAP HANA/commercial) all independently built custom pool-based task-queue schedulers rather than relying on OS threads directly, and SQL Server built an entire cooperative-scheduling abstraction layer (SQLOS) in production specifically to solve this.

**What's empirically grounded vs. anecdotal**: the straggler problem with static scheduling, and morsel-driven parallelism's fix for it, rest on a published, peer-reviewed design (HyPer, SIGMOD lineage) now independently adopted by DuckDB — strong convergent evidence. Umbra's specific ">10x tail-latency improvement" claim (per its own SIGMOD 2021 paper abstract) is the authors' own benchmark result, not independently replicated in this lecture. The claim that HANA's dissertation-stage scheduler design "probably never shipped" in production HANA is explicitly flagged by the instructor as uncertain, not asserted as established fact.

**Where the rebuild reveals a boundary condition**: HANA's finding that work stealing is *worse* than disabling it on very large (100+-socket-scale) machines is a direct counterexample to the "stealing always helps" framing that HyPer's smaller target machines (roughly 4-socket) support — the right scheduling strategy is itself a function of machine scale, not a universal answer. This is the one place in the lecture where a scaling-dependent tradeoff explicitly overturns a design choice that looked unconditionally good at smaller scale.

## Visual representation
```mermaid
flowchart TD
    Q[Incoming query: physical plan] --> P[Convert to tasks at pipeline-breaker boundaries]
    P --> TS[Task Set / global task queue]

    subgraph Assignment Model
        direction LR
        PUSH[Push: dispatcher assigns to workers] -.rejected, doesn't scale.-> TS
        POOL[Pool: workers pull from queue] --> TS
    end

    TS -->|pull: prefer local morsel| W1[Worker / Core 1]
    TS -->|pull: prefer local morsel| W2[Worker / Core 2]
    TS -->|work-steal if idle & no local task| W3[Worker / Core 3 - straggler]

    W1 --> B1[Local output buffer]
    W2 --> B2[Local output buffer]
    W3 --> B3[Local output buffer]

    B1 & B2 & B3 --> EX[Exchange operator: single-threaded merge]
    EX --> NEXT[Next pipeline stage]

    classDef sys fill:#eef,stroke:#446;
    HY[HyPer: static 1 morsel = 1 task, global hash-table queue]:::sys
    UM[Umbra: dynamic tasks, growing morsel size, stride-priority decay, CAS masks]:::sys
    HA[HANA: soft/hard queues, 4 worker states, stealing off at huge scale]:::sys
    TS -.implemented by.-> HY
    TS -.implemented by.-> UM
    TS -.implemented by.-> HA
```

## Worked example — built directly in your vault
A full morsel-driven scheduler with NUMA simulation is out of scope for a vault example, but the *core idea* — pull-based task assignment with work stealing to defeat the straggler problem from Section 6 — is small enough to simulate directly and demonstrate the exact failure mode and fix the lecture describes.

`Examples/Lecture8-morsel_scheduler.py` implements:
1. A **static scheduler**: splits a dataset into N fixed chunks, assigns one chunk per worker up front, no rebalancing — reproducing the straggler problem (one "poisoned" chunk takes far longer, and total wall-clock time is bounded by the slowest worker).
2. A **pool-based work-stealing scheduler**: splits the same dataset into many small morsels in a shared queue; idle workers pull the next available morsel regardless of which one started it — demonstrating that the same poisoned data no longer stalls the whole run, because the expensive chunk is isolated to one small morsel rather than one worker's entire fixed share.

Both are simulated with Python's `threading` plus `time.sleep` standing in for "processing time," so the demo is deterministic and runs in under a second, while still measuring real wall-clock completion times to show the difference.

```python
"""
Lecture 8 — Morsel-driven scheduling demo: static assignment vs. pool-based
work stealing, reproducing the "straggler" problem the lecture describes.

shortcut: processing cost is simulated with time.sleep() rather than real
CPU work, and there's no NUMA/locality modeling at all — this isolates just
the scheduling-strategy effect (static vs. pull-based), not the full
morsel-driven design (no locality-aware stealing, no priority decay).
Upgrade: model per-morsel locality cost if you want to show why HyPer's
work-stealing crosses NUMA boundaries matters, not just that it helps.
"""
import queue
import threading
import time

# A "dataset" of 12 chunks. One chunk (#7) is a straggler: its predicate
# is cheap to apply almost everywhere except this one unlucky chunk, where
# nearly everything matches and the expensive remaining predicate must run.
CHUNK_COSTS = [0.02] * 12
CHUNK_COSTS[7] = 0.25  # the straggler, ~12x a normal chunk
NUM_WORKERS = 4


def static_schedule(costs, num_workers):
    """One fixed chunk-group per worker, assigned up front. No rebalancing."""
    assignments = [costs[i::num_workers] for i in range(num_workers)]

    def run_worker(worker_costs):
        for c in worker_costs:
            time.sleep(c)

    start = time.perf_counter()
    threads = [threading.Thread(target=run_worker, args=(a,)) for a in assignments]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - start


def pool_schedule(costs, num_workers):
    """Pull-based: a shared queue of individual morsels; idle workers steal
    whatever the next unclaimed morsel is."""
    q: "queue.Queue[float]" = queue.Queue()
    for c in costs:
        q.put(c)

    def run_worker():
        while True:
            try:
                cost = q.get_nowait()
            except queue.Empty:
                return
            time.sleep(cost)
            q.task_done()

    start = time.perf_counter()
    threads = [threading.Thread(target=run_worker) for _ in range(num_workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - start


def self_check():
    static_time = static_schedule(CHUNK_COSTS, NUM_WORKERS)
    pool_time = pool_schedule(CHUNK_COSTS, NUM_WORKERS)
    print(f"Static scheduling total time:   {static_time:.3f}s")
    print(f"Pool/work-stealing total time:  {pool_time:.3f}s")
    # The static scheduler's worst-case worker (whichever got chunk #7) must
    # finish its *entire remaining fixed list* after the straggler; the pool
    # scheduler only ever blocks on the single straggler morsel itself, so
    # it should finish measurably faster.
    assert pool_time < static_time, (
        "Expected pool-based work stealing to beat static scheduling when a "
        "straggler chunk is present — if this fails, check CHUNK_COSTS/timing."
    )
    print("Self-check passed: pool-based scheduling beat static scheduling.")


if __name__ == "__main__":
    self_check()
```

Run it with `python3 Examples/Lecture8-morsel_scheduler.py`. Expected output shows the pool-based run finishing faster than the static run, because in the static version the straggler chunk is permanently bound to one worker's remaining queue regardless of how the other workers are doing, while in the pool version any idle worker can absorb whatever work is left, including other workers finishing the straggler's "neighbors" while it's still running.

## Real-world implementation guide
1. **Default to pool-based (pull) task assignment**, not push, for any from-scratch scheduler — it tolerates worker failure better and distributes scheduling-decision overhead instead of centralizing it, per every system this lecture covers.
2. **Pick a task granularity deliberately, and expect to tune it.** Too coarse and one slow task becomes a straggler that stalls everyone; too fine and queue-pull overhead dominates. The lecture's own examples (100,000 tuples in HyPer, 1 TB then 10 MB across two of Pavlo's own systems, ~1ms target in Umbra) show this is workload- and architecture-specific, not a fixed constant.
3. **Start with locality-aware pull, add work stealing as the fallback, not the default** — prefer a task whose data is already local; only steal non-local work when there's genuinely nothing local left to do, and track whether crossing an interconnect for a stolen task is actually paying off at your machine's scale (per the HANA counterexample at very large socket counts).
4. **If you need to protect short queries from long ones, build in deliberate priority decay** (stride-scheduling-style) rather than leaving it emergent — HyPer explicitly doesn't do this and the instructor calls it out as a real deficiency; don't repeat it by accident.
5. **Default to round-robin, file-level partitioning for lakehouse-style sources you don't control**, and only invest in finer-grained (row-group-level) partitioning or more sophisticated placement if profiling shows file-size skew is actually hurting you — the added catalog metadata cost is real.
6. **If you adopt cooperative/non-preemptive scheduling inside your own system (SQLOS-style), audit every long-running operator loop for an explicit yield point** — this only works if every piece of code voluntarily cooperates; one operator that never yields can stall its entire scheduler, which is exactly the failure mode SQL Server's own "non-yielding scheduler" error exists to detect.

## What the source doesn't tell you — community perspective
- **DuckDB's real-world morsel size differs from the number this lecture cites.** The lecture states HyPer's original paper used 100,000 tuples per morsel. DuckDB, which explicitly implements and credits the morsel-driven parallelism paper, documents its own default row-group/morsel size as **122,880 rows** — a different concrete number chosen for DuckDB's own vectorization/row-group alignment, not the original HyPer figure. Source: ["DuckDB: What Actually Happens Under the Hood"](https://dev.to/syed_anzar/duckdb-what-actually-happens-under-the-hood-vectorized-execution-push-based-pipelines-and-4fi4) and DuckDB's own 2025 sort-redesign writeup, [duckdb.org/2025/09/24/sorting-again.html](https://duckdb.org/2025/09/24/sorting-again.html), which states DuckDB "parallelizes by rowgroups of 122,880 rows" and that "a query can use k threads only if it scans at least k × 122,880 rows."
- **The exact engineering concern this lecture raises about HyPer's scheduler — handling both long- and short-running queries fairly via separate queues — shows up verbatim in DuckDB's own public design discussion**, years before Umbra's published fix. DuckDB's GitHub issue "Intra-Query Parallelism" (opened 2018) proposes maintaining two task queues, one for short-running and one for long-running queries, with queries promoted to the long-running queue after being scheduled some threshold number of times — an independently-arrived-at variant of the same starvation concern Umbra's priority decay addresses. Source: [github.com/duckdb/duckdb/issues/11](https://github.com/duckdb/duckdb/issues/11).
- **Umbra's own published benchmark claim for the self-tuning scheduler** (not covered as a number in the lecture itself, which only says tail latencies improve) is specifically ">10x" tail-latency improvement over traditional database schedulers at high load, compared head-to-head against PostgreSQL in the paper's own evaluation. Source: Wagner, Kohn, Neumann, ["Self-Tuning Query Scheduling for Analytical Workloads," SIGMOD 2021](https://db.cs.tum.edu/~kohn/papers/query-scheduling-sigmod21.pdf) — useful to read directly if implementing a stride-scheduler variant, since the lecture's verbal description of the quantum-growth and watermark mechanics is a simplification of the full algorithm in the paper.

## Deeper commentary — how this applies to your setup specifically
No specific user project or system context is available for this note, so this stays general for a working data engineer rather than tailored advice. If you are building or operating an analytical system (or evaluating one as a vendor choice), the practical lesson from this lecture is less "implement morsel-driven parallelism yourself" and more a diagnostic lens: when a production analytical query is inexplicably slow, "is my scheduler treating this as a static, up-front assignment with no rebalancing" is a concrete, checkable hypothesis, not a vague "maybe it's resource contention" guess — ask whether the engine you're using (DuckDB, Spark, Snowflake, Trino, etc.) does task-level work stealing, and if its documentation says nothing about scheduler granularity, treat that itself as useful information about where stragglers might be hiding. Likewise, if you're choosing between several candidate OLAP engines for a workload that mixes long batch queries with latency-sensitive dashboard queries, this lecture gives you specific questions to ask vendors/docs: does the engine do any priority decay or query-class isolation (the Umbra/DuckDB-issue concern), or will one long-running batch query visibly starve your dashboard's queries under load?

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] When designing or evaluating a task scheduler, default to pool-based (pull) assignment over push, and justify any deviation.
- [ ] Treat morsel/task granularity as a tunable parameter from day one, not a constant — measure both queue-overhead cost and straggler cost at your actual data/hardware scale.
- [ ] Add deliberate priority decay (or an equivalent query-class isolation mechanism) if your workload mixes short and long queries — do not assume fairness emerges on its own.
- [ ] Before enabling work stealing broadly, check whether your deployment's scale (socket/core count) is closer to HyPer's target (small) or HANA's (very large) — the lecture shows the right answer flips with scale.
- [ ] If you ever implement cooperative/non-preemptive scheduling inside your own system, add monitoring for "never yielded" operators — analogous to SQL Server's non-yielding-scheduler error.

## Questions / things to decide for your own vault
- Does this vault want a dedicated "scheduling" MOC or tag cluster linking this lecture to future distributed-scheduling lectures (BigQuery/Dremel shuffle stages, Snowflake elasticity) once those exist?
- Should the worked Python example in `Examples/` be extended later with a simple NUMA-locality cost model once a lecture covering distributed/network-aware scheduling is built, to make the work-stealing tradeoff quantitative rather than just binary?

## Practice
- Exercises: [[Lecture 8 - Exercises]] / Answers: [[Lecture 8 - Exercises - Answers]]
- Quiz: [[Lecture 8 - Quiz]] / Answers: [[Lecture 8 - Quiz - Answers]]
- First-Principles Assignments: [[Lecture 8 - First-Principles Assignments]] / Answers: [[Lecture 8 - First-Principles Assignments - Answers]]

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec8` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/)
- [DuckDB: What Actually Happens Under the Hood — Vectorized Execution, Push-Based Pipelines, and Morsel-Driven Parallelism](https://dev.to/syed_anzar/duckdb-what-actually-happens-under-the-hood-vectorized-execution-push-based-pipelines-and-4fi4)
- [Redesigning DuckDB's Sort, Again — duckdb.org](https://duckdb.org/2025/09/24/sorting-again.html)
- [Intra-Query Parallelism · Issue #11 · duckdb/duckdb](https://github.com/duckdb/duckdb/issues/11)
- [Wagner, Kohn, Neumann — Self-Tuning Query Scheduling for Analytical Workloads (SIGMOD 2021, PDF)](https://db.cs.tum.edu/~kohn/papers/query-scheduling-sigmod21.pdf)

## Footnotes
No separate endnotes — all external references are listed in Sources above with inline attribution in the "community perspective" section.

## Claude's pick — what I'd flag as most important
- The push-vs-pool decision (Section 4) is the single idea most transferable outside databases entirely — it's the same tradeoff behind any work-queue system (CI runners, distributed task queues, thread pools), and the lecture's reasoning for why pool wins at scale generalizes directly.
- The straggler problem (Section 6) and morsel-driven parallelism's fix for it (Section 7) is the one must-retain technical core of this lecture — Umbra and HANA are both best understood as refinements of, or alternatives to, that one mechanism, not independent ideas.
- The HANA counterexample on work stealing (Section 9) is worth remembering specifically *because* it contradicts the lecture's own earlier framing — it's the clearest evidence in this lecture that "always work-steal" is not a universal rule.

## Related
- Previous: [[Lecture 7 - JIT Query Compilation and Code Generation]]
- Next: [[Lecture 9 - Parallel Hash Join Algorithms]]
- MOC: not yet built — this course's MOC note does not exist yet in this vault as of this unit's creation.
- Links note: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
