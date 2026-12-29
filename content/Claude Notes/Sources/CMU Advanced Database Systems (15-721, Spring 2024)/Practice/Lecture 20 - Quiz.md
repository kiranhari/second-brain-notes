## Lecture 20 — Quiz
See [[Lecture 20 - DuckDB Embedded Database System]]. Answers: [[Lecture 20 - Quiz - Answers]]

### Medium

**M1.** What is the defining architectural property of an "embedded" (in-process) database system, per the lecture?
A. It always runs as a background daemon that clients connect to over a network socket
B. It has no `main()` of its own and runs only when a host application process invokes it, within that host's own address space
C. It can only run on single-core hardware
D. It must be written in the same language as its host application

**M2.** What marketing pitch does the lecture say DuckDB uses to describe itself?
A. "The Spark of single-node computing"
B. "The Hadoop of analytics"
C. "The Postgres of embedded systems"
D. "The SQLite of analytics"

**M3.** What was MonetDBLite, and why did it fail to become what DuckDB is today?
A. It was DuckDB's original name before a rebrand for trademark reasons
B. It was a cloud-only version of MonetDB that CWI discontinued for cost reasons
C. It was an attempt to embed MonetDB for R/pandas users, but MonetDB's ~15-20 years of legacy code was too heavy to strip down into a lightweight embeddable package
D. It was a competing embedded database built by a different research group that lost market share to DuckDB

**M4.** Why did DuckDB switch from a pool-based (pull/Volcano) execution model to a push-based model?
A. Pull-based execution made it hard to support parallelism per new operator and couldn't cleanly pause a pipeline blocked on remote I/O
B. Pull-based execution was found to produce incorrect query results under concurrent writes
C. Push-based execution was required to support SQL window functions
D. Push-based execution was mandated by the Postgres grammar DuckDB's parser is based on

**M5.** What are DuckDB's four in-memory intermediate vector types?
A. Flat, constant, dictionary, sequence
B. Row, column, hybrid, compressed
C. Dense, sparse, bitmap, run-length
D. Local, remote, cached, spilled

**M6.** What is MotherDuck, per the lecture?
A. A horizontally-scaled, distributed rewrite of DuckDB competing directly with Snowflake
B. The official name for DuckDB's extension-loading subsystem
C. A benchmark suite used to compare DuckDB against other OLAP engines
D. A remote-compute option where a local DuckDB instance can ship query fragments to a cloud-hosted DuckDB instance based on a data-transfer-cost comparison

**M7.** What does DuckDB rely on for its SQL dialect's parsing foundation?
A. A fully custom grammar written from scratch with no external influence
B. The ANSI SQL-92 standard grammar verbatim
C. The Postgres grammar file, extended with DuckDB-specific syntax sugar
D. MySQL's grammar, due to licensing compatibility

### Hard

**H1.** Why does the lecture say morsel-driven parallelism still matters for a system "intended to be embedded, maybe on a pizza box"?
A. Pizza-box servers are historically single-core and morsels compensate via better I/O scheduling
B. Morsels are required specifically to support remote HTTP reads, unrelated to core count
C. Modern single rack-unit servers often have many cores per socket, so even one embedded node benefits substantially from multi-core parallel execution
D. Pizza-box hardware cannot run multi-threaded applications at all without morsel scheduling

**H2.** The lecture describes DuckDB's "unified vector format." What specific problem does it solve?
A. It prevents a combinatorial explosion of compiled primitives needed for every combination of vector type and data type, by normalizing three vector types into one shared representation
B. It allows DuckDB to support distributed shuffle joins
C. It eliminates the need for any compression on disk
D. It is required to make Arrow interop possible at all

**H3.** According to the lecture, how does DuckDB's dplyr/Ibis integration actually work under the hood?
A. It transpiles the DataFrame API calls into a SQL string, then parses that SQL normally
B. It constructs DuckDB's internal logical plan representation directly, as if it had been parsed from SQL, then hands it to the optimizer
C. It bypasses DuckDB's optimizer entirely and executes a hand-written physical plan
D. It requires the user to manually translate DataFrame operations into SQL before calling DuckDB

**H4.** What specific cost model does the lecture say MotherDuck uses to decide whether to ship data to the cloud or pull it down locally?
A. A full cost-based optimizer weighing CPU cycles, I/O, and network cost jointly
B. A fixed rule that always ships the smaller table regardless of where it lives
C. A machine-learning model trained on historical query logs
D. A purely data-transfer-cost comparison, not computational complexity

**H5.** Why does the lecture say the push-based model makes MotherDuck's cross-boundary (local/remote) execution easier to implement, with no new scheduling machinery required?
A. Because MotherDuck runs entirely inside the same process as local DuckDB, eliminating any need for network transfer
B. Because the pull-based model was retained specifically for MotherDuck's remote operators
C. Because bridge operators do not participate in the centralized scheduler at all
D. Because push-based execution already separates control flow from data flow, so pausing a pipeline to await data in flight over the network needs no new mechanism

**H6.** What does the lecture say about jemalloc's role in high-performance database engines like DuckDB?
A. jemalloc's lightweight-latch, small-critical-section design scales well across many cores, making it close to a default choice for high-performance applications
B. jemalloc is only relevant for single-threaded embedded systems like eXtremeDB
C. jemalloc is rarely used in databases because it allocates too eagerly
D. jemalloc was specifically written for DuckDB and is not used elsewhere

### Very Hard

**VH1.** Suppose a team tries to make DuckDB itself (not MotherDuck) horizontally scale by adding worker-to-worker shuffle between multiple DuckDB processes. What core architectural premise from this lecture would this change most directly violate?
A. The unified vector format's three-type normalization
B. The requirement that all SQL dialects derive from the Postgres grammar
C. The jemalloc allocator's thread-local arena design
D. DuckDB's defining "shared-everything," single-address-space embedded design, which the lecture frames as fundamentally incompatible with becoming a distributed, disaggregated-storage system without "a major rewrite... against the ethos of the original design"

**VH2.** The lecture frames "fast columnar execution" and "distributed scale-out" as two independent design axes, with DuckDB maximizing the first while declining the second entirely. Under what condition would this unbundling argument most clearly fail to justify choosing DuckDB over a distributed warehouse?
A. When the actual working set and required throughput already and durably exceed what a single well-specified machine's cores/RAM can serve
B. When the workload is a one-off CSV analysis task
C. When the user is already comfortable writing Python/pandas code
D. When the data already lives in Parquet files in cloud storage

**VH3.** A system implements the exact same four in-memory vector types DuckDB uses, but compiles a fully separate primitive for every (vector type × data type) combination instead of unifying three of them into one shared representation. What would this system most directly suffer from, per the lecture's own framing?
A. A combinatorial blowup in compile time and in-memory code size as more data types and operators are added, without any correctness issue
B. An inability to support the constant vector type at all
C. A requirement to always fall back to the sequence vector type
D. Incorrect query results on dictionary-encoded columns

**VH4.** The lecture states DuckDB, HyPer, and Umbra are the only systems (among those covered this semester) that can unnest arbitrary correlated subqueries, including lateral joins. Given the lecture's own account of DuckDB's technical lineage, what is the most precise explanation for why this capability set overlaps across exactly these three systems?
A. Coincidence; the systems were developed with no knowledge of each other's internals
B. All three systems share the exact same underlying C++ codebase under different names
C. DuckDB explicitly reimplemented ideas published by the HyPer/Umbra ("German") team, and a CMU 15-721 student's contribution specifically added arbitrary subquery unnesting support to DuckDB afterward
D. Unnesting arbitrary correlated subqueries is a standard SQL-92 requirement that most other systems simply choose not to implement

**VH5.** A query optimizer with full, reliable statistics decides a join's physical execution strategy entirely up front. Contrast this with how MotherDuck's local/remote execution-location decision works, per the lecture. Under what condition does MotherDuck's transfer-cost-only approach most plausibly make a worse choice than a cost-aware approach would?
A. When both tables are stored in the DuckDB file format
B. When the side with less data to transfer nonetheless requires far more expensive downstream computation once moved, computation the transfer-cost-only model never accounts for
C. When the query uses only inner joins rather than outer joins
D. Never — transfer cost is always the dominant factor in any distributed or hybrid query

**VH6.** Pavlo attributes DuckDB's adoption success to three compounding factors: timing, problem selection, and technical inheritance from HyPer/Umbra. Which of the following, if it had been false, would most directly undercut the "technical inheritance" factor specifically — as opposed to the other two?
A. If no embedded-analytics niche had existed for DuckDB to fill
B. If HyPer and Umbra's techniques had never been published or otherwise made available for DuckDB's team to learn from and reimplement
C. If MotherDuck had never been founded as a separate company
D. If SQL had remained unfashionable among data scientists through the 2020s
