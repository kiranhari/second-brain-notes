## Lecture 17 — Quiz
See [[Lecture 17 - Google BigQuery and Dremel]]. Answers: [[Lecture 17 - Quiz - Answers]]

### Medium

**M1.** What was the original motivating problem that led Google to build Dremel?
A. Reducing storage costs on GFS by compressing protocol buffers more aggressively
B. Letting engineers run SQL queries over data artifacts scattered across GFS, instead of writing C++ MapReduce jobs
C. Replacing BigTable as Google's primary transactional storage engine
D. Providing a faster alternative to Spanner's distributed transaction protocol

**M2.** In BigQuery/Dremel's architecture, where does a worker in Stage N+1 get its input data from?
A. Directly from the memory of the Stage N workers that produced it
B. From a local disk cache maintained by the coordinator
C. From the in-memory shuffle service, which Stage N workers wrote their output to
D. From a re-scan of the original source files on Colossus

**M3.** Why must every task in this architecture be deterministic and idempotent?
A. So that query results can be cached indefinitely across unrelated queries
B. So that a straggler or crashed task can be safely killed and re-executed on another worker with guaranteed-identical results
C. So that the cost-based optimizer can estimate runtime accurately
D. So that Capacitor files can be compressed more effectively

**M4.** What is Capacitor?
A. Google's internal, non-open-source columnar file format, roughly comparable to Parquet/ORC
B. The name of BigQuery's cost-based query optimizer
C. The custom hardware accelerator used by the in-memory shuffle service
D. An open-source SQL dialect meant to unify Google's internal query engines

**M5.** What happened to Google's "Zeta SQL" standardization effort, per the lecture?
A. It became the de facto standard SQL dialect adopted by most open-source database systems
B. It was deprecated in favor of adopting the ISO SQL standard directly
C. It is effectively dead — infrequent updates, unanswered issues, and essentially only Apache Beam uses it
D. It was merged into PostgreSQL's own grammar and parser

**M6.** What indexing and join support does BigQuery provide, per the lecture?
A. B-tree indexes and support for hash, merge, and nested-loop joins
B. Only inverted/search indexes, and only hash joins
C. No indexing at all, but full support for all standard join algorithms
D. Bitmap indexes only, with merge joins as the sole join strategy

### Hard

**H1.** A query's Stage 1 output lands in the shuffle service, and the coordinator observes that one table's actual row count is far smaller than expected. Which adaptive response does the lecture describe as a *direct consequence* of this specific observation?
A. The query is aborted and restarted with a fresh logical plan from scratch
B. The coordinator may switch from a shuffle join to a broadcast join for the next stage
C. The coordinator automatically materializes the small table as a permanent view
D. The system falls back to a nested-loop join since hash joins require large build sides

**H2.** The lecture contrasts Dremel/BigQuery's shuffle approach with Hadoop's and with classical parallel databases'. Which statement correctly characterizes that three-way contrast?
A. Hadoop wrote intermediate results to disk between every stage (fault-tolerant but slow); classical parallel DBs had no mid-query checkpoint at all (fast but not fault-tolerant); BigQuery's in-memory shuffle aims for a middle path
B. All three approaches are functionally identical; only the marketing terminology differs
C. Classical parallel databases pioneered in-memory shuffling, which Hadoop and BigQuery both later copied
D. Hadoop and BigQuery both avoid any intermediate checkpointing, while only classical parallel databases checkpoint between stages

**H3.** Why does the lecture say Impala's architecture represents a partial departure from "true" disaggregated storage?
A. Impala doesn't support SQL at all, only a procedural query language
B. Impala installs a lightweight execution component directly on each HDFS data node, co-locating some compute with storage rather than keeping them fully separate
C. Impala stores all data exclusively in memory with no persistent storage layer
D. Impala requires a dedicated shuffle service running on separate hardware from both storage and compute

**H4.** According to the lecture, what distinguishes BigQuery's shuffle approach from Snowflake's, even though both systems support shuffling?
A. Snowflake's shuffle is always synchronous while BigQuery's is always asynchronous
B. BigQuery shuffles unconditionally between every stage; Snowflake only shuffles when a given query actually needs it
C. Snowflake doesn't support shuffle-based joins at all
D. BigQuery's shuffle service runs only on dedicated custom hardware while Snowflake's runs entirely on commodity CPUs

**H5.** The rule-based optimizer in BigQuery includes a special case for star schemas. What does it specifically do differently in that case?
A. It refuses to execute the query until statistics are manually supplied
B. It automatically converts the query into a materialized view
C. It builds hash tables on the dimension tables first, then streams the fact table through a single pipeline probing each hash table
D. It partitions the fact table by every dimension table's primary key before any joins begin

**H6.** Why does the coordinator do one batched request to the catalog/metadata service rather than letting individual workers look up file metadata themselves?
A. Batched requests are required by GFS's file-locking protocol
B. Letting thousands of workers independently query the catalog when tasks start could flood it with requests; a single batched lookup embeds everything needed into the logical plan up front
C. The catalog service only accepts one connection at a time by design
D. Workers are not permitted to communicate with any service other than the shuffle service

### Very Hard

**VH1.** Suppose a system implemented BigQuery's exact shuffle-checkpoint architecture but made every task's output non-deterministic (e.g., aggregation order depended on arbitrary thread-scheduling timing, producing slightly different floating-point sums on each run). What specifically would break first?
A. Nothing would break; the shuffle service's durability makes determinism unnecessary
B. The query optimizer would be unable to generate any logical plan at all
C. Straggler/crash recovery would become unsafe — re-executing a killed task on another worker could silently produce a different result than the original would have, corrupting the final answer without detection
D. The Capacitor file format would fail to compress the output correctly

**VH2.** The lecture frames unconditional per-stage shuffling (BigQuery) versus only-when-needed shuffling (Snowflake) as a live, unresolved design fork rather than a settled question. Under what workload characteristic would unconditional shuffling's fixed per-stage overhead most plausibly fail to pay for itself?
A. A workload dominated by queries with deep multi-stage joins over completely unprofiled, newly-uploaded files
B. A workload dominated by simple, single-stage queries that never require any join-strategy or worker-count adaptation, run at very high query volume
C. A workload where materialized views cover the vast majority of queried tables
D. A workload where every query touches at least three different fact tables

**VH3.** The in-memory shuffle service gives BigQuery fault tolerance, elastic rescaling, and join-strategy adaptation from what the lecture frames as essentially one underlying mechanism. What is that one mechanism, stated most precisely?
A. Custom hardware acceleration that makes memory access fast enough to tolerate node failure
B. A durable, centrally-observable checkpoint/pause point between every stage, where real (not estimated) data is visible before the next stage commits to a plan
C. The use of Protocol Buffers as the universal serialization format across all stages
D. Borg's ability to restart stateless containers automatically on failure

**VH4.** Why does Pavlo say that classical parallel distributed databases from the '80s/90s did not implement mid-query checkpointing, even though the general idea of shuffle stages already existed in that era?
A. Mid-query checkpointing was computationally infeasible on 1980s hardware due to CPU limitations, unrelated to disk speed
B. They were designed assuming higher-end, rarely-crashing hardware, so the cost of writing/replicating intermediate results to slow disk for crash recovery wasn't judged worth paying, unlike Hadoop's cheap, failure-prone machine assumption
C. SQL itself did not yet support the constructs needed to express a staged query plan
D. Checkpointing was patented by IBM at the time, blocking other vendors from implementing it

**VH5.** A query optimizer with full, reliable statistics on every table decides on a join order and join strategy entirely before execution begins, and never revisits that decision. Contrast this with BigQuery's approach, and identify the precise condition under which BigQuery's adaptive approach provides no benefit over the statistics-first approach.
A. BigQuery's approach never provides benefit regardless of conditions, since adaptive replanning always adds overhead
B. When the system's pre-execution estimates (however they were derived) already exactly match what Stage 1 actually produces, so there is nothing for the mid-query observation to correct
C. When the query involves more than two tables
D. When the query touches a materialized view instead of raw files

**VH6.** The lecture notes BigQuery's cost-based optimizer activates only "when some statistics exist," mostly meaning materialized views. What's the deepest reason this is a narrower condition than "whenever cost-based optimization would help"?
A. Materialized views are rare relative to total query volume, so most of BigQuery's workload gets only rule-based optimization even in cases where real statistics, had they existed, would have changed the optimal plan
B. Materialized views always contain outdated statistics, making cost-based optimization actively harmful whenever it is used
C. Cost-based optimization is disabled by default and must be manually enabled per query
D. Rule-based optimization always produces an equal-or-better plan than cost-based optimization would, making the distinction moot
