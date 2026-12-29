## Lecture 19 — Quiz — Answers
See [[Lecture 19 - Snowflake Data Warehouse Internals]]. Questions: [[Lecture 19 - Quiz]]

### Medium

**M1.** B — Two ex-Oracle engineers (Benoit Dageville and Thierry Cruanes) plus Marcin Żukowski, the VectorWise developer, recruited together by Sutter Hill Ventures. (§2)

**M2.** B — Snowflake ran exclusively in the cloud from launch and explicitly refused on-premises deployment despite early customer pressure to support it. (§2)

**M3.** C — On the worker node's own locally attached storage (local SSD), not EBS or any network-attached storage, to avoid the latency of network round-trips for cached data. (§5)

**M4.** B — The entire query is killed and restarted from the beginning; Snowflake deliberately does not implement per-task reassignment the way Dremel/Spark do. (§6)

**M5.** C — Always from S3 (or the relevant object store), never from the struggling peer's cache, specifically to avoid imposing additional load on an already-slow node. (§6)

**M6.** C — Basic zone maps (per-partition, per-column min/max ranges) only; Snowflake does not maintain histograms or sketches. (§9)

**M7.** B — "The compiler," an inherited vernacular echo of early C-compiler terminology, tracing to the founders' Oracle background. (§3, §9)

### Hard

**H1.** C — The lending customer's machine isn't controlled by the borrowing query and could be reclaimed at any moment, so intermediate state there isn't safe to persist locally; it's written back to S3 as if it were a regular table instead. (§7)

**H2.** B — Snowflake infers types at ingestion, since it controls its own proprietary storage format and sees data as it's loaded; Dremel and Photon must infer types at runtime because they query pre-existing files on object storage that they never ingested and have no schema information for ahead of time. (§8)

**H3.** B — Reusing the same expression-evaluation codebase guarantees consistent semantics between how an expression is actually evaluated on real data at runtime and how the optimizer reasons abstractly about whether a given value range (zone map) could possibly satisfy it — avoiding two separate, potentially drifting implementations of the same logic. (§9)

**H4.** B — Databricks argued Snowflake's fast, reproducible numbers relied on data that had already been ingested into Snowflake's proprietary format and already undergone background micro-partition reclustering — real preparation time that, per official TPC rules, should count toward the total reported time but wasn't reflected in Snowflake's framing. (§10)

**H5.** B — Snowflake queries typically run fast on comparatively few machines (unlike classic Hadoop-era jobs running for an hour across thousands of cheap machines), which keeps the odds of hitting any node failure during a given query's short lifetime relatively low. (§6)

### Very Hard

**V1.** B — The pushed-down aggregation operator stays dormant until a runtime trigger observes that the data volume flowing through it exceeds what the cost model anticipated, at which point it's enabled adaptively — mirroring the semester's broader adaptive-optimization theme. (§9)

**V2.** B — Snowflake's contract with FoundationDB included an escrow/source-access clause specifically triggered by an acquisition event, granting Snowflake access to the source code when Apple acquired FoundationDB in 2015. As of the lecture, Snowflake engineers cannot commit code directly to the upstream (now open-sourced) FoundationDB repository for legal reasons — they hand patches to Apple employees internally to commit on their behalf. (§12)
