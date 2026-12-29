## Lecture 18 — Quiz
See [[Lecture 18 - Databricks Photon and Spark SQL]]. Answers: [[Lecture 18 - Quiz - Answers]]

### Medium

**M1.** According to the lecture, what is Photon, architecturally?
A. A standalone distributed database system comparable to Dremel or Snowflake
B. A library embedded inside an existing database runtime (Spark/the Databricks Runtime), providing fine-grained operator kernels
C. A replacement for Spark's driver/coordinator node
D. A new distributed file system for Lakehouse storage

**M2.** Why did Spark's first version not support SQL at all?
A. SQL was considered too slow for distributed execution at the time
B. The first version only exposed a low-level RDD API; SQL support came later via Shark, then native Spark SQL
C. Google held a patent on SQL-over-RDD execution
D. Spark was designed exclusively for machine learning workloads, which don't use SQL

**M3.** What specific limitation did Shark (Spark's first SQL layer) have regarding mixing SQL and other code?
A. SQL could only be used for the initial invocation of a program; you couldn't intermix SQL and Spark-API code within the same program
B. Shark could only run read-only queries, never writes
C. Shark required all data to fit in memory before any query could run
D. Shark could not join more than two tables in a single query

**M4.** Per the lecture, why did Spark SQL workloads become CPU-bound rather than disk-bound, contrary to 2010s-era conventional wisdom about OLAP systems?
A. Disks got dramatically faster while the JVM's own computational/memory-management overhead became the real bottleneck
B. Spark SQL deliberately throttled disk I/O to reduce cloud storage costs
C. All Spark SQL deployments moved to in-memory-only storage with no disks at all
D. CPU-bound behavior was unrelated to the JVM; it was caused entirely by network latency

**M5.** What does JNI (Java Native Interface) do in Photon's architecture?
A. It compresses data before writing it to the shuffle service
B. It lets JVM code invoke C++ (Photon) code by passing memory pointers within the same process
C. It replaces Java's garbage collector with a C++ memory allocator
D. It converts SQL queries into Java bytecode directly

**M6.** What is a "position list," as used by Photon (and VectorWise/X100 before it)?
A. A sorted list of all column names in a table's schema
B. A vector of still-valid tuple offsets within a batch, tracking which rows remain active after a filter
C. A ranked list of which operators in a query plan ran slowest
D. The ordered list of join conditions evaluated by the optimizer

**M7.** Why does Photon avoid Hyper-style operator fusion (combining multiple pipeline operators into one generated function)?
A. Because Spark's JVM cannot execute any generated code under any circumstances
B. Because fused operators make it much harder to give users meaningful per-operator query-profiling information, and because Photon doesn't do code generation at all
C. Because operator fusion is incompatible with columnar storage formats
D. Because Databricks's legal team prohibited combining multiple vendors' code in one function

### Hard

**H1.** What is "expression fusion" in Photon, and how does it differ from Hyper-style operator fusion?
A. It is identical to operator fusion, just renamed for marketing purposes
B. It combines multiple primitives *within a single operator* (horizontal fusion), rather than combining multiple operators across a pipeline (vertical fusion)
C. It only applies to join operators, never to filter or aggregation operators
D. It converts SQL expressions into regular expressions for pattern matching

**H2.** Catalyst's physical-to-physical transformation stage is described as Photon's injection point. Why does this pass run bottom-up rather than the normal Cascades top-down search order?
A. Bottom-up search is required by Spark's shuffle service protocol
B. Most queries have more data volume near the bottom of the plan, so starting there maximizes the length of each contiguous all-Photon execution run before a boundary crossing is needed
C. Top-down search was patented by a competing vendor
D. Bottom-up search is simply faster for the optimizer to compute, regardless of data volume

**H3.** How does Spark/Photon's handling of an overflowing hash partition differ from BigQuery/Dremel's approach (from the previous lecture)?
A. Spark pre-allocates more partitions than needed and consolidates underutilized ones; Dremel dynamically adds new partitions on overflow — different mechanisms, same end goal
B. Spark has no mechanism at all for handling overflowing partitions
C. Dremel and Spark use the exact same mechanism, just with different terminology
D. Spark always restarts the entire query when a partition overflows

**H4.** What distinguishes "macro" adaptivity from "micro" adaptivity in Photon's design?
A. Macro adaptivity only applies to joins; micro adaptivity only applies to filters
B. Macro adaptivity happens at shuffle-stage boundaries using query-level statistics (worker rescaling, join-strategy switching); micro adaptivity happens within a single operator, switching implementation variants based on a specific batch's observed characteristics
C. Macro adaptivity is decided by the user via configuration flags; micro adaptivity is fully automatic
D. Macro adaptivity only works with Delta Lake tables; micro adaptivity only works with raw Parquet files

**H5.** Why does Photon rely on Spark's existing JVM-based memory manager rather than implementing its own separate C++ memory manager?
A. C++ memory managers are technically impossible to integrate with the JVM
B. Reusing the existing memory manager avoids duplicating memory-tracking/reporting infrastructure and keeps memory accounting centralized, even though Photon's actual computation runs in C++
C. Spark's license prohibits any external memory management code
D. The JVM memory manager is faster than any C++ implementation could be

**H6.** According to the lecture, what made Cloudera's position in the Spark SQL market structurally weak, independent of any single technical decision?
A. Cloudera never had a cloud offering, despite its name, while AWS made more money running Hadoop than Cloudera did
B. Cloudera's engineers lacked the technical skill to build competitive SQL engines
C. Cloudera was legally barred from distributing Spark
D. Cloudera's core product was entirely unrelated to Hadoop or Spark

### Very Hard

**VH1.** A query plan has a sequence of five operators where Photon has native implementations for operators 1, 2, 4, and 5, but not operator 3. Given Catalyst's stated cost model (minimizing JVM↔C++ transitions, weighted by data volume), what is the most likely overall transition pattern Catalyst would produce, and why might it NOT simply run operators 1-2 in Photon, operator 3 in Java, and 4-5 in Photon?
A. It would always run all five operators in Java, since any single non-Photon operator disqualifies the whole plan from using Photon at all
B. It would run 1-2 in Photon, transition to Java for operator 3 (paying one adapter + one transition cost), then transition back to Photon for 4-5 — exactly the "1-2 Photon, 3 Java, 4-5 Photon" pattern, unless the data volume at that point in the plan is small enough that the transition costs outweigh any benefit, in which case Catalyst might leave more of the plan in Java
C. Catalyst cannot handle any plan where a Photon gap exists in the middle; it is a configuration error
D. Photon always refuses to execute if any single operator lacks a native implementation
Note: this question asks you to reason about what Catalyst's own stated cost model implies in a case the lecture doesn't work through explicitly — defend your answer using the cost model's own stated terms (transition count, weighted by data volume).

**VH2.** Suppose a team is deciding, in 2024, whether to build a brand-new OLAP execution engine using the JVM with a JIT-compilation strategy (Hyper-style). Based on the lecture's own stated reasoning about why Photon chose precompiled primitives over JIT, under what condition would building a NEW Hyper-style JIT engine on the JVM today still be the operationally defensible choice?
A. It is never defensible under any circumstances, per the lecture
B. If the team is small, the workload is narrow and well-understood in advance, and there is no multi-tenant production-debugging burden — conditions under which the organizational costs the lecture names (debugging tooling, specialized hiring) are much smaller
C. Only if the team has unlimited funding, since cost is irrelevant to the decision
D. Only if the system will never be used in production, since JIT engines cannot run in production environments
**VH3.** The lecture frames Delta Lake, Hudi, and Iceberg as solving "the statistics problem" that adaptivity merely mitigates. What is the precise causal mechanism by which converting ingested data to Parquet produces usable statistics as a byproduct?
A. Parquet files are always smaller than raw files, and smaller files are defined as having better statistics
B. The compaction process must actually scan and columnarize the data to write it in Parquet's columnar format, and that scan is what allows statistics to be computed and recorded in the catalog at the same time
C. Statistics are computed by a separate, unrelated service that happens to run on the same schedule as compaction
D. Parquet's file format specification requires statistics to be present, so any valid Parquet file automatically contains them with no extra computation

**VH4.** Why does the lecture argue that Databricks's ~20% price premium for Photon-accelerated compute is framed as a "win-win," and under what condition would this framing fail to hold for a specific customer?
A. It never fails to hold; Photon is always cheaper in aggregate regardless of query shape
B. It's a win-win when faster execution reduces total compute-hours enough to offset the higher per-hour rate; it would fail to hold for workloads dominated by queries too short for Photon's startup/transition overhead to pay off, or for query shapes Photon doesn't accelerate much (e.g., per the lecture's own TPC-H breakdown, gains are uneven across query types)
C. It fails to hold only if the customer is using Delta Lake instead of raw Parquet
D. It fails to hold only for queries that use joins, since Photon doesn't support joins

**VH5.** Contrast Photon's "fine-grained injection" strategy with Presto/Velox's "wholesale engine replacement" strategy (both named in the lecture). What specific constraint does each strategy optimize for, and what does each sacrifice?
A. Both strategies are functionally identical; the only difference is marketing language
B. Photon optimizes for zero customer disruption and incremental rollout, at the cost of permanent JVM↔C++ transition overhead for any operator Photon never implements; Presto/Velox optimizes for a cleaner, fully-native execution core, at the cost of a larger, riskier one-time migration effort for existing customers and code
C. Photon optimizes purely for raw performance with no other constraints; Presto/Velox optimizes purely for cost
D. Photon sacrifices correctness for speed; Presto/Velox sacrifices speed for correctness
