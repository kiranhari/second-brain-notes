---
title: "Chapter 11 — Batch Processing"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, batch-processing, mapreduce, dataflow, ddia]
status: done
---

# Chapter 11 — Batch Processing

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition — Martin Kleppmann & Chris Riccomini. Chapter 11: "Batch Processing." Source: the user's uploaded file.

> [!summary] One-line takeaway
> A batch job treats its input as read-only and regenerates its output from scratch every run, which is what makes it so forgiving of bugs (just fix the code and rerun) and so well suited to large-scale, non-time-sensitive data transformation; MapReduce pioneered this at scale with a rigid map-shuffle-sort-reduce structure, and modern dataflow engines like Spark and Flink keep the same underlying shuffle algorithm while removing most of MapReduce's rigidity and disk I/O overhead.

## Prerequisite concepts (read this first if you are new to this topic)

Before diving into batch processing, keep these three basics in mind:

- **Unix pipes (`|`).** On a Mac/Linux terminal, `cat access.log | sort | uniq -c` chains small programs together where each program reads text from standard input and writes to standard output.
- **Bounded dataset.** Data with a known start and end (for example, "all orders from yesterday" or "a 10 TB folder of logs"), so the job finishes and exits.
- **Throughput vs. latency (Ch. 2).** Batch jobs don't care about answering one user in 20 ms; they care about crunching terabytes per hour as cheaply as possible.

## Why this chapter matters

Chapters 6-10 focused on online, request/response systems and the distributed-systems theory (consensus, linearizability) needed to make them correct. This chapter pivots to a different style of data processing entirely: batch jobs that process huge, bounded datasets over minutes to days rather than milliseconds. It explains the actual machinery (distributed filesystems, job orchestrators, MapReduce, dataflow engines) behind ETL, analytics, and ML training pipelines, and sets up Chapter 12's stream processing as the natural counterpart — a job that never finishes, instead continuously processing new input as it arrives.

## Direct quotes from the book

> [!quote] On what makes batch jobs forgiving
> "If you introduce a bug into the code and the output is wrong or corrupted, you can simply roll back to a previous version of the code and rerun the job, and the output will be correct again... The idea of being able to recover from buggy code has been called human fault tolerance."

> [!quote] On why shuffle is a confusing name
> "The term shuffle is potentially confusing. When you shuffle a deck of cards, you end up with a random order. In contrast, the shuffle we're talking about produces a sorted order, with no randomness."

> [!quote] On MapReduce's current status
> "When it was new, MapReduce was a step forward in terms of the scale of processing that could be achieved on commodity hardware, but now it is largely obsolete and no longer used at Google."

> [!quote] On why you shouldn't write directly to a production database from a batch job
> "Making a network request for every single record is orders of magnitude slower than the normal throughput of a batch task... If all the tasks concurrently write to the same output database at the rate expected of a batch process, that database can easily be overwhelmed."

## The chapter in full (so you never need to re-read it)

### Online vs. batch vs. stream processing

The book draws a three-way distinction that frames the rest of the chapter. **Online (request/response) systems** answer individual requests as fast as possible, with response time as the primary performance metric. **Batch processing jobs** (sometimes called offline systems) take a read-only, bounded input and produce output generated fresh each run; they don't mutate data the way a transaction does, and the output is explicitly *derived* data (per the systems-of-record distinction from Chapter 1). **Stream processing** (Chapter 12) is the third category: a job that never finishes, continuously watching for new input and processing it shortly after it arrives.

### Why immutable input and no side effects is a genuinely good design

Treating a batch job's input as read-only and avoiding external side effects (writing to other databases mid-job) buys several concrete benefits beyond the obvious one of parallelizability:
- **"Human fault tolerance."** If buggy code corrupts the output, you simply roll back to a previous code version and rerun — the output will be correct again. Most object stores and modern open table formats explicitly support this as "time travel." Read/write transactional databases have no equivalent: rolling back buggy *code* does nothing to un-corrupt data that code already wrote.
- **Minimizing irreversibility speeds up iteration.** Because mistakes are cheap and recoverable, feature development can move faster than in an environment where a mistake could cause permanent damage — an idea the book explicitly ties to Agile development's own principles.
- **The same input files can feed multiple, independent downstream jobs**, including monitoring jobs that simply check whether an output looks reasonable (e.g., comparing it to the previous run).
- **Resource efficiency.** It's technically possible to batch-process via OLTP databases and application servers, but doing so is typically far more expensive in compute resources than a purpose-built batch framework.

The trade-off: with most frameworks, downstream output can only be consumed once the *entire* upstream job finishes, and even a single changed byte of input can force reprocessing the whole dataset. Jobs may run for minutes, hours, or days, usually on a periodic schedule; **throughput**, not latency, is the primary performance metric. Some frameworks handle faults by simply restarting the whole job; others (as covered later) tolerate individual node crashes without a full restart.

### Historical arc: MapReduce → dataflow engines → cloud warehouses

MapReduce (Google, 2004) was a genuine breakthrough in scaling commodity-hardware batch processing, and it's the historical ancestor of Hadoop and much of the "big data" movement, largely driven by the mundane but universally important task of log-file analysis (ad pipelines, payment processing, etc.). The book is blunt that MapReduce itself "is largely obsolete and no longer used at Google" today — it has been superseded by **dataflow engines** (Spark, Flink), which keep MapReduce's underlying shuffle algorithm but remove most of its rigidity and unnecessary disk I/O. Meanwhile, cloud data warehouses (BigQuery, Snowflake) have absorbed many of the same scheduling, fault-tolerance, and shuffling techniques, blurring the historical line between "data warehouse" and "batch processing framework" almost entirely. Workflow orchestration has matured in parallel: Hadoop-era tools like Oozie and Azkaban have given way to more general-purpose schedulers (Airflow, Dagster, Prefect) that integrate across many batch frameworks and warehouses at once.

### A worked intuition: Unix tools as a batch pipeline

The chapter builds intuition with a single-machine example: finding the five most-requested URLs in an NGINX access log via `cat | awk '{print $7}' | sort | uniq -c | sort -r -n | head -n 5`. This small pipeline embodies the chapter's core algorithmic idea: **sorting is what groups identical keys together**, after which counting (or any other per-key aggregation) becomes a trivial, memory-light scan over adjacent, identical lines. A hand-written Python equivalent using an in-memory hash table (`defaultdict(int)`) produces the same result, but the comparison surfaces a genuinely important trade-off:

**Sorting vs. in-memory aggregation.** An in-memory hash table works great as long as its *working set* (the number of distinct keys, not the number of records) fits in available memory — even a laptop can count a million occurrences of a handful of distinct URLs in a tiny hash table. If the working set is larger than memory, the sorting approach wins, because it degrades gracefully: segments are sorted in memory, spilled to disk, and merged (the same log-structured-storage principle from Chapter 4), and mergesort's sequential disk access pattern performs well even on spinning disks. GNU `sort` already implements exactly this spill-to-disk, auto-parallelized behavior, which is why a simple Unix pipeline scales to datasets much larger than RAM without the author doing anything special — the real bottleneck becomes disk read throughput. The one hard limitation: Unix tools run on a single machine. Datasets too large for one machine's memory *or disk* are where distributed batch frameworks take over.

### Batch processing in distributed systems: an operating-system analogy

The chapter frames a distributed batch framework as, structurally, a distributed operating system: it needs a filesystem, a scheduler, and a way for programs to pass data to one another, exactly like a single machine's OS kernel, just spread across many nodes.

**Distributed filesystems (DFS).** Analogous to a local filesystem's layered stack (block device → page cache → filesystem → VFS), a DFS breaks files into blocks distributed across machines — but DFS blocks are much larger than local filesystem blocks (HDFS defaults to 128 MB; many object stores use 4 MB; versus ext4's 4,096-byte blocks), which keeps metadata overhead low and lowers the relative cost of seeking to a block at petabyte scale. Unlike local filesystems, DFS blocks don't need to fully occupy their nominal size — a 900 MB file in 128 MB blocks is simply stored as seven full blocks plus one 4 MB remainder. Each machine runs a daemon exposing block read/write access (HDFS's DataNodes); a separate metadata service (HDFS's NameNode) tracks file-to-block mappings, directory structure, and permissions, playing the DFS equivalent of a local filesystem's own metadata bookkeeping. DFSs are built on the **shared-nothing** principle (commodity hardware, ordinary datacenter networking), in contrast to shared-disk NAS/SAN architectures that rely on specialized hardware like Fibre Channel; because commodity hardware fails more often, DFS blocks are replicated across machines (either straightforward full-copy replication, as in Chapter 6, or more storage-efficient erasure coding like Reed–Solomon codes, conceptually similar to RAID but over a network rather than within one machine).

**Object stores** (S3, GCS, Azure Blob, OpenStack Swift) have become a popular DFS alternative, though the line between the two is blurry (some systems like JuiceFS and Ceph expose both APIs). Key differences worth internalizing: objects are addressed by bucket + key (not a true directory hierarchy — the "directory" look is purely a key-naming convention, and "listing a directory" is really a prefix-match operation that behaves like a recursive `ls -R`, with no concept of an empty directory at all); objects are immutable once written (no `fopen`/`fseek`, only whole-object `get`/`put`, with some stores like S3 Express One Zone newly supporting appends); and renames are non-atomic (implemented as copy-then-delete, meaning "renaming a directory" actually means individually renaming every object under that prefix). A further architectural difference: DFSs like HDFS can schedule computation on the same machine that already stores the relevant data block (saving network bandwidth when the code is smaller than the data), while object stores generally separate storage from compute entirely — using somewhat more network bandwidth, but letting CPU/memory scale independently of storage capacity, which modern, very fast datacenter networks make an acceptable trade.

**Distributed job orchestration.** A job-start request (to orchestrators like Kubernetes or Hadoop YARN) carries metadata: task count, per-task CPU/memory/disk needs, a job ID, credentials, input/output parameters, hardware requirements (e.g. GPUs), and the location of executable code. Three recurring components appear across virtually every orchestrator, under different names: **task executors** (YARN's NodeManager, Kubernetes' kubelet) run on each node, fetch and launch the job's code, send liveness heartbeats, and typically enforce security/performance isolation via Linux cgroups; a **resource manager** (backed by ZooKeeper in YARN, etcd in Kubernetes — directly reusing Chapter 10's coordination services) holds the cluster-wide view of available hardware and task status, and is itself a potential scalability/availability bottleneck precisely because it's centralized; a **scheduler** matches pending job requests against the resource manager's view of cluster state to decide which tasks run where.

**Resource allocation is provably hard.** The chapter frames scheduling as balancing fairness against efficiency, and shows with a small example (two 100-core job requests on a 160-core cluster) that every strategy has a real cost: splitting cores between both jobs (fine-grained sharing) works, but reserving all 100 cores for one job before starting it at all (**gang scheduling**) risks idle nodes and potential deadlock if multiple jobs each wait to reserve resources; waiting for cores to free up risks another job grabbing them first (**starvation**); and preempting a running job's tasks to make room wastes the killed tasks' partial progress. At the scale of hundreds or millions of concurrent job requests, finding a truly optimal allocation is **NP-hard**, so real schedulers settle for practical heuristics (FIFO, dominant resource fairness, priority queues, quota-based scheduling, bin-packing algorithms) rather than provably optimal solutions.

**Workflows (DAGs of jobs).** Just as the Unix pipeline chained several commands together, real batch pipelines commonly chain jobs into a **directed acyclic graph (DAG)**, often for one of three reasons: one job's output feeds several independently-maintained downstream jobs; data needs to move between different processing tools (e.g. Spark writes to HDFS, then a SQL engine reads and further transforms it); or a pipeline's internal stages need different sharding keys at different points. The book is careful to distinguish this specific "workflow" meaning (a sequence of data-processing jobs, usually without external RPCs) from the Chapter 5 "durable execution/workflow engine" meaning (a sequence of steps that *does* make RPCs, typically processing much less data per step) — related ideas, genuinely different tools. Unlike a Unix pipe's small in-memory buffer (with inherent backpressure when it fills), most real workflows have each job write its full output to a DFS/object store before the next job reads it, deliberately decoupling the jobs so they can run on independent schedules; a workflow scheduler (Airflow, Dagster, Prefect) then waits for *all* of a job's upstream dependencies to succeed before triggering it, a genuinely different responsibility from a per-job scheduler like YARN's ResourceManager. 50-100-job workflows are common in real organizations, which is exactly why dedicated workflow-scheduler tooling exists rather than ad hoc cron jobs.

**Handling faults.** Because batch jobs run long and have many parallel tasks, at least one task failure (hardware fault, network interruption, or deliberate scheduler preemption) over a job's lifetime is likely, not exceptional. Preemption specifically is common by design on cheap **spot/preemptible instances** (AWS spot instances, Azure spot VMs, GCP preemptible instances), which batch jobs are well suited to exploit precisely because they aren't latency-sensitive — accepting more frequent preemption in exchange for much lower cost. Since batch output is regenerated from scratch, a failed task's partial output can simply be deleted and the task retried elsewhere, without needing to rerun the entire job — MapReduce and its successors deliberately keep parallel tasks independent to make this possible at individual-task granularity. Multi-stage workflows need a bit more care: MapReduce's original solution is to always durably write intermediate data to the DFS and only let downstream tasks read it once the writer has fully completed — safe, but I/O-heavy. Spark instead keeps intermediate data in memory (spilling to local disk only if needed) and tracks the lineage of how each piece of intermediate data was computed, so it can be transparently recomputed if lost; Flink takes yet another approach, based on periodic checkpointed snapshots of task state.

### Batch processing models: MapReduce vs. dataflow engines

**MapReduce**, structurally, mirrors the Unix log-analysis example directly: read input records; call a **mapper** to extract a key and value from each record (independently, with no memory of prior records, so mappers parallelize freely); **sort** all key-value pairs by key (this step is implicit — the framework always does it, you never write it); call a **reducer**, once per key, with an iterator over every value sharing that key (reducers for different keys also parallelize freely). You write the mapper and reducer; the sort step in between is the framework's own foundational algorithm, revisited below as "shuffle." The conceptual lineage is explicitly functional-programming (Lisp's original `map`/`reduce`/`fold`), and the deliberate avoidance of mutable state (every mapper/reducer call depends only on its own explicitly-passed input) is exactly what licenses the framework to run calls in parallel, and to safely retry a failed call on a different node using the same input. The practical downside: implementing anything nontrivial (a join, say) directly against the raw MapReduce API is genuinely laborious, and MapReduce's mandatory file-based I/O between every map and reduce stage prevents **pipelining** (a downstream job can't start processing until the entire upstream job is done).

**Dataflow engines** (Spark, Flink, building on research systems like Dryad and Nephele) fix this by handling an *entire workflow* as a single job, rather than a chain of independent MapReduce subjobs — they explicitly model the flow of data through several processing stages (hence the name), support low-level per-record callback functions just like MapReduce, but also offer higher-level relational-style operators (join, group by, filter, aggregate) directly. Concretely, compared to MapReduce, dataflow engines gain several real advantages: sorting happens only where actually needed, not by default at every stage boundary; consecutive operators that don't change the data's sharding (map, filter) can be fused into a single task, cutting data-copying overhead; because the full workflow's data dependencies are known up front, the scheduler can make **locality optimizations** (placing a consuming task on the same machine as its producing task, exchanging data via shared memory rather than the network); intermediate state usually only needs to live in memory or local disk rather than a fully-replicated DFS write; downstream operators can start as soon as their specific input is ready, rather than waiting for an entire preceding stage; and existing worker processes can be reused across operators instead of MapReduce's one-new-JVM-per-task overhead.

**Shuffling data** is the chapter's single most important mechanical concept: a distributed sorting algorithm where *both* the input and the output are sharded, required because real datasets are far too large to sort on one machine. (The name is explicitly *not* about randomness — a card shuffle, which this is the opposite of; the book flags this naming confusion directly.) Figure 11-1 walks through Hadoop MapReduce's own shuffle concretely: each mapper, for every key-value pair it emits, hashes the key to decide which reducer that pair belongs to, and writes one *separate, locally-sorted* output file per reducer (so mapper 1's output destined for reducer 2 is a distinct file from its output destined for reducer 1 or 3); each reducer then connects to every mapper, fetches its own designated file from each, and merges all of them together mergesort-style, so that all values sharing a key end up consecutive in the merged stream regardless of which mapper originally produced them — at which point the reducer function is invoked once per key with an iterator over all its values. Modern systems (BigQuery and others) have optimized this further by keeping shuffle data in memory and offloading it to dedicated external sorting services that also add resilience.

**Joins and grouping, made easy by sorting.** The chapter's worked example (Figures 11-2/11-3) joins a sharded log of user activity events against a sharded user-profile database on `user_id`: one mapper emits `(user_id, viewed_URL)` from the activity log, another emits `(user_id, date_of_birth)` from the user database; the shuffle guarantees both streams' records for the same user land at the same reducer, and the job can even arrange (via **secondary sort**) for the user-profile record to arrive at the reducer *before* that user's activity events, in timestamp order — letting the reducer simply cache the one date-of-birth value locally, then stream through that user's events emitting `(URL, date_of_birth)` pairs, needing to hold only one user record in memory at a time and never making a single network request mid-join. This pattern is called a **sort-merge join**, since both sides arrive pre-sorted by key and the reducer does nothing more than merge them. A second MapReduce stage can then re-shuffle by URL instead of user ID to compute, say, the age distribution of viewers per page — directly implementing a SQL `GROUP BY` and aggregation via exactly the same sort-then-iterate mechanism.

**Query languages and the convergence with data warehouses.** With raw operational scale now "more or less solved" per the book, the field's attention has shifted to programming-model usability: MapReduce, dataflow engines, and cloud warehouses have all converged on **SQL** as a shared lingua franca, both because it requires less code than hand-rolled mappers/reducers and because it enables genuinely interactive, iterative exploratory querying for non-engineers (analysts, finance, product teams). Crucially, this isn't purely a human-usability win — a query engine that compiles SQL down through a syntax tree into physical operators can apply **cost-based optimization** (choosing join algorithms, even reordering joins to minimize intermediate state) that a hand-written MapReduce job never gets for free. Pig, DataFrame APIs, and newer languages like Morel exist for cases where a step-by-step pipeline (rather than one large declarative query) is the more natural fit; Gremlin and similar graph query languages cover graph-specific batch workloads. Meanwhile, cloud data warehouses have themselves absorbed batch-processing-style scheduling, fault tolerance, and shuffle techniques (often atop a DFS), while batch frameworks have absorbed columnar storage (Parquet) and vectorized execution for SQL-shaped workloads — the two categories now overlap enough that, per the book, the choice between them often comes down to cost, convenience, and existing tooling rather than a hard technical boundary. Not everything fits SQL cleanly, though: iterative graph algorithms (PageRank), complex ML pipelines, and multimodal data (image/video/audio) are all workloads the chapter flags as awkward to express relationally, and row-by-row computation is specifically inefficient against columnar storage formats, pushing those cases back toward general-purpose batch frameworks.

**DataFrames** give data scientists a Pandas/R-style API (a table of typed columns, manipulated via function calls rather than one large SQL string) that scales past what fits on a single machine, via Spark, Flink, or Daft. A subtle but real gotcha the book flags: local, in-memory DataFrames (Pandas) are typically indexed and ordered, while distributed DataFrames generally are *not* — a difference that can surprise engineers migrating code from a laptop notebook to a cluster. Execution models also diverge: Pandas executes each DataFrame call immediately (eager execution), while Spark instead builds an entire query plan from chained DataFrame calls and optimizes it before ever touching the cluster, much closer to how a SQL query planner behaves than how Pandas behaves. Frameworks like Daft go further, running small operations client-side and only pushing large ones to a cluster, using a shared columnar in-memory format (Apache Arrow) so both sides of that split agree on data representation.

### Batch use cases, across nearly every industry

The chapter is explicit that batch jobs are an excellent fit wherever there's a lot of data *and* data freshness doesn't matter — a combination that covers far more real-world work than the phrase initially suggests: accounting/inventory reconciliation, periodic demand forecasting in manufacturing, recommendation-model training at ecommerce/media/social companies, and (notably) the US banking network, which the book states runs almost entirely on batch jobs.

- **ETL** (extract-transform-load, and its ELT variant) is a natural fit because most warehouse transformations (filtering, projecting fields) are "embarrassingly parallel," and workflow schedulers make these pipelines easy to orchestrate, retry on transient failures, and — crucially — easy to *debug*, since a failed job's partial files can simply be inspected directly. This debuggability is explicitly called out as the thing that has recently let **individual product teams**, not just a central data-engineering team, safely own and manage their own pipelines, under newer governance practices like data mesh, data contracts, and data fabric.
- **Analytics** workloads split into **pre-aggregation queries** (rolling data up into OLAP cubes/data marts on a schedule, sometimes feeding dedicated real-time OLAP stores like Druid or Pinot) and **ad hoc queries** (interactive, iterative exploration by analysts, where response time genuinely matters). The "data lakehouse" architecture (Apache Iceberg-style table formats + a catalog like Unity, atop a DFS/object store) is the book's name for running SQL analytics directly against batch-processing infrastructure, blurring warehouse and batch-framework boundaries still further.
- **Machine learning** uses batch processing for feature engineering, model training (training data in, model weights out), and **batch inference** (bulk, non-real-time prediction, including offline model evaluation). Graph-heavy ML workloads (recommendation/ranking engines) commonly use the **bulk synchronous parallel (BSP)** model — also called the Pregel model, after Google's paper that popularized it — where graph algorithms repeatedly propagate information along edges until some convergence condition or edge-exhaustion point is reached. Batch processing is also now a core part of **LLM data preparation**: extracting plain text from HTML, deduplicating/filtering low-quality documents, and tokenizing/embedding text, all embarrassingly parallel steps well suited to purpose-built frameworks like Kubeflow, Flyte, and Ray (notably used by OpenAI as part of ChatGPT's own training pipeline).
- **Serving derived data** is where the chapter issues its sharpest warning: don't write directly from a batch job to a production database, one record at a time, via a normal client library. Three concrete reasons: per-record network requests are orders of magnitude slower than normal batch throughput; many parallel batch tasks hammering the same database concurrently can overwhelm it and degrade its serving performance for everyone else; and batch jobs' clean all-or-nothing output guarantee (a whole job either fully succeeds or produces nothing) is lost the instant a job writes externally visible side effects mid-run, since a retried, previously-failed task can duplicate its own prior partial output with no way to "undo" what already escaped the job. The recommended pattern instead: push precomputed output through a streaming system (Kafka and similar), which is optimized for sequential writes, naturally buffers and lets downstream systems throttle their own read rate, supports multiple independent downstream consumers from one batch job's output, and can even double as a security boundary (deployed in a DMZ network between batch and production environments) — though streaming doesn't automatically restore the all-or-nothing guarantee either; consumers still need an explicit "job complete" signal and must hide not-yet-finalized data until it arrives, conceptually identical to an uncommitted transaction under read-committed isolation (Chapter 8). A separate, simpler pattern for bootstrapping brand-new databases: build the whole database inside the batch job itself and bulk-load the finished files straight in (TiDB Lightning, Pinot's Hadoop import jobs, RocksDB's SST bulk-import API) — fast, and well suited to atomically swapping in an entirely new dataset version, though harder to use for incremental updates, which is why some systems (Venice) support a hybrid of bulk-load bootstrapping plus incremental row-level updates.

### Summary

Batch processing frameworks are built from the same three conceptual layers as an operating system — storage (distributed filesystems/object stores), orchestration (job/resource scheduling), and computation (MapReduce or a dataflow engine) — applied across a cluster instead of one machine. MapReduce's map-shuffle-sort-reduce structure, while now largely superseded by more flexible and efficient dataflow engines, still underlies the core shuffle algorithm that makes distributed joins and aggregations tractable at scale. As the field's operational challenges have become "more or less solved," the center of gravity has shifted toward programming-model usability: SQL, DataFrame APIs, and the near-total convergence of batch processing frameworks with cloud data warehouses.

## Core concepts (quick-scan version)

| Term | One-line definition |
|---|---|
| Online vs. batch vs. stream | Request/response, bounded-input-run-once, and never-finishing continuous processing |
| Human fault tolerance | Bugs are cheap to fix because batch output is simply regenerated from scratch |
| Working set | The number of distinct keys a job needs random access to, not the total record count |
| Distributed filesystem (DFS) | Files broken into large, replicated blocks spread across machines (HDFS, GlusterFS, CephFS) |
| Object store | Bucket + key storage (S3, GCS, Azure Blob); immutable objects, prefix-based pseudo-directories |
| Job orchestrator | Task executors + resource manager + scheduler (YARN, Kubernetes) |
| Workflow / DAG | A dependency graph of batch jobs, each consuming another's output (Airflow, Dagster, Prefect) |
| Spot/preemptible instance | Cheap, low-priority compute that can be killed anytime; well suited to batch |
| Mapper | Extracts a key-value pair from each input record, independently, no shared state |
| Reducer | Processes all values sharing one key, once the shuffle groups them together |
| Shuffle | Distributed sort that groups same-key records together across shards (not random!) |
| Sort-merge join | Joining two pre-sorted-by-key streams by simple merge, no network requests mid-join |
| Secondary sort | Arranging a reducer's input so one record type always arrives before another |
| Dataflow engine | Spark/Flink-style engine treating a whole workflow as one job, more flexible than MapReduce |
| Data lakehouse | SQL analytics directly over a DFS/object store via a table format (Iceberg) + catalog |
| Bulk synchronous parallel (BSP) / Pregel model | Graph processing via repeated edge-wise propagation until convergence |

## Explain it simply (the Feynman test)

Imagine you have 100 giant boxes of unsorted receipts from 1,000 stores, and you want the total sales per store. You hire 10 helpers (**mappers**): each helper grabs 10 boxes, reads each receipt, and writes `(store_name, amount)` on a sticky note. Next, all sticky notes for "Store A" are sorted into one pile, all for "Store B" into another (**the shuffle** — confusingly named, because it actually *sorts and groups* rather than randomizing!). Finally, each helper grabs a few store piles (**reducers**) and adds up the numbers in each pile.

Why is that so powerful? Because if a helper trips and drops their pile halfway through, you didn't touch the original 100 boxes of receipts — you just hand them a fresh stack of sticky notes and redo that small piece. And modern engines like **Spark** and **Flink** speed this up by skipping unnecessary disk saves between steps.

## First-principles breakdown

**Claim: "Batch jobs are just slower, clunkier versions of online queries."** Decompose this to what each is actually optimized for: an online system's entire design (indexes, caching, low-latency storage engines) exists to answer one specific, narrow question quickly, repeatedly, for many different callers. A batch job's design optimizes for the opposite shape of problem entirely: scanning and transforming an entire, bounded dataset once, where the cost of *setting up* the computation (reading input, shuffling, writing output) is amortized across the whole dataset rather than paid per-query. The deeper structural reason immutability and "no side effects" aren't just nice-to-haves but load-bearing design choices: an online system's correctness depends on handling arbitrary interleavings of concurrent requests safely (hence Chapter 8's entire isolation-levels discussion), while a batch job's correctness only has to hold for *one* full run against a frozen input, which is a dramatically simpler problem to reason about, test, and recover from. "Rerun it" is a viable fix specifically because nothing about a batch job's correctness depends on timing or concurrent interleaving in the way an online transaction's does.

**Claim: "MapReduce is obsolete, so it's not worth learning."** This conflates "no longer the best tool to reach for" with "no longer worth understanding." Decompose what actually changed: the *shuffle* algorithm (sort-based grouping of same-key records across shards) that MapReduce popularized did not become obsolete — it is still the mechanism underneath Spark, Flink, and even BigQuery's own shuffle implementation, as the book explicitly states. What became obsolete was MapReduce's specific *execution strategy* around that algorithm: mandatory synchronous disk writes between every map and reduce stage, rigid map-then-reduce staging with no operator fusion, and one-JVM-per-task startup overhead. In other words, the *problem* MapReduce solved (how do you sort and group data too large for one machine) is permanent and foundational; only the specific, comparatively inefficient *solution* aged out, superseded by solutions to the exact same underlying problem. This is a recurring pattern worth recognizing generally: a foundational algorithm outliving the specific system that first popularized it at scale.

## Visual representation

![Figure 11-1: a MapReduce job's shuffle, with three mappers and three reducers](Images/Ch11-Figure-11-1-mapreduce-shuffle.png)
*The book's own Figure 11-1 — each mapper writes one separate, pre-sorted file per reducer; each reducer fetches its file from every mapper and merges them.*

![Figure 11-2: a join between user activity events and a user profile database](Images/Ch11-Figure-11-2-join-activity-events.png)
*The book's own Figure 11-2 — the join problem the next figure solves: matching page-view events to the user who made them, across two separately sharded datasets.*

![Figure 11-3: a sort-merge join on user ID](Images/Ch11-Figure-11-3-sort-merge-join.png)
*The book's own Figure 11-3 — shuffling both mappers' output by user ID lands each user's profile and activity events at the same reducer partition, with no network request needed mid-join.*

```mermaid
flowchart LR
    A["Input shards\n(DFS / object store)"] --> B["Map task 1"]
    A --> C["Map task 2"]
    A --> D["Map task 3"]
    B --> E["Shuffle\n(sort + group by key)"]
    C --> E
    D --> E
    E --> F["Reduce task 1"]
    E --> G["Reduce task 2"]
    E --> H["Reduce task 3"]
    F --> I["Output shards\n(DFS / object store)"]
    G --> I
    H --> I
```

```mermaid
flowchart TD
    A["Need to process a large,\nbounded dataset?"] -->|No, need request/response| B["Online system\n(Chapters 2-10)"]
    A -->|No, need continuous processing\nof an unbounded stream| C["Stream processing\n(Chapter 12)"]
    A -->|Yes| D{"Fits comfortably\nin SQL?"}
    D -->|Yes| E["SQL query engine / warehouse\n(Spark SQL, Trino, BigQuery)"]
    D -->|No, iterative/graph/ML/multimodal| F["General-purpose batch framework\n(Spark, Flink, Ray)"]
```

## Worked example — built directly in your vault

See [[Chapter 11 - MapReduce Shuffle Simulation]] for a small, runnable Python simulation of the exact shuffle-and-sort-merge-join mechanism Figures 11-1 through 11-3 describe: two sharded, independently-mapped datasets (user activity events and a user database) correctly joined on `user_id` purely by hashing, sorting, and merging, with no node ever needing to hold more than one user's data in memory at a time.

## Real-world implementation guide

When you build batch data pipelines in practice:

1. **Start single-node before reaching for Spark.** If your dataset fits on one beefy machine (tens to hundreds of GBs in Parquet), **DuckDB** or Polars is often faster, cheaper, and 10x simpler than spinning up a distributed cluster.
2. **Keep inputs immutable.** Never overwrite raw input files in S3/GCS; write outputs to a new versioned path so you can safely re-run buggy jobs (**human fault tolerance**).
3. **Avoid writing batch outputs row-by-row into a live OLTP database.** Write bulk files (or stream through Kafka) instead of hammering your production database with millions of `INSERT`/`UPDATE` queries.
4. **Watch out for skew (celebrity keys).** If one key has 50% of all events, one reducer will stall the entire job; use salted keys or map-side aggregation.

## What the book doesn't tell you — community perspective (2026)

- **MapReduce's early "scalability" claims were partly an artifact of weak baselines, not pure algorithmic superiority.** [Murat Demirbas's own DDIA chapter commentary](http://muratbuffalo.blogspot.com/2024/11/ddia-chp-10-batch-processing.html) (Demirbas is also one of the book's own cited references on serializable snapshot isolation) recalls being skeptical of MapReduce back in the 2010s specifically because of its heavy data movement and synchronization costs, and cites Frank McSherry's well-known critique that many of MapReduce's reported scalability wins were measured against comparatively unoptimized single-machine baselines, not a genuinely superior algorithm. His own reframing: users tolerated MapReduce's inefficiency primarily because it insulated them from distributed-systems complexity, not because it was fast — people didn't mind jobs taking a few extra hours, since batch jobs are inherently offline to begin with.
- **MapReduce's retirement inside Google itself is documented, not just inferred from this chapter's own wording.** Community discussion from 2026 confirms Google's internal successor path went through "Flume" and then "Cloud Dataflow" (later standardized as Apache Beam), explicitly reframing the shift as moving from individually-scheduled "jobs" to unified "pipelines" that can express both batch and streaming computation in one model — a more concrete, traceable lineage than the book itself spells out.

## Deeper commentary — how this applies to your setup specifically

If you ever find yourself tempted to have a batch job write directly to a live production database inside a loop, the chapter's own warning is worth treating as close to an absolute rule rather than a soft suggestion: the three failure modes it names (network overhead, serving-load overwhelm, and loss of all-or-nothing semantics) compound with each other under real production load, not just in theory. The chapter's own recommended fix — route through a stream/queue, and have consumers hide not-yet-finalized data until an explicit "done" signal — is a pattern worth recognizing by name the next time you see "and then we just insert it straight into Postgres" in a batch-job design review.

## In your own words (fill this in yourself)

Without looking above, explain in 2–4 sentences: what does the **shuffle** step actually do in MapReduce, and why are modern **dataflow engines** (Spark/Flink) faster than chaining multiple MapReduce jobs?

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Before writing a batch job that calls out to a production database per-record, check whether a queue/stream-based handoff would avoid overwhelming that database under concurrent task load.
- [ ] If a batch pipeline you maintain has grown into 10+ interdependent jobs run via ad hoc cron, evaluate whether a workflow scheduler (Airflow, Dagster, Prefect) would make its dependency structure and failure recovery easier to reason about.
- [ ] When choosing between a general-purpose batch framework and a SQL/warehouse-native approach for a new pipeline, check first whether the computation is naturally expressible as joins/filters/aggregates (favor SQL) or needs iteration/graph traversal/non-relational data (favor a framework like Spark or Flink).

## Questions / things to decide for your own vault

- Does any pipeline you maintain write directly to a production database from inside a batch job? Would the chapter's recommended streaming-handoff pattern reduce risk there?
- Have you ever hit the "can't start the next job until the whole upstream job finishes" limitation the chapter names? Would a dataflow engine's pipelining have helped?

## Glossary (chapter-specific, beginner-oriented)

- **Immutable input**, raw data files that are never edited once written, making batch jobs safe to rerun.
- **DAG (Directed Acyclic Graph)**, a flowchart of tasks with arrows showing which job must finish before the next starts (no loops).
- **Operator fusion**, combining two consecutive steps (like filter + map) into one pass so data isn't written to disk in between.
- **Skew / Straggler task**, when one key has way more data than others, leaving 99% of workers finished and waiting on one slow worker.

## Practice

- Exercises: [[Chapter 11 - Exercises]] · Answers: [[Chapter 11 - Exercises - Answers]]
- Quiz: [[Chapter 11 - Quiz]] · Answers: [[Chapter 11 - Quiz - Answers]]
- First-principles assignments: [[Chapter 11 - First-Principles Assignments]] · Answers: [[Chapter 11 - First-Principles Assignments - Answers]]
- Flashcards for this chapter: tagged `#flashcards/ddia/ch11` in [[Designing Data-Intensive Applications - Flashcards]]

## Video

- ["MapReduce Explained (Dean & Ghemawat, 2004)" (YouTube)](https://www.youtube.com/watch?v=JTPLfD84qZk) — a walkthrough of the original 2004 Google paper this chapter's whole historical arc is built on; confirmed as a real, correctly titled video before including it.

## Sources (external, beyond the book)

- ["DDIA: Chp 10. Batch Processing" — Murat Demirbas's blog](http://muratbuffalo.blogspot.com/2024/11/ddia-chp-10-batch-processing.html) — community perspective from a researcher the book itself cites elsewhere, on MapReduce's real scalability story and Google's own migration away from it

## Footnotes

[^1]: The "human fault tolerance" framing for batch processing's forgiving error-recovery model is attributed in the book's own references to prior work on this specific term, cited by the book as reference [1] in Chapter 11.

## Claude's pick — what I'd flag as most important

- The single most load-bearing idea in this chapter is the shuffle algorithm itself: sorting as the universal mechanism for grouping, joining, and aggregating data too large for one machine — it's worth recognizing this same mechanism wherever it resurfaces, including inside modern cloud warehouses' own shuffle implementations.
- The warning against writing directly to a production database from inside a batch job deserves to be remembered as a concrete, three-part argument (network overhead, serving-load overwhelm, lost all-or-nothing semantics), not just a vague "that's bad practice."
- The chapter's framing of "human fault tolerance" (cheap-to-fix bugs because output is always regenerated from scratch) is worth carrying into how you evaluate any new data pipeline's design: ask whether a bug in it would be a quick rerun, or a permanent mess.

## Related

- Previous: [[Chapter 10 - Consistency and Consensus]]
- Next: [[Chapter 12 - Stream Processing]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Worked example: [[Chapter 11 - MapReduce Shuffle Simulation]]
- Practice: [[Chapter 11 - Exercises]], [[Chapter 11 - Quiz]], [[Chapter 11 - First-Principles Assignments]]
