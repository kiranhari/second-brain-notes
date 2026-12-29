## Lecture 19 — Quiz
See [[Lecture 19 - Snowflake Data Warehouse Internals]]. Answers: [[Lecture 19 - Quiz - Answers]]

### Medium

**M1.** Who were Snowflake's three founding engineers, per the lecture?
A. Michael Stonebraker and two students from MIT
B. Two ex-Oracle engineers plus the developer behind VectorWise
C. The founders of ParAccel, which later became Redshift
D. A team spun out of Google's Dremel project

**M2.** What was unusual about Snowflake's go-to-market decision at launch, compared to most database vendors at the time?
A. It only sold through resellers, never directly to customers
B. It ran exclusively in the cloud from day one and refused on-premises deployment despite customer pressure
C. It gave the product away for free and monetized only support contracts
D. It required customers to write their own storage drivers

**M3.** Where does Snowflake maintain its worker-side cache of intermediate results and recently fetched persistent data?
A. On a dedicated, separately billed caching service shared across all customers
B. In a remote Redis cluster managed by the cloud services layer
C. On the worker node's own locally attached storage (not EBS/network storage)
D. Entirely in the coordinator's memory

**M4.** What happens, per the lecture, when a single worker node fails in the middle of a running query?
A. The coordinator reassigns the failed worker's task to another worker, and the query continues
B. The entire query is killed and restarted from the beginning
C. The query pauses until the failed node is automatically replaced
D. Only the failed worker's intermediate results are recomputed, in place

**M5.** When a Snowflake worker performs work stealing from a falling-behind peer, where does it retrieve the stolen data from?
A. Directly from the peer's local cache, to save time
B. From the coordinator's own buffer pool
C. From S3 (or the relevant object store), never from the peer's cache
D. From a dedicated shuffle service built specifically for this purpose

**M6.** What statistics does Snowflake's catalog maintain per micro-partition for query optimization, per the lecture?
A. Full histograms and HyperLogLog-style sketches for every column
B. Only row counts, with no column-level statistics at all
C. Basic zone maps (min/max per column), with no histograms or sketches
D. A B+-tree index over every indexed column

**M7.** What is Snowflake's internal, historically rooted name for its query optimizer?
A. The planner
B. The compiler
C. The cascade engine
D. The binder

### Hard

**H1.** In Snowflake's "flexible compute" mechanism, why can't intermediate results from a query fragment running on borrowed (another customer's idle) hardware be cached on that hardware's local disk?
A. Borrowed hardware has no local disk at all, only network-attached storage
B. The borrowing customer's query might be flagged as suspicious by security monitoring
C. The lending customer could reclaim their machine at any moment, so intermediate state there isn't safe to rely on — it's written back to S3 instead
D. Local disk caching is disabled globally across all Snowflake compute to reduce costs

**H2.** The lecture draws a specific contrast between how Snowflake handles semi-structured data type inference versus how Dremel and Photon handle it. Which statement correctly describes that contrast?
A. Snowflake infers types at query runtime; Dremel and Photon infer types at ingestion
B. Snowflake infers types at ingestion time, since it controls its own proprietary storage format; Dremel and Photon must infer types at runtime since they query pre-existing files they never ingested
C. All three systems infer types identically, at query compile time, using the same shared codebase
D. None of the three systems perform type inference; all require an explicit user-defined schema

**H3.** According to the lecture, why does Snowflake's optimizer reuse the same expression-evaluation codebase for both query runtime execution and optimizer-time statistical reasoning (e.g., deciding whether a micro-partition's zone map could satisfy a compound expression)?
A. To reduce binary size, since Snowflake is written in C++ and binary size is a major constraint
B. To guarantee consistent semantics between how an expression is evaluated on real data and how it's reasoned about abstractly, avoiding two parallel, potentially inconsistent implementations
C. Because Cascades-style optimizers require all expression logic to run inside the memo table
D. To allow customers to write custom UDFs that execute during query planning

**H4.** In the Databricks vs. Snowflake TPC-DS benchmark dispute described in the lecture, what was Databricks's central counter-argument against Snowflake's reproducible, publicly reproducible benchmark numbers?
A. Snowflake's benchmark ran on unaudited, non-TPC-compliant hardware
B. Snowflake's fast numbers relied on data already ingested and reclustered into its proprietary format, omitting the real-world time cost of that data preparation
C. Snowflake's numbers were run on a different, more powerful cloud region than Databricks used
D. Snowflake secretly used a cached version of the query results rather than re-executing the queries

**H5.** Why does the lecture say Snowflake's kill-and-restart failure model is more tolerable in practice than it might sound in the abstract?
A. Because Snowflake replicates every worker's state continuously, so restarts are nearly instantaneous
B. Because Snowflake queries typically run fast on comparatively few machines, making the odds of hitting any node failure during a given query's lifetime low
C. Because customers are never charged for a restarted query, removing any practical cost
D. Because Snowflake's SLA guarantees zero worker failures under normal operation

### Very Hard

**V1.** A query plan contains a join where the probe side performs a large scan. Snowflake's optimizer has injected a disabled-by-default aggregation-pushdown operator below that scan. Under which condition, per the lecture, would this operator actually be enabled at runtime?
A. Whenever the query contains a GROUP BY clause anywhere in the plan
B. Whenever the observed data volume flowing through exceeds what the cost model anticipated
C. Whenever the customer manually sets a session-level optimizer hint
D. Whenever the join's build side is smaller than 16MB (one micro-partition)

**V2.** The lecture explains that Snowflake's catalog survived FoundationDB's 2015 acquisition by Apple. What specific contractual mechanism allowed this, and what is the resulting (as of the lecture) constraint on how Snowflake contributes to FoundationDB's codebase?
A. Snowflake acquired a full perpetual license to FoundationDB's binaries; no further constraint exists since FoundationDB was never open-sourced
B. Snowflake had an escrow/source-access clause triggered by the acquisition; Snowflake engineers cannot commit code directly upstream and must route patches through Apple employees
C. Snowflake forked FoundationDB entirely and has run an independent, incompatible version ever since
D. Apple granted Snowflake an exclusive license that bars any other company from using FoundationDB
