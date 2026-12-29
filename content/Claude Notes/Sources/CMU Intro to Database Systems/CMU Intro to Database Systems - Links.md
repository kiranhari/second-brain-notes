# CMU Intro to Database Systems — Links

Every external link used across all 25 lecture notes, organized by lecture.


## Lecture 1 — Relational Model & Algebra
- [#01 - Relational Model & Algebra — YouTube (CMU Database Group)](https://www.youtube.com/watch?v=7NPIENPr-zk&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=1) — the lecture itself, 1:14:50, instructor Andy Pavlo
- [CMU 15-445/645 course site (Fall 2025)](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes
- [15-445/645 Lecture 1 slides PDF](https://15445.courses.cs.cmu.edu/fall2025/slides/01-relationalmodel.pdf) — official Lecture 1 slides referenced in the video description
- [15-445/645 Lecture 1 notes PDF](https://15445.courses.cs.cmu.edu/fall2025/notes/01-relationalmodel.pdf) — official written notes for this lecture
- [15-445/645 Lecture 2 Modern SQL notes PDF (Fall 2025)](https://15445.courses.cs.cmu.edu/fall2025/notes/02-modernsql.pdf) — used to confirm relational algebra vs. SQL differences (bags vs. sets, recursive CTEs, Turing-completeness)
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/reference, linked in the video description
- [The Recursion Problem in Relational Algebra — dev.to](https://dev.to/maxclerkwell/the-recursion-problem-in-relational-algebra-24l2) — why relational algebra can't express recursive queries, and how SQL:1999's WITH RECURSIVE closed the gap
- [Beyond the Hype: A Realistic Guide to Choosing Between SQL and NoSQL Databases — dev.to](https://dev.to/talo_oyweka_d7847a162c1ad/beyond-the-hype-a-realistic-guide-to-choosing-between-sql-and-nosql-databases-3eif) — current (2026) consensus on relational/NoSQL convergence, used in the "what the source doesn't tell you" section
- [Grokipedia: Relational model](https://grokipedia.com/page/Relational_model) — background on Codd's 12 rules and SQL's partial deviation from strict relational theory (e.g., ORDER BY)

## Lecture 2 — Modern SQL

- [#02 - Modern SQL ✸ dbt Database Talk — YouTube](https://www.youtube.com/watch?v=O5gU9NQjCAs&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=2) — the primary source lecture video.
- [CMU 15-445/645 course site (Fall 2025)](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, homework.
- [dbt (data build tool)](https://www.getdbt.com/) — Drew Banin's product, covered in the guest talk segment.
- [SQLMesh vs dbt: what it fixes, and what it costs — Hikmah Technologies](https://hikmahtechnologies.com/blog/sqlmesh-vs-dbt/) — community criticism of dbt's templated-string/runtime-error model vs. SQLMesh's compile-time validation.
- [PostgreSQL docs — Appendix D. SQL Conformance](https://www.postgresql.org/docs/current/features.html) — vendor's own admission that no database fully conforms to the SQL standard.
- [Why does no database fully support ANSI/ISO SQL standards? — Stack Overflow](https://stackoverflow.com/questions/784900/why-does-no-database-fully-support-ansi-or-iso-sql-standards) — community explanation for SQL standard fragmentation (backward compatibility costs).
- [The Technology behind CedarDB](https://cedardb.com/docs/technology/) — technical detail on the Umbra-derived optimizer Pavlo name-drops for subquery unnesting.
- [The Fastest Database You've Never Heard Of — Amplify Partners](https://amplifypartners.com/blog-posts/the-fastest-database-youve-never-heard-of) — concrete benchmark (26+ min on Postgres vs. 1.3s on CedarDB) for a deeply nested query.

## Lecture 3 — Database Storage: Files, Pages, Tuples

- [#03 - Database Storage: Files, Pages, Tuples — YouTube](https://www.youtube.com/watch?v=PRLXdIMJhOg&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=3) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [CMU 15-445/645 Spring 2024 Lecture Notes — Database Storage Part II](https://15445.courses.cs.cmu.edu/spring2024/notes/04-storage2.pdf) — cited for slotted-page weaknesses (fragmentation, random I/O) and the log-structured/index-organized alternatives previewed for next lecture
- [boringsql.com — TOAST: Where PostgreSQL hides big values](https://boringsql.com/posts/postgresql-toast/) — detailed real-world mechanics of Postgres's overflow-value mechanism, used in "What the source doesn't tell you"
- [jusdb.com — pg_toast and PostgreSQL TOAST: SQL, LZ4, Bloat](https://www.jusdb.com/blog/postgresql-toast-storage-mechanism-guide) — TOAST storage strategies (PLAIN/EXTENDED/EXTERNAL/MAIN) and thresholds
- [regatta.dev — What 1.2 Billion Updates Do to PostgreSQL](https://regatta.dev/blog/1-2-billion-updates-postgresql) — third-party benchmark on slotted-page/TOAST bloat under sustained heavy updates, used as a community-perspective counterpoint
- [CMU — Data Page Layouts for Relational Databases (PAX paper)](http://www.cs.cmu.edu/~natassa/aapubs/journal/data-page-layouts.pdf) — CMU's own prior research on column-grouping within row-oriented pages, the conceptual bridge to the Lecture 6 column-store topic

## Lecture 4 — Memory Management & Buffer Pools
- [#04 - Memory Management & Buffer Pools (YouTube)](https://www.youtube.com/watch?v=8-2yv4z0VZc&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=4) — the lecture video itself
- [CMU 15-445/645 course site (Fall 2025)](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes
- [PostgreSQL Wiki — Multiple Buffer Pools](https://wiki.postgresql.org/wiki/Multiple_Buffer_Pools) — ARC's brief Postgres history and the IBM patent timeline
- [Wikipedia — Adaptive replacement cache](https://en.wikipedia.org/wiki/Adaptive_replacement_cache) — ARC deployment across ZFS, DB2, VMware vSAN
- [PostgreSQL docs — Developer Options (`debug_io_direct`)](https://www.postgresql.org/docs/current/runtime-config-developer.html) — current state of direct I/O support in Postgres 18
- [Cybertec PostgreSQL blog — "PostgreSQL 18 and beyond: From AIO to Direct IO?"](https://www.cybertec-postgresql.com/en/postgresql-18-and-beyond-from-aio-to-direct-io/) — tradeoffs of direct I/O vs. OS page cache read-ahead
- [danluu.com — "errors on fsync are unrecoverable" (fsync-gate mailing list archive)](https://danluu.com/fsyncgate/) — primary-source account of the fsync bug
- [PostgreSQL Wiki — Fsync Errors](https://wiki.postgresql.org/wiki/Fsync_Errors) — technical summary of the bug and the Linux 4.13 fix

## Lecture 5 — Log-Structured Database Storage
- [RocksDB Tuning Guide](https://github.com/facebook/rocksdb/wiki/RocksDB-Tuning-Guide) — write-amplification figures and leveled-compaction tuning guidance
- [Apache Cassandra: Compaction](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/compaction/) — Size-Tiered vs. Leveled compaction strategy documentation
- [ClickHouse MergeTree engine family](https://clickhouse.com/docs/engines/table-engines/mergetree-family/mergetree) — how ClickHouse pairs LSM-style merging with column-store scan performance
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes
- [SingleStore](https://www.singlestore.com/) — guest speaker Joseph Victor's company
- [Lecture video — YouTube](https://www.youtube.com/watch?v=2_sTdS4h-bY) — #05 Log-Structured Database Storage ✸ SingleStore Database Talk

## Lecture 6 — Column-Store Databases
- [#06 - Column-Store Databases — YouTube](https://www.youtube.com/watch?v=yWnToWrskXE&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=6) — the lecture video itself
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes
- [DuckDB documentation — Vectorized Query Execution](https://duckdb.org/docs/) — modern production example of columnar, compressed, vectorized execution
- [Apache Parquet format documentation — Encodings](https://parquet.apache.org/docs/file-format/data-pages/encodings/) — dictionary encoding, RLE, bit-packing as shipped, named Parquet encodings
- [ClickHouse documentation — MergeTree table engine, choosing a primary key](https://clickhouse.com/docs/engines/table-engines/mergetree-family/mergetree) — sort-order guidance for compressibility, mirroring the lecture's NP-hard sort-order trade-off

## Lecture 7 — Database Hash Tables

- [#07 - Database Hash Tables ✸ YugabyteDB Database Talk — YouTube](https://www.youtube.com/watch?v=nuNW8IfgPNU&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=7) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [YugabyteDB](https://www.yugabyte.com) — the guest speaker's (Karthik Ranganathan) company, a distributed Postgres-compatible database, referenced throughout the guest-talk section
- [BigData Boutique — Choosing the Right Index for Every Query](https://bigdataboutique.com/blog/postgresql-indexes-best-practices) — Postgres hash index crash-safety history (WAL-safe since PG10) and when it's actually worth using, used in "What the source doesn't tell you"
- [dev.to — Pick the Right Postgres Index in 90 Seconds: B-tree, GIN, GiST, BRIN, Hash](https://dev.to/gabrielanhaia/pick-the-right-postgres-index-in-90-seconds-b-tree-gin-gist-brin-hash-2okn) — trade matrix confirming Postgres hash indexes are "rarely worth it" vs. B-tree
- [Wikipedia — Cuckoo hashing, "Practice" section](https://en.wikipedia.org/wiki/Cuckoo_hashing) — quantified ~20-30% real-world slowdown of cuckoo hashing vs. linear probing and the cache-miss mechanism behind it
- [Efficient Usage of One-Sided RDMA for Linear Probing (NSF/PAR)](https://par.nsf.gov/servlets/purl/10277026) — throughput benchmark showing linear probing's advantage over cuckoo hashing extends to networked/RDMA settings
- [Can Learned Models Replace Hash Functions? (VLDB 2023)](https://www.vldb.org/pvldb/vol16/p532-sabek.pdf) — Robin Hood hashing's specific niche (write-heavy/high-miss workloads) and a direct empirical comparison against linear/quadratic probing

## Lecture 8 — B+Trees

- [#08 - B+Trees: The Best Data Structure in the World — YouTube](https://www.youtube.com/watch?v=u7ii_Lvm9rM&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=8) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [MySQL 8.4 Reference Manual — Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html) — InnoDB's clustered-index design and the secondary-index size cost of a wide primary key, used in "What the source doesn't tell you"
- [sqlite.org — Database File Format](https://www.sqlite.org/fileformat2.html) — SQLite's dual table-b-tree/index-b-tree design, clarifying the "index-organized storage by default" claim

## Lecture 9 — Vector Indexes, Inverted Indexes, Skip Lists, Bloom Filters

- [Apache Cassandra docs — Bloom filters](https://cassandra.apache.org/doc/4.1/cassandra/operating/bloom_filters.html) — real-world `bloom_filter_fp_chance` tuning, default values for LCS vs. other compaction strategies
- [Wikipedia — Bloom filter, Examples](https://en.wikipedia.org/wiki/Bloom_filter) — production usage across Bigtable, Cassandra, HBase, ScyllaDB, Postgres, Chrome, Firefox, Bing
- [dev.to — System Design, Plainly: Bloom Filters & Probabilistic Structures](https://dev.to/danielsamfdo/system-design-plainly-season-3-part-5-bloom-filters-probabilistic-structures-40a8) — false-positive-rate blowup once a filter exceeds its designed capacity
- [bigdataboutique.com — How to Choose the Right Vector Index](https://bigdataboutique.com/blog/hnsw-vs-ivfflat-how-to-choose-the-right-vector-index) — HNSW vs. IVFFlat memory/recall/write-resilience trade-off table
- [Milvus blog — How to Choose Between IVF and HNSW for ANN Vector Search](https://milvus.io/blog/understanding-ivf-vector-index-how-It-works-and-when-to-choose-it-over-hnsw.md) — IVF clustering mechanics and nlist tuning rules of thumb
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — slides and notes referenced in the video description

## Lecture 10 — Latching in Data Structures
- [Leis, Kemper, Neumann — "Optimistic Lock Coupling" (IEEE Data Engineering Bulletin, 2019)](http://sites.computer.org/debull/A19mar/p73.pdf) — the "German systems" optimistic-lock-coupling technique the lecture name-drops without detail
- [Levandoski, Lomet, Sengupta — "The Bw-Tree: A Latch-Free B-Tree for Log-Structured Flash Storage" (IEEE Data Engineering Bulletin, 2013)](http://sites.computer.org/debull/A13june/bwtree1.pdf) — fully latch-free B-tree shipped in Microsoft SQL Server's Hekaton engine
- [Wang et al. — "OptiQL: Robust Optimistic Locking for Memory-Optimized Indexes"](https://www.cs.sfu.ca/~tzwang/optiql.pdf) — 2023 paper measuring OLC's contention collapse under high core counts and proposing an MCS-queue-based fix
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes
- [Lecture video — YouTube](https://www.youtube.com/watch?v=YgOvfXl6pss&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=10) — #10 Latching in Data Structures

## Lecture 11 — Sorting & Aggregation Algorithms

- [#11 - Sorting & Aggregation Algorithms ✸ MotherDuck Database Talk — YouTube](https://www.youtube.com/watch?v=LzyKTpeIgts&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=11) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [MotherDuck](https://motherduck.com/) — cloud data warehouse built on DuckDB, subject of this lecture's guest talk
- [DuckDB — "Redesigning DuckDB's Sort, Again" (23 Sept 2025)](https://duckdb.org/2025/09/24/sorting-again.html) — the sort-algorithm rewrite referenced obliquely in the lecture as "a blog article last week"; confirms k-way merge, pre-sorted-data adaptivity, and radix/prefix comparison techniques are current production practice
- [PostgreSQL documentation — Resource Consumption (`work_mem`)](https://www.postgresql.org/docs/current/runtime-config-resource.html) — real-world analogue of the lecture's per-query sort/hash memory budget, used in "What the source doesn't tell you"

## Lecture 12 — Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms

- [#12 - Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms — YouTube](https://www.youtube.com/watch?v=YIdIaPopfpk&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=12) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [PostgreSQL documentation — Resource Consumption / work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html) — confirms Postgres's hash join batching/spill behavior matches the lecture's Grace/hybrid hash join description, used in "What the source doesn't tell you"
- [MySQL 8.0 Reference Manual — Hash Join Optimization](https://dev.mysql.com/doc/refman/8.0/en/hash-joins.html) — confirms MySQL's 2019 hash join addition and its fallback role, corroborating the lecture's "25 years later" claim

## Lecture 13 — Query Execution Part 1

- [#13 - Query Execution Part 1 — YouTube](https://www.youtube.com/watch?v=E-UUd6cB57w&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=13) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [duckdb.org — "SQL on Pandas" / DuckDB engine internals](https://duckdb.org/2021/05/14/sql-on-pandas.html) — push-based vectorized engine design rationale, used in "What the source doesn't tell you"
- [clickhouse.com — Vectorized Query Execution (academic overview)](https://clickhouse.com/docs/en/academic_overview) — block-based columnar batch processing and SIMD utilization
- [databricks.com — Photon engine overview](https://www.databricks.com/product/photon) — production case study of vectorized vs. row-at-a-time execution at warehouse scale

## Lecture 14 — Parallel Query Engine Architectures

- [#14 - Parallel Query Engine Architectures ✸ SpiralDB Database Talk (YouTube)](https://www.youtube.com/watch?v=Kzf1hGjtZOU&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=14) — primary lecture source
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — syllabus, slides, notes
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor
- [SpiralDB](https://spiraldb.com/) — Will Manning's company, guest speaker at 1:01:51
- [Trino concepts — Trino documentation](https://trino.io/docs/current/overview/concepts.html) — stage/task/split/exchange hierarchy, production analogue of the lecture's exchange operator
- [Databricks — Adaptive Query Execution: Speeding Up Spark SQL at Runtime](https://www.databricks.com/blog/2020/05/29/adaptive-query-execution-speeding-up-spark-sql-at-runtime.html) — Spark's exchange/shuffle boundaries as runtime re-optimization checkpoints
- [Databricks — Spark versus Trino or Presto for interactive SQL?](https://answers.databricks.com/spark-versus-trino-presto-interactive-sql) — Trino's fault-tolerant execution mode vs. the lecture's blocking-barrier exchange model

## Lecture 15 — Database Query Optimizers Part 1

- [#15 - Database Query Optimizers Part 1 — YouTube](https://www.youtube.com/watch?v=b53huOGcsZ8&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=15) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [PostgreSQL docs — Genetic Query Optimization (GEQO)](https://www.postgresql.org/docs/current/geqo-pg-intro.html) — the genetic-algorithm join-order fallback Postgres uses above `geqo_threshold` joins, used in "What the source doesn't tell you"
- [PostgreSQL docs — Planner/Optimizer](https://www.postgresql.org/docs/14/planner-optimizer.html) — confirms left-deep-tree search and near-exhaustive dynamic programming in real Postgres
- [Apache Calcite — org.apache.calcite.plan.volcano package docs](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/package-summary.html) — the real, embeddable Volcano/Cascades-style cost-based planner referenced for the bottom-up vs. top-down search section
- [DeepWiki — Postgres Query Planner and JOIN Optimization](https://deepwiki.com/postgres/postgres/2.2.2-query-planner-and-optimizer) — modern transformation rules (join elimination, self-join elimination) beyond System R's original rule set

## Lecture 16 — Query Optimization Part 2
- [PostgreSQL docs — 14.2. Statistics Used by the Planner](https://www.postgresql.org/docs/current/planner-stats.html) — confirms extended statistics fix within-table but not cross-join correlation.
- [Vincent Schmalbach — Better Estimates for Correlated PostgreSQL Filters](https://www.vincentschmalbach.com/better-estimates-for-correlated-postgresql-filters/) — practical walkthrough of the `dependencies`/`mcv`/`ndistinct` extended-statistics kinds and their real limits.
- [Kipf et al., "An Empirical Analysis of Deep Learning for Cardinality Estimation," arXiv:1905.06425](https://arxiv.org/html/1905.06425v2) — measured 72–98% error reduction vs. Postgres and up to 49% runtime improvement from learned estimators.
- [Kipf et al., "Estimating Correlated Joins with Deep Learning" (MSCN), arXiv:1809.00677](https://arxiv.org/html/1809.00677v1) — join-crossing-correlation named as the hardest cardinality-estimation case.
- [Guepard — Diagnose PostgreSQL cardinality estimation errors](https://guepard.run/blog/diagnose-postgresql-cardinality-estimation-errors) — real 2026 diagnostic walkthrough of the independence-assumption failure.
- [Netdata — PostgreSQL 17 Cardinality Estimation & Tuning Tips](https://www.netdata.cloud/academy/cardinality-estimation-in-postgres/) — current, concrete tuning guidance (statistics_target, extended statistics).

## Lecture 17 — Concurrency Control Theory

- [#17 - Concurrency Control Theory — YouTube](https://www.youtube.com/watch?v=tMFAgvDViAI&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=17) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [PostgreSQL docs — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) — confirms Postgres's actual `REPEATABLE READ`/`SERIALIZABLE` semantics vs. the SQL standard's nominal definitions, used in "What the source doesn't tell you"
- [PostgreSQL wiki — Serializable Snapshot Isolation (SSI)](https://wiki.postgresql.org/wiki/SSI) — the write-skew anomaly and how SSI detects it, extending the lecture's deferred write-skew mention
- [MySQL 8.4 Reference Manual — InnoDB Locking](https://dev.mysql.com/doc/refman/8.2/en/innodb-locking.html) — gap locks and next-key locks, InnoDB's real phantom-read prevention mechanism
- [MySQL Reference Manual — InnoDB Transaction Isolation Levels](https://dev.mysql.com/doc/refman/9.7/en/innodb-transaction-isolation-levels.html) — MySQL's default isolation level and its concrete locking behavior
- ["Transactions, Serializability, and Isolation Levels" — Elijah's Notes](https://notes.elimelt.com/systems/databases/transactions-serializability-isolation) — cross-system comparison of how Postgres, MySQL, and Oracle each diverge from the ANSI SQL isolation-level table

## Lecture 18 — Transactions with Two-Phase Locking

- [#18 - Transactions with Two-Phase Locking ✸ Firebolt Database Talk — YouTube](https://www.youtube.com/watch?v=drStlhNbfHI&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=18) — the lecture video itself; source for the full transcript this note is built from
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Rails Database Deadlocks: Detect, Prevent, and Recover in Production — ttb.software](https://ttb.software/2026/11/24/rails-database-deadlocks-detect-prevent-recover/) — lock-ordering fix and before/after throughput numbers
- [PostgreSQL Locks and Deadlocks: How They Work and How to Fix Them — dev.to](https://dev.to/ahsanfarooq210/postgresql-locks-and-deadlocks-how-they-work-and-how-to-fix-them-4i3h) — `deadlock_timeout` detection-latency tradeoff
- [Database Deadlocks Explained: Detection and Prevention — web-alert.io](https://web-alert.io/blog/database-deadlocks-causes-detection-prevention-guide) — `NOWAIT`/`SKIP LOCKED` production guidance
- [Multiversion Concurrency Control — Fermi wiki](https://fermi.ai/wiki/cs-db-multiversion-concurrency-control) — MVCC vs. 2PL readers/writers tradeoff
- [Fast Serializable Multi-Version Concurrency Control — Neumann et al., VLDB (CMU 15-721 course copy)](https://15721.courses.cs.cmu.edu/spring2018/papers/06-mvcc2/p677-neumann.pdf) — academic grounding for MVCC-vs-2PL claims
- [Every lock has a key: Understanding Database Locks and MVCC — Medium](https://medium.com/@krushnalpatil1111/every-lock-has-a-key-c678e8e2d2e6) — `ALTER TABLE`'s `ACCESS EXCLUSIVE` lock example
- [Firebolt](https://www.firebolt.io/) — guest speaker Benjamin Wagner's company, referenced in the guest-talk section

## Lecture 19 — Timestamp Ordering Concurrency Control
- [CMU 15-445/645 Lecture 19 video](https://www.youtube.com/watch?v=risHwKeWbBM&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=19) — full lecture source, fetched via transcript extraction
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — syllabus and course materials
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor, confirmed from the lecture's title card
- [Google Cloud — TrueTime and external consistency](https://docs.cloud.google.com/spanner/docs/true-time-external-consistency) — the real, deployed hardware-timestamp mechanism behind the lecture's §3 aside
- [AWS — Best practices for handling concurrent updates in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_ImplementingVersionControl.html) — application-layer version of OCC's read/validate/write cycle
- [Wikipedia — Optimistic concurrency control](https://en.wikipedia.org/wiki/Optimistic_concurrency_control) — extensive real-world OCC adoption list beyond what the lecture names
- [YugabyteDB Docs — Concurrency control](https://docs.yugabyte.com/stable/architecture/transactions/concurrency-control/) — a real system shipping both fail-on-conflict and wait-on-conflict strategies per isolation level
- [YugabyteDB blog — Simplify PostgreSQL App Migration with Read Committed Wait-on-Conflict](https://www.yugabyte.com/blog/read-committed-isolation-wait-on-conflict/) — motivation for why one system needs both optimistic and pessimistic strategies simultaneously

## Lecture 20 — MVCC: Multi-Version Concurrency Control
- [Lecture video (YouTube)](https://www.youtube.com/watch?v=tUFha9-DuSk&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=20) — full lecture recording, Fall 2025
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/) — course homepage, Fall 2025 offering
- [PostgreSQL documentation — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) — confirms READ UNCOMMITTED behaves identically to READ COMMITTED in Postgres
- [MySQL 8.0 Reference Manual — InnoDB and Clustered/Secondary Indexes](https://dev.mysql.com/doc/refman/8.0/en/innodb-index-types.html) — confirms secondary indexes store primary-key values, not physical pointers
- [Uber Engineering — "Why Uber Engineering Switched from Postgres to MySQL"](https://www.uber.com/blog/postgres-to-mysql-migration/) — production case study of the version-storage/secondary-index trade-off discussed in §10

## Lecture 21 — Write-Ahead Logging + Shadow Paging

- [PostgreSQL docs — WAL Configuration](https://www.postgresql.org/docs/current/wal-configuration.html) — confirms checkpoint triggers (checkpoint_timeout, max_wal_size) and the frequency/recovery-time trade-off
- [PostgreSQL wiki — Full page writes](https://wiki.postgresql.org/wiki/Full_page_writes) — documents the torn-write protection mechanism (full_page_writes) not covered in the lecture itself
- [SQLite — Write-Ahead Logging](https://www.sqlite.org/wal.html) — confirms SQLite's rollback-journal-to-WAL transition and the lecture's claim about the 2010 switch
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — course home, slides and notes links for Lecture 21
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor

## Lecture 22 — Database Crash Recovery
- [Lecture video (YouTube)](https://www.youtube.com/watch?v=X2jc4qalNy0&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=22) — full lecture recording, Fall 2025
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/) — course homepage, Fall 2025 offering
- [PostgreSQL 28.6 — WAL Internals](https://www.postgresql.org/docs/current/wal-internals.html) — confirms the pageLSN/flushedLSN write-ahead enforcement rule and checkpoint-based recovery starting point
- [Write-Ahead Logging and Crash Recovery — Elijah's Notes](https://notes.elimelt.com/systems/databases/write-ahead-logging-and-recovery) — independent technical write-up cross-referencing ARIES terminology directly against PostgreSQL's actual source comments
- [MySQL 8.4 Reference Manual — Redo Log](https://dev.mysql.com/doc/refman/8.4/en/innodb-redo-log.html) — confirms InnoDB's checkpoint-LSN-based recovery and fuzzy checkpointing
- [ClickHouse Documentation — Primary Indexes](https://clickhouse.com/docs/primary-indexes) — confirms the sparse, granule-level primary index design described by Robert Schulze
- [ClickHouse Documentation — Data Skipping Indexes](https://clickhouse.com/docs/en/optimize/skipping-indexes) — confirms the minmax/set/bloom-filter skipping index family and their tuning trade-offs

## Lecture 23 — Distributed Databases Pt. 1
- [Lecture video (YouTube)](https://www.youtube.com/watch?v=IFLQBWY6dlE&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=23) — full lecture recording, Fall 2025
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/) — course homepage, Fall 2025 offering
- [Vitess documentation — Sharding](https://vitess.io/docs/user-guides/configuration-advanced/schema-changes-sharding/) — confirms the naive-hash-partitioning resharding cost described in the lecture
- [CockroachDB documentation — Architecture Overview, Distribution Layer](https://www.cockroachlabs.com/docs/stable/architecture/overview) — production range-partitioning-with-automatic-rebalancing case study
- [Citus documentation — Choosing Distribution Column](https://docs.citusdata.com/en/stable/sharding/data_modeling.html) — names the "hot shard" failure mode implicit in the lecture's partitioning load-balancing goals

## Lecture 24 — Distributed Databases Pt. 2
- [Lecture video (YouTube)](https://www.youtube.com/watch?v=pQh5fka3FC0&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=24) — full lecture recording, Fall 2025
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/) — course homepage, Fall 2025 offering
- [Corbett et al., "Spanner: Google's Globally-Distributed Database," OSDI 2012](https://web.eecs.umich.edu/~manosk/assets/papers/spanner.pdf) — confirms 2PC layered over Paxos-replicated groups for cross-shard atomicity
- [Cockroach Labs — "An atomic commit protocol for globally distributed transactions" (Parallel Commits)](https://www.cockroachlabs.com/blog/parallel-commits/) — production case study of re-engineering away from textbook 2PC's latency cost
- [YugabyteDB Docs — "Distributed transactions"](https://docs.yugabyte.com/stable/architecture/transactions/distributed-txns/) — concrete example of 2PC-style transaction management layered over Raft replication

## Lecture 25 — Databricks + Yellowbrick + ClickHouse ✸ RelationalAI
- [Lecture video (YouTube)](https://www.youtube.com/watch?v=qiVUf9X6ItM&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=25) — full lecture recording, Fall 2025 (final lecture of the course)
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/) — course homepage, Fall 2025 offering
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor
- [Leonid Libkin's homepage](https://homepages.inf.ed.ac.uk/libkin/) — guest speaker, University of Edinburgh (emeritus) / RelationalAI
- [RelationalAI](https://relational.ai/) — guest speaker's company, developer of the Rel language
- [Databricks documentation — Photon](https://docs.databricks.com/en/compute/photon.html) — confirms Photon's native C++ vectorized architecture, JNI/Catalyst integration, and TPC-DS-based performance claims
- [Wikipedia — ClickHouse](https://en.wikipedia.org/wiki/ClickHouse) — confirms Yandex origin (2009 start, 2012 internal production use) and the 2016 open-source release date
- [Yellowbrick — Product architecture](https://www.yellowbrick.com/product/) — independently corroborates Yellowbrick's extreme-performance-engineering positioning (LLVM-accelerated execution, proprietary data accelerator, microsecond ingest commits)
