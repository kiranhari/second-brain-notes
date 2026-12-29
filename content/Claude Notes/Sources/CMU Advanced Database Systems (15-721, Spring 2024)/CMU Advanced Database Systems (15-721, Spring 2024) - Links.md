---
title: "CMU Advanced Database Systems (15-721, Spring 2024) - Links"
tags: [links, database-systems]
---

# CMU Advanced Database Systems (15-721, Spring 2024) — Links

Every external link used across this course's unit notes, by lecture. De-duplicated; only links that already appear, verified, in a unit note belong here.

## Lecture 0 — Course Overview and Logistics
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, schedule, and readings.
- [Lecture 00 Slides (PDF)](https://15721.courses.cs.cmu.edu/spring2024/slides/00-introduction.pdf) — logistics slide deck.

## Lecture 1 — Modern OLAP Database Systems
- [AWS Storage Blog — How to optimize querying your data in Amazon S3](https://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/) — AWS's own confirmation that S3 Select closed to new customers in July 2024; used to flag that the lecture's S3 Select example is now a deprecated feature.
- [I Programmer — AWS Discontinues Services (Aug 2024)](https://www.i-programmer.info/news/141-cloud-computing/17406-aws-discontinues-services.html) — independent reporting on the undisclosed S3 Select deprecation wave.
- [Lakehouse vs data warehouse: the honest 2026 state](https://www.datawarehouseinfo.com/architecture/lakehouse-vs-warehouse/) — critical read noting the foundational Lakehouse paper is vendor-authored (Databricks).
- [Analyzing and Comparing Lakehouse Storage Systems (CMU 15-721 Spring 2024 paper)](https://15721.courses.cs.cmu.edu/spring2024/papers/18-databricks/p92-jain.pdf) — independent benchmark showing Hudi is ~10x slower than Delta/Iceberg for bulk loads.
- [Data Lake or Lakehouse? open table formats vs the warehouse](https://ardura.consulting/blog/data-lake-or-lakehouse-open-table-formats/) — practitioner skepticism on when adopting a Lakehouse is actually worth it.
- [CMU 15-721 Fall 2024 — Lecture 16: Snowflake (slides, PDF)](https://www.cs.cmu.edu/~15721-f24/slides/16-Snowflake.pdf) — this course's own deeper dive into Snowflake's shared-disk tradeoffs in business (CapEx/OpEx) terms.

## Lecture 2 — Data Formats and Encoding, Part 1
- [The FastLanes File Format (VLDB 2025, Afroozeh et al.)](https://www.vldb.org/pvldb/vol18/p4629-afroozeh.pdf) — the direct successor research this lecture previews for Lecture 3, with concrete decode/random-access benchmark numbers against Parquet.
- [Have your cake and decompress it too — Vortex blog on the BtrBlocks compressor](https://vortex.dev/blog/btrblocks-compressor) — modern lightweight-encoding-chaining results directly validating this lecture's anti-block-compression argument.
- [Lance: Efficient Random Access in Columnar Storage through Adaptive Structural Encodings (arXiv 2504.15247)](https://arxiv.org/pdf/2504.15247) — random-access benchmarking against tuned and default Parquet, and the Lance design's departure from the row-group unit this lecture covers.
- [Is Parquet becoming the bottleneck? Why new storage formats are emerging in 2025 (Databend engineering blog)](https://www.databend.com/blog/category-engineering/2025-09-15-storage-format) — community framing of which workloads have outgrown Parquet/ORC's original design assumptions.
- [Parquet, Lance, Vortex, Nimble, BtrBlocks, and the New Physics of Columnar Storage (Alex Merced / Dremio Lakehouse substack)](https://amdatalakehouse.substack.com/p/the-file-format-renaissance-parquet) — community discussion of polyglot table-format support for multiple underlying file formats.

## Lecture 4 — Query Execution and Processing, Part 1
- [Push vs. Pull-Based Loop Fusion in Query Engines (arXiv:1610.09166)](https://arxiv.org/pdf/1610.09166v1.pdf) — community-research counterpoint: a controlled comparison finding push and pull have similar performance, challenging the "push always wins" framing.
- [Everything You Always Wanted to Know About Compiled and Vectorized Queries But Were Afraid to Ask (VLDB 2018)](https://www.cs.cmu.edu/~15721-f24/papers/Compiled_vs_Vectorized_QP.pdf) — shows vectorization vs. compilation performance is workload-dependent, not a strict ranking.
- [Why DuckDB — duckdb.org](https://duckdb.org/why_duckdb.html) — confirms DuckDB's vectorized engine is directly inspired by the MonetDB/X100 paper this lecture is built around; gives DuckDB's default vector size (2048).
- [Incremental Fusion: Unifying Compiled and Vectorized Query Execution (TUM, 2024)](https://cs.cit.tum.de/fileadmin/w00cfj/dis/papers/inkfuse.pdf) — a current research direction hybridizing vectorization and compilation, extending this lecture's JIT-cost framing.
- [Relaxed Operator Fusion for In-Memory Databases (VLDB 2018)](https://www.cs.cmu.edu/~prashanm/papers/2017-vldb-rof.pdf) — the instructor's own group's research on combining vectorization and compilation, referenced generally in the lecture's selection-vector discussion.
- [Vectorization vs. Compilation in Query Execution (DaMoN 2011)](https://cse.hkust.edu.hk/damon2011/proceedings/p5-sompolski.pdf) — earlier Vectorwise-lineage paper directly comparing the two models introduced in this lecture.

## Lecture 3 — Data Formats and Encoding, Part 2
- [Roaring bitmaps: what they are and how they work](https://vikramoberoi.com/a-primer-on-roaring-bitmaps-what-they-are-and-how-they-work/) — practitioner primer confirming the chunking/density-threshold mechanism the lecture describes.
- [Roaring Bitmaps — project site](http://roaringbitmap.org/) — Daniel Lemire's own project page, used to confirm roaring bitmaps' real-world adoption breadth.
- [FeatureBase (Pilosa) — GitHub](https://github.com/FeatureBaseDB/featurebase) — the open-source system the lecture names as storing data via bit-slicing/roaring bitmaps.
- [Random access string compression with FSST and Rust](https://spiraldb.com/blog/compressing-strings-with-fsst) — implementer's writeup with FSST performance numbers, limitations, and adoption context.
- [FSST: Fast Random Access String Compression (VLDB 2020 paper, PDF)](https://www.vldb.org/pvldb/vol13/p2649-boncz.pdf) — the primary source for FSST, cited by name in the lecture.
- [Rust implementation of the FastLanes compression library — GitHub](https://github.com/spiraldb/fastlanes) — evidence of post-lecture real-world FastLanes adoption and its binary-compatibility caveat.
- [The FastLanes Compression Layout: Decoding >100B Integers per Second (VLDB 2023 paper, PDF)](https://www.vldb.org/pvldb/vol16/p2132-afroozeh.pdf) — the primary FastLanes paper referenced throughout the note's §6.

<!-- Subsequent lectures: append a new "## Lecture N — Title" section below this line. Read this file first, then append — do not overwrite existing sections. -->

## Lecture 5 — Query Execution and Processing, Part 2
- [Velox project site](https://velox-lib.io/) — current adopter list and project status under the LF AI & Data Foundation, well beyond the Velox paper's original 2022 snapshot.
- [Velox on GitHub (facebookincubator/velox)](https://github.com/facebookincubator/velox) — source repository, confirms the composable, embeddable scope described in the lecture.
- [Apache Arrow Columnar Format spec — Variable-size Binary View Layout](https://arrow.apache.org/docs/format/Columnar.html#variable-size-binary-view-layout) — confirms the exact German/Umbra-style StringView byte layout and corrects the lecture's stated 16-byte inline payload to the actual 12-byte cap.
- [Apache DataFusion project site](https://datafusion.apache.org/) — current adopters and governance status, relevant to the lecture's speculation about DataFusion's relationship to core Arrow.

## Lecture 6 — Vectorized Query Execution Using SIMD
- [On the dangers of Intel's frequency scaling — Cloudflare Blog (2017)](https://blog.cloudflare.com/on-the-dangers-of-intels-frequency-scaling/) — a real production incident corroborating the lecture's AVX-512 downclocking warning.
- [Intel Officially Kills AVX-512 Support For Alder Lake — Tom's Hardware (2022)](https://www.tomshardware.com/news/intel-kills-avx-512-support-for-alder-lake) — shows the lecture's "fuse it off on consumer CPUs" story evolved into outright hardware removal on later Intel consumer chips.

## Lecture 8 — Query Scheduling and Coordination
- [DuckDB: What Actually Happens Under the Hood — Vectorized Execution, Push-Based Pipelines, and Morsel-Driven Parallelism](https://dev.to/syed_anzar/duckdb-what-actually-happens-under-the-hood-vectorized-execution-push-based-pipelines-and-4fi4) — confirms DuckDB's real morsel/row-group size (122,880 rows), a different concrete number than the lecture's cited 100,000-tuple HyPer figure.
- [Redesigning DuckDB's Sort, Again — duckdb.org](https://duckdb.org/2025/09/24/sorting-again.html) — DuckDB's own engineering writeup confirming the 122,880-row morsel/row-group size and its thread-count-scaling implications.
- [Intra-Query Parallelism · Issue #11 · duckdb/duckdb](https://github.com/duckdb/duckdb/issues/11) — DuckDB's own 2018 design discussion independently proposing a short-running vs. long-running task queue split, a close parallel to Umbra's later priority-decay fix for the same starvation problem.
- [Wagner, Kohn, Neumann — Self-Tuning Query Scheduling for Analytical Workloads (SIGMOD 2021, PDF)](https://db.cs.tum.edu/~kohn/papers/query-scheduling-sigmod21.pdf) — the primary Umbra scheduler paper, with the specific ">10x tail-latency improvement" benchmark claim not spelled out numerically in the lecture itself.

## Lecture 9 — Parallel Hash Join Algorithms
- [rurban/smhasher — GitHub (hash function quality/speed benchmark suite)](https://github.com/rurban/smhasher) — the exact benchmark project the lecture names; checked directly, it flags most MurmurHash variants with documented quality problems while ranking xxHash's newer variants as quality-clean, a more mixed picture than the lecture's casual "Murmur and xxHash both rank well" framing.
- [QuestDB — Building a faster hash table for high-performance SQL joins](https://questdb.com/blog/building-faster-hash-table-high-performance-sql-joins/) — the real blog post behind the lecture's QuestDB Robin Hood hashing anecdote; as checked, it documents the custom FastMap table and a Robin Hood hashing *experiment* prompted by Reddit feedback, but does not itself confirm the "tried it, reversed it in January" outcome the lecture describes.
- [ClickHouse — Hash tables in ClickHouse and zero-cost abstractions](https://clickhouse.com/blog/hash-tables-in-clickhouse-and-zero-cost-abstractions) — confirms ClickHouse's four-length-bucket string hash table design and gives concrete cache-miss numbers supporting the lecture's "open addressing beats chaining" claim, though it does not itself contain the multi-scheme (Robin Hood/Hopscotch/cuckoo/F14/Swiss table) comparison chart the lecture shows.

## Lecture 7 — JIT Query Compilation and Code Generation
- [Tidy Tuples and Flying Start: fast compilation and fast execution of relational queries in Umbra (VLDB Journal 2021)](https://link.springer.com/article/10.1007/s00778-020-00643-4) — shows the "fast compile OR fast execution" dichotomy the lecture's adaptive-execution discussion assumes was itself being closed by 2021.
- [FastCompose: Eliminating compilation cold starts in query execution with composition (Amazon Science, VLDB 2026)](https://www.amazon.science/publications/fastcompose-eliminating-compilation-cold-starts-in-query-execution-with-composition) — a present-day descendant of Redshift's global compiled-code cache, attacking the cold-start gap the lecture's 99.95%-hit-rate figure leaves open.
- [Photon: a fast, low-cost query engine for the lakehouse (Databricks product page)](https://www.databricks.com/product/photon/) — confirms a major present-day lakehouse engine chose vectorized C++ over deeper LLVM-JIT compilation, echoing the lecture's debuggability/maintainability tradeoff.
- [Photon on Databricks — official docs](https://docs.databricks.com/aws/en/compute/photon) — technical detail on how Photon replaces JVM whole-stage codegen at the execution layer without requiring query rewrites.

## Lecture 12 — Database Networking Protocols
- [Apache Arrow Flight SQL overview](https://arrow.apache.org/docs/format/FlightSql.html) — the gRPC-based wire protocol most real ADBC drivers actually speak underneath, never named directly in the lecture's transcript but directly relevant to its ADBC discussion.
- [Apache Arrow ADBC project documentation — driver status](https://arrow.apache.org/adbc/current/driver/status.html) — shows ADBC driver coverage is real but still concentrated in cloud analytical warehouses (Snowflake, BigQuery, DuckDB) rather than mainstream OLTP systems like production MySQL/Postgres.
- [ClickHouse io_uring GitHub discussion](https://github.com/ClickHouse/ClickHouse/issues/40820) — the public PR/issue thread the lecture's own io_uring case study (the "big win" → "engineering nightmare" → "magic pill" → "couldn't find cases where it's faster" sequence) is drawn from.
- [eBPF.io — What is eBPF?](https://ebpf.io/what-is-ebpf/) — general eBPF background confirming the lecture's framing of eBPF's database-specific use (not just general networking/observability) as still a narrow, actively-researched niche rather than mainstream production practice.

## Lecture 10 — Multi-Way Join Algorithms and Worst-Case Optimal Joins
- [Ngo, Porat, Ré, Rudra — Worst-case Optimal Join Algorithms (Journal of the ACM 65(3), 2018; originally PODS 2012)](https://dl.acm.org/doi/10.1145/3180143) / [arXiv:1203.1952](https://arxiv.org/abs/1203.1952) — the primary theoretical result (building on the 2008 AGM bound) underlying "worst-case optimal," which the lecture discusses secondhand without naming precisely.
- [Veldhuizen — Leapfrog Triejoin: A Simple, Worst-Case Optimal Join Algorithm (arXiv:1210.0481)](https://arxiv.org/abs/1210.0481) — the actual LogicBlox paper the lecture's §3-5 describes without naming the author; shows Leapfrog Triejoin dominates NPRR on finer-grained instance classes, a nuance the lecture omits.
- [Have worst case optimal join algorithms made a practical impact? — Hacker News discussion](https://news.ycombinator.com/item?id=45112012) — practitioner debate confirming the lecture's own §11 finding that WCOJ benefit depends heavily on knowing the right attribute ordering, which most production databases don't track well.
- [On Practical Considerations for the Adoption of Worst-Case Optimal Joins in RDBMSs (IJACSA, 2026)](https://thesai.org/Downloads/Volume17No7/Paper_82-On_Practical_Considerations_for_the_Adoption_of_Worst_Case.pdf) — academic survey independently confirming WCOJs underperform binary joins on standard acyclic benchmarks (TPC-H, Join Order Benchmark), matching the lecture's own §11 result.
- [ten Wolde, Singh, Szárnyas, Boncz — DuckPGQ: Bringing SQL/PGQ to DuckDB (VLDB 2023)](https://ir.cwi.nl/pub/33317/33317.pdf) — the CWI paper behind the lecture's §12-13 DuckDB/SQL-PGQ/factorization discussion and the Neo4j benchmark comparison.
- [Groß, Boncz — Adaptive Factorization Using Linear-Chained Hash Tables (CIDR 2025)](https://vldb.org/cidrdb/papers/2025/p21-gro.pdf) — shows the lecture's "nobody does this" framing of factorization (§12) was already being actively closed by the same CWI group shortly after this lecture was recorded.

## Lecture 11 — User-Defined Function Optimizations
- [Froid: Optimization of Imperative Programs in a Relational Database (arXiv PDF)](https://arxiv.org/pdf/1712.00498v2) — the primary Froid paper, the lecture's assigned reading for the whole inlining section.
- [Optimizing imperative functions in relational databases with Froid — Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/optimizing-imperative-functions-in-relational-databases-with-froid/) — Microsoft's own accessible writeup, with the 86-of-93-UDFs real-workload result.
- [Dear User-Defined Functions, Inlining isn't working out so great for us — DuckDB engineering blog](https://duckdb.org/library/dear-udfs/) — independently confirms, with a concrete number (up to 93.4x), the lecture's claim that batching outperforms inlining on complex UDFs because it avoids the decorrelation bottleneck.
- [Arch et al., "UDF Outlining" (PRISM) — ACM SIGMOD Record, 2026 (PDF)](https://db.cs.cmu.edu/papers/2026/arch-sigmodrec2026.pdf) — a 2026 follow-up from the same CMU research line proposing UDF "outlining" as a further improvement beyond both inlining and batching.
- [User-defined scalar functions suck — Brent Ozar](https://www.brentozar.com/archive/2019/05/user-defined-scalar-functions-suck-even-when-they-dont-access-data/) — independent practitioner benchmark showing a scalar UDF forces an entire SQL Server query plan single-threaded, even when the function body does almost nothing.
- [Table Valued functions Vs Scalar Valued Functions — SQLServerCentral forum](https://www.sqlservercentral.com/forums/topic/table-valued-functions-vs-scalar-valued-functions) — discusses and links Adam Machanic's original 2006 "scalar functions are evil" blog post the lecture references only generically.
- [FLATERAL: Nested LATERAL joins for DuckDB — CMU 15-721 Spring 2023 project](https://15721.courses.cs.cmu.edu/spring2023/files/final/flateral.pdf) — the actual CMU student project slides for the DuckDB decorrelation contribution the lecture credits.

## Lecture 15 — Query Optimizer Implementation 3
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [Plan Stitch: Harnessing the Best of Many Plans — PVLDB Vol. 11 (VLDB 2018, PDF)](https://vldb.org/pvldb/vol11/p1123-ding.pdf) — the actual paper behind the lecture's "plan stitching" technique; used to correct the lecture's verbal "SIGMOD" attribution to its real venue (VLDB 2018) and to cite its real benchmark result (up to two orders of magnitude cost reduction vs. simple reversion).
- [Brent Ozar — Research Paper Week: Plan Stitch: Harnessing the Best of Many Plans](https://www.brentozar.com/archive/2019/08/research-paper-week-plan-stitch-harnessing-the-best-of-many-plans/) — independent practitioner confirmation that Plan Stitch was implemented as an external C# component on top of SQL Server, not an engine modification, corroborating the lecture's own skepticism that it runs in production as described.
- [postgrespro/aqo — Adaptive Query Optimization for PostgreSQL (GitHub)](https://github.com/postgrespro/aqo) — a real, actively maintained community patch-plus-extension adding AQO to PostgreSQL, nuancing the lecture's claim that "Postgres simply can't do this."
- [Microsoft — Enhancing query performance with Adaptive Query Processing in SQL Server 2017](https://www.microsoft.com/en-us/sql-server/blog/2017/09/28/enhancing-query-performance-with-adaptive-query-processing-in-sql-server-2017/) — documents SQL Server's actual shipped AQO feature family (batch-mode adaptive joins, memory grant feedback, interleaved execution), distinct from and narrower than Plan Stitch.
- [Microsoft Learn — Intelligent Query Processing (SQL Server)](https://learn.microsoft.com/en-us/sql/relational-databases/performance/intelligent-query-processing?view=sql-server-ver17) — current (SQL Server 2025) documentation of the IQP feature family, including Parameter Sensitive Plan optimization and Optional Parameter Plan Optimization, conceptually close to this lecture's parametric-optimization idea.
- [LEO — DB2's LEarning Optimizer (Stillger, Lohman, Markl, Raman — original paper, PDF)](https://scispace.com/pdf/leo-db2-s-learning-optimizer-3a4f16wxks.pdf) — the original paper behind IBM DB2's LEO, used to confirm its four-component feedback-loop architecture and its early-2000s production timeline.

## Lecture 14 — Query Optimizer Implementation 2
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [GPORCA Limitations — Broadcom TechDocs](https://techdocs.broadcom.com/us/en/vmware-tanzu-data-solutions/greenplum/greenplum-database/7-1/greenplum-database/query-piv-opt-limitations.html) — real-world operational limitations of Orca/GPORCA (silent dual-planner fallback, root-partition-statistics dependency, higher planning overhead on short queries) that nuance the lecture's otherwise positive framing of Orca's architecture.
- [PostgreSQL Docs — Genetic Query Optimization (GEQO) in PostgreSQL](https://www.postgresql.org/docs/current/geqo-pg-intro.html) — confirms and extends the lecture's GEQO description (TSP encoding, steady-state genetic algorithm, edge recombination crossover, disabled mutation).
- [PostgreSQL Docs — Query Planning GUCs (geqo_threshold)](https://www.postgresql.org/docs/current/runtime-config-query.html) — confirms `geqo_threshold` default is exactly 12 FROM-items, matching the lecture's stated join-count cutoff for when GEQO engages.

## Lecture 17 — Google BigQuery and Dremel
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [Dremel: A Decade of Interactive SQL Analysis at Web Scale (Google Research)](https://research.google/pubs/dremel-a-decade-of-interactive-sql-analysis-at-web-scale/) — the paper actually assigned for this lecture (not the original 2010 Dremel paper), covering the in-memory shuffle service and adaptive query optimization this lecture's "chapter in full" is built from.
- [BigQuery Architecture: Storage, Compute and Execution — Panoply](https://panoply.io/data-warehouse-guide/bigquery-architecture/) — confirms current architecture terminology the lecture doesn't name (the Jupiter network layer) and the serving tree's current documented status, plus cost/performance caveats (e.g., `LIMIT` not reducing scan cost) not covered in the lecture.
- [BigQuery Editions Query Pricing — r/bigquery](https://www.reddit.com/r/bigquery/comments/12ly0i7/bigquery_editions_query_pricing/) — practitioner confirmation that on-demand (bytes-scanned) and slot-based (Editions) pricing don't map 1:1, a direct real-world consequence of this lecture's "no statistics up front" framing.

## Lecture 13 — Query Optimizer Implementation 1
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture (did not respond when checked in this session).
- [Apache Calcite `VolcanoPlanner` Javadoc](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/VolcanoPlanner.html) — Calcite's own documentation of its dynamic-programming planner, used to check the lecture's uncertain claim about whether Calcite does stratified or unified search.
- [Apache Calcite `org.apache.calcite.plan.volcano` package overview](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/package-summary.html) — documents Calcite's `RelSet`/`RelSubset` equivalence-class structures, showing real overlap between Volcano- and Cascades-style vocabulary in one implementation.
- [Optimizing SQL (and DataFrames) in DataFusion, Part 1 — Query Optimization Overview](https://datafusion.apache.org/blog/2025/06/15/optimizing-sql-dataframes-part-one/) — confirms DataFusion (the engine behind this course's own OPD project) uses a simpler rule-pass architecture, not a Cascades/Volcano-style memoized unified search.
- [Optimizing SQL (and DataFrames) in DataFusion, Part 2 — Optimizers in Apache DataFusion](https://datafusion.staged.apache.org/blog/2025/06/15/optimizing-sql-dataframes-part-two/) — further detail on DataFusion's rule-based (not memoized-search) optimizer design.
- [CockroachDB's Query Optimizer — Rebecca Taft, UW CSEP590D talk slides](https://courses.cs.washington.edu/courses/csep590d/22sp/lectures/UW%20Talk%202022%20CockroachDB's%20Optimizer.pdf) — independently corroborates the lecture's brief CockroachDB mention, including its heuristic-to-cost-based evolution and its Optgen DSL for 200+ transformation rules.

## Lecture 19 — Snowflake Data Warehouse Internals
- [Snowflake — An Open Source Catalog for Apache Iceberg (Polaris Catalog announcement, June 2024)](https://www.snowflake.com/en/blog/introducing-polaris-catalog/) — confirms Snowflake open-sourced its Iceberg REST catalog just months after this lecture was filmed, directly updating the lecture's "retrofitted openness" framing of external tables/Iceberg support.
- [Snowflake — Govern an Open Lakehouse with Snowflake Open Catalog (GA announcement, Oct 2024)](https://www.snowflake.com/en/blog/govern-open-lakehouse-snowflake-open-catalog/) — confirms the managed Polaris Catalog service (Snowflake Open Catalog) reaching general availability later in 2024.
- [The Register / Blocks & Files — Snowflake rebuts Databricks' performance comparison as lacking integrity (Nov 15, 2021)](https://www.blocksandfiles.com/data-management/2021/11/15/snowflake-rebuts-databricks-snowflake-performance-comparison-as-lacking-integrity/1602465) — independent contemporaneous reporting on the TPC-DS benchmark feud the lecture describes in §10, corroborating the sequence of claims and rebuttals.
- [Databricks — Snowflake Claims Similar Price/Performance to Databricks, But Not So Fast (Nov 15, 2021)](https://www.databricks.com/blog/2021/11/15/snowflake-claims-similar-price-performance-to-databricks-but-not-so-fast.html) — Databricks's own counter-rebuttal, including the specific allegation (not mentioned in the lecture) that Snowflake's public pre-baked TPC-DS dataset was recreated two days after Databricks's initial benchmark announcement.
- [ChistaDATA — Why is Snowflake so Expensive?](https://chistadata.com/why-is-snowflake-so-expensive/) — independent practitioner cost-structure analysis of Snowflake's compute pricing markup over raw cloud costs, surfacing a commercial/cost dimension this architecture-focused lecture doesn't address at all.

## Lecture 18 — Databricks Photon and Spark SQL
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [Photon: A Fast Query Engine for Lakehouse Systems (Databricks, SIGMOD 2022, PDF)](https://www.databricks.com/wp-content/uploads/2022/07/Photon-A-Fast-Query-Engine-for-Lakehouse-Systems.pdf) — the paper actually assigned for this lecture; the primary source for the whole note's §8-20.
- [Databricks SQL Accelerates Customer Workloads by 5x in Just Three Years (June 2025)](https://www.databricks.com/blog/databricks-sql-accelerates-customer-workloads-5x-just-three-years) — confirms Photon Vectorized Shuffle (1.5x higher shuffle throughput) and Predictive Query Execution, concrete post-filming engine developments this lecture couldn't cover.
- [2025 in Review: Databricks SQL, faster for every workload](https://www.databricks.com/blog/2025-review-databricks-sql-faster-every-workload) — further post-filming performance detail (spatial query optimizations via R-tree indexing, ~40% average 2025 production-workload gains), a current-day instance of the lecture's own telemetry-driven-optimization framing (§14).
- [Databricks on AWS — Photon documentation (current)](https://docs.databricks.com/aws/en/compute/photon) — current official Photon positioning, including default-on status on some compute tiers, contrasting with the "pay ~20% more, opt in" framing described in this 2024 lecture.
- [Apache DataFusion Comet release blog](https://datafusion.apache.org/blog/) — confirms Apache Comet's maturity trajectory (97%+ Spark SQL test-suite pass rate, native Iceberg read/write support, ~1.9-2x+ TPC-H speedups) since this lecture's "two months old" framing of the project (§21).

## Lecture 21 — Yellowbrick Data Warehouse System
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [Yellowbrick Data — Crunchbase profile (K1 Investment Management acquisition, 2024)](https://www.crunchbase.com/organization/yellowbrick-data) — confirms a 2024 ownership change this 2024-filmed lecture has no visibility into, relevant context for evaluating the company today.
- [DuckDuckGo search: DPDK vs eBPF 2025 database kernel bypass](https://html.duckduckgo.com/html/?q=DPDK+vs+ebpf+2025+database+kernel+bypass) — community context on the kernel-bypass tradeoff behind Pavlo's closing recommendation to favor eBPF over DPDK today.
- [DuckDuckGo search: transparent huge pages database recommendation 2025](https://html.duckduckgo.com/html/?q=transparent+huge+pages+database+recommendation+2025) — confirms the "always disable THP for databases" consensus still holds industry-wide, with improved-but-not-eliminated stalling behavior on recent Linux kernels.
- [DuckDuckGo search: rendezvous hashing production use 2024](https://html.duckduckgo.com/html/?q=rendezvous+hashing+production+use+2024) — confirms Rendezvous hashing's continued real-world relevance (e.g., Envoy proxy load balancing) beyond the systems (Druid, Ignite) the lecture names.

## Lecture 20 — DuckDB Embedded Database System
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [DuckDB official site and news/blog](https://duckdb.org/news/) — confirms continued development of the push-based execution model, extension ecosystem, and storage/compression schemes (including the ALP floating-point scheme named in the lecture) since filming.
- [DuckDB GitHub repository](https://github.com/duckdb/duckdb) — primary source for the project's ongoing engineering activity, used to check whether the 2021 pull-to-push execution migration Pavlo describes is still documented as the current architecture.
- [MotherDuck blog/announcements](https://motherduck.com/blog/) — current-day confirmation and expansion of the hybrid local/cloud execution model this lecture describes at its earlier (2024) stage, including continued product development on the remote-compute cost model.

## Lecture 22 — Amazon Redshift Data Warehouse System
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) — course homepage, slides, and notes for this lecture.
- [AWS CLI reference — modify-aqua-configuration](https://docs.aws.amazon.com/cli/latest/reference/redshift/modify-aqua-configuration.html) — AWS's own current documentation confirming AQUA is retired and the console/API no longer actually change its configuration, independently corroborating the lecture's account of its unannounced ~2022 removal.
- [Where did Redshift AQUA go? — repost.aws community thread, 2022](https://repost.aws/questions/QUo-xUw4fvQQ2TmdpQxUWUPA/where-did-redshift-aqua-go) — a contemporaneous 2022 user independently noticing the "AQUA enabled" flag disappearing from the console, matching the lecture's own account closely.
- [Amazon Redshift RA3 — AWS product page](https://aws.amazon.com/redshift/features/ra3/) — current official documentation of the managed-storage node type whose generic mechanics (local SSD hot tier + S3 cold tier, built on Nitro) this lecture describes without naming "RA3" specifically.
- [Amazon Redshift DC2 migration approach with a customer case study — AWS Big Data Blog](https://aws.amazon.com/blogs/big-data/amazon-redshift-dc2-migration-approach-with-a-customer-case-study/) — confirms the 2025 deprecation of the older DC2 node type and the introduction of the newer Graviton-based RG node type, developments after this 2024 lecture's filming.
- [How a silent Redshift Serverless pricing change spiked our costs — Medium, 2025](https://medium.com/@woody1193/how-a-silent-redshift-serverless-pricing-change-spiked-our-costs-and-what-we-did-about-it-bad9881df6ef) — independent practitioner account of Redshift Serverless billing surprises, a real-world counterpoint to the "pay nothing while idle" framing this lecture's §4 discussion of Serverless takes at face value.
- [Redshift vs Athena: Costs, Speed and How to Choose — OWOX](https://www.owox.com/blog/articles/redshift-vs-athena-analytics) — current vendor-comparison piece echoing this lecture's own closing thesis that the real decision for most teams is now pricing-model/ecosystem fit rather than raw execution-engine capability.
- [Amazon Redshift query-performance documentation (result caching, WLM)](https://docs.aws.amazon.com/redshift/latest/dg/c-query-performance.html) — primary AWS source for result caching and Workload Management (WLM), real documented Redshift features this lecture's transcript ran out of time to cover.
