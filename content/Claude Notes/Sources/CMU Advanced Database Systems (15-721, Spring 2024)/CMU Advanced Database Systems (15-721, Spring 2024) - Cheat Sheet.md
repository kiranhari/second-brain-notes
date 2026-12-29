---
title: "CMU Advanced Database Systems (15-721, Spring 2024) - Cheat Sheet"
tags: [course-notes, cheat-sheet, reference]
---

# CMU Advanced Database Systems (15-721) — Cheat Sheet

One-page, low-prose quick reference across all 22 lectures. Linked from [[CMU Advanced Database Systems (15-721, Spring 2024) - MOC]]. Every term links back to its unit note for the full explanation.

## Lecture 0 — Logistics
See [[Lecture 0 - Course Overview and Logistics]].

**Analytical (OLAP) workload scope** — course covers read-heavy, large-scale query workloads, not OLTP. See [[Lecture 0 - Course Overview and Logistics]].
**Reading synopsis** — pre-class form on a paper's main idea, system evaluated, benchmarks; 3 free skips. See [[Lecture 0 - Course Overview and Logistics]].
**Lecture notes assignment** — once-per-student writeup of a lecture's slide content; LLM-assisted OK, student owns accuracy. See [[Lecture 0 - Course Overview and Logistics]].
**Final exam** — take-home, synthesis across the semester into a new system design. See [[Lecture 0 - Course Overview and Logistics]].
**Semester project** — group-of-3 Rust build of one of 5 components of a new CMU DB system. See [[Lecture 0 - Course Overview and Logistics]].
**Five project components** — scheduler, execution engine, catalog service, I/O service, query optimizer. See [[Lecture 0 - Course Overview and Logistics]].
**Competing vs. collaborative components** — scheduler/engine/catalog/I-O built competitively by 2 groups sharing an API; optimizer is one collaborative codebase. See [[Lecture 0 - Course Overview and Logistics]].
**Liaison role** — one student per group coordinating API/benchmark agreement with the paired group. See [[Lecture 0 - Course Overview and Logistics]].
**API specification** — defines ops/encodings/errors between components, modeled on Iceberg/Calcite/DataFusion. See [[Lecture 0 - Course Overview and Logistics]].
**Milestones** — proposal → 2 status updates → final presentation → mandatory final code drop. See [[Lecture 0 - Course Overview and Logistics]].
**Adaptivity** — semester's overarching theme: can system/query self-adjust from observed data/hardware over time. See [[Lecture 0 - Course Overview and Logistics]].

## Lecture 1 — OLAP Overview
See [[Lecture 1 - Modern OLAP Database Systems]].

**Monolithic database system** — single system owns storage + execution (Postgres, DuckDB, SQLite). See [[Lecture 1 - Modern OLAP Database Systems]].
**Data cube** — pre-computed, admin-defined aggregation across dimensions, manually refreshed. See [[Lecture 1 - Modern OLAP Database Systems]].
**Data warehouse (2000s)** — purpose-built analytical system, often a columnar Postgres fork, shared-nothing, ETL-populated. See [[Lecture 1 - Modern OLAP Database Systems]].
**Shared-nothing architecture** — each node owns its own CPU/disk/memory; manual data redistribution to scale (Stonebraker, 1980s). See [[Lecture 1 - Modern OLAP Database Systems]].
**Shared-disk / shared-storage architecture** — compute separated from storage (object store); stateless compute nodes; dominant for ~10+ yrs. See [[Lecture 1 - Modern OLAP Database Systems]].
**Data Lake** — files dumped in object store with no built-in catalog automation. See [[Lecture 1 - Modern OLAP Database Systems]].
**Lakehouse** — data lake + unified ingestion/catalog + incremental updates (Delta Lake, Iceberg, Hudi). See [[Lecture 1 - Modern OLAP Database Systems]].
**PAX storage format** — table in row groups, columnar layout within each group, tuples stay spatially co-located. See [[Lecture 1 - Modern OLAP Database Systems]].
**Persistent data** — source-of-record tuples; durability handled by the object store. See [[Lecture 1 - Modern OLAP Database Systems]].
**Intermediate data** — ephemeral per-query artifacts between pipeline stages; no durability needed, ideally local-cached. See [[Lecture 1 - Modern OLAP Database Systems]].
**Pipeline / pipeline breaker** — unit of worker execution; breaker = forced stop point (e.g. before shuffle), good adaptivity insertion point. See [[Lecture 1 - Modern OLAP Database Systems]].
**Shuffle node** — hash-partitions and routes intermediate data between stages (BigQuery/Dremel); pure routing, no compute. See [[Lecture 1 - Modern OLAP Database Systems]].
**Push vs. pull query execution** — push: query goes to data; pull: data comes to compute. See [[Lecture 1 - Modern OLAP Database Systems]].
**Catalog** — tracks schema, file locations, node responsibility; often its own transactional system. See [[Lecture 1 - Modern OLAP Database Systems]].
**Consistent hashing** — reassign only a fraction of data-to-node mappings on scale-up (Snowflake). See [[Lecture 1 - Modern OLAP Database Systems]].
**Query plan: tree vs. DAG** — tree: one parent/node (DataFusion); DAG: one result feeds multiple consumers (subquery/CTE reuse). See [[Lecture 1 - Modern OLAP Database Systems]].

## Lectures 2–3 — Data Formats & Encoding
See [[Lecture 2 - Data Formats and Encoding, Part 1]] and [[Lecture 3 - Data Formats and Encoding, Part 2]].

**NSM (row store)** — all of a tuple's attrs contiguous; good OLTP point lookups, bad OLAP scans. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**DSM (pure column store)** — each attr contiguous across tuples; great for scans/compression, needs fixed-length values. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**PAX** — hybrid: row groups partitioned horizontally, columnar within each group (Ailamaki 2002). See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Row group / column chunk / stripe** — row group = horizontal partition; column chunk (Parquet) / stripe (ORC) = one column within a row group. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Self-describing file format** — schema/type/encoding metadata lives inside the file, no external catalog needed. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Footer-at-the-end metadata** — Parquet/ORC metadata at file end, since size is unknown until write finishes and storage is append-only. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Physical type vs. logical type** — physical = raw bits; logical = higher-level interpretation of those bits. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Dictionary encoding** — replace frequent/variable values with fixed-length codes referencing a dictionary; most broadly effective encoding. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Dictionary fallback thresholds** — Parquet: fall back past 1MB dictionary; ORC: estimate distinct count over ~500 values first. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**RLE threshold** — ORC triggers at 3+ repeats, Parquet at 8+ — why Parquet's RLE wins less on real data. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Frame-of-reference (FOR) / delta encoding** — store deltas from a reference value instead of full values. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Block (general-purpose) compression** — Snappy/Zstd atop lightweight encoding; opaque, no random-offset jumps. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Zone map** — per-row-group min/max range; skip-or-not index, only as good as data clustering. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Bloom filter** — probabilistic membership filter; no false negatives, possible false positives. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Record shredding vs. length-and-presence** — two approaches to flattening nested data via repetition/definition metadata columns. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Branch misprediction from encoding flexibility** — ORC's 4 candidate schemes/chunk force runtime dispatch branching CPUs mispredict. See [[Lecture 2 - Data Formats and Encoding, Part 1]].
**Record shredding** — Dremel/BigQuery: one column per nested-schema path + definition/repetition level columns, no blob storage. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Definition level** — count of present (non-null) optional/repeated fields on a value's path. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Repetition level** — which repeated ancestor field (from root) began a new repetition for this value. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Length and presence** — Dremel paper's shredding alternative, empirically worse. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Hardware-era mismatch** — Parquet (2011)/ORC (2012) optimized for disk/network bottlenecks that no longer dominate. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**SIMD (single instruction, multiple data)** — one CPU instruction over several packed values; mainstream width 512 bits (AVX-512). See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Four SIMD-hostility problems in Parquet/ORC** — branchy variable-run decode, opaque block compression, inter-value dependencies, non-portable intrinsics. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**BtrBlocks** — TU Munich format: greedy sampling-based per-chunk encoding selection, recursive up to 3 passes, avoids heavyweight compressors. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Frequency encoding** — DB2 BLU-derived: factor out the single most common value + bitmap, recurse on the residual. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**FSST** — Fast Static Symbol Table: replaces frequent ≤8-byte substrings with 1-byte codes, SIMD-vectorizable build. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Roaring bitmaps** — Lemire's adaptive bitmap: sparse 16-bit array below a density threshold, dense bitmap above it. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**FastLanes** — SIMD-first tuple-reordering/encoding scheme; "uniform transpose layout" keeps lanes fully utilized. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Bit-slicing** — store each bit position across all column values contiguously; enables early-exit predicates + SIMD popcount. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Bit-weaving (horizontal/vertical)** — Patel 2013 bit-slicing refinement; horizontal = row-store-at-bit-level, vertical = SIMD short-circuit-optimized. See [[Lecture 3 - Data Formats and Encoding, Part 2]].
**Logical/physical data independence** — SQL/application layer never sees physical encoding choices. See [[Lecture 3 - Data Formats and Encoding, Part 2]].

## Lectures 4–8 — Query Execution (Models, SIMD, JIT, Scheduling)
See [[Lecture 4 - Query Execution and Processing, Part 1]], [[Lecture 5 - Query Execution and Processing, Part 2]], [[Lecture 6 - Vectorized Query Execution Using SIMD]], [[Lecture 7 - JIT Query Compilation and Code Generation]], [[Lecture 8 - Query Scheduling and Coordination]].

**Three hardware optimization goals** — fewer instructions, fewer cycles/instruction, parallelize execution. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Query plan vocabulary** — operator → operator instance → task → task set → pipeline. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**MonetDB/X100 (2005)** — showed in-memory OLAP mismatched to superscalar CPUs; lineage to Vectorwise/Actian and Snowflake. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Branch misprediction** — wrong speculative branch guess forces a pipeline flush; classic in predicate-driven scans. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Branchless scanning** — unconditionally copy tuples, compute predicate as 0/1, overwrite on 0; loses only at very low selectivity. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Code specialization** — dispatch on exact catalog-known types ahead of time via JIT or pre-compiled function pointers. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Iterator (Volcano) model** — each operator's `next()` returns one tuple or EOF; recursive control flow drives data flow. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Materialization model** — each operator returns its entire output on one `next()`; fine for OLTP, bad for OLAP. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Vectorized model** — `next()` returns a batch of tuples (~1024–2048); nearly every modern OLAP engine's choice. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Pull vs. push (control flow)** — pull: parent blocks on child's `next()`; push: scheduler drives leaves upward, enabling DAGs/fusion. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Operator/code fusion** — combine multiple operators into one tight loop via JIT or pre-compiled dispatch. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Selection vector (position list)** — dense array of surviving tuple offsets in a batch; current research favorite over bitmaps. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Bitmap mask** — same-length valid/invalid bit array per tuple; directly consumable by AVX-512 as a lane mask. See [[Lecture 4 - Query Execution and Processing, Part 1]].
**Inter-query vs. intra-query parallelism** — multiple concurrent queries vs. one query's work split across workers. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Intra-operator ("horizontal") parallelism** — one operator split into independent instances on different data chunks. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Inter-operator ("vertical"/pipeline) parallelism** — multiple pipelines run concurrently producer/consumer-style; rare in general OLAP. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Exchange operator** — collects/redistributes results across parallel operator instances; a cross-instance pipeline breaker. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Exchange taxonomy: gather / distribute / repartition** — many-to-one / one-to-many / many-to-many redistribution ("shuffle"). See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Velox** — Meta's push-based, vectorized, embeddable C++ execution library, no optimizer/parser/catalog. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**DataFusion** — Arrow-project execution engine with optional optimizer + SQL front end. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Substrait** — open spec for serializing relational-algebra plans, decoupling optimizers from execution engines. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Early vs. late materialization** — assemble full tuple at scan time vs. pass IDs and fetch columns on demand (modern default). See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Apache Arrow** — in-memory columnar format for sequential scan + zero-copy cross-process sharing. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**German/Umbra-style string storage** — 16-byte inline string: size + 4-byte prefix inline, full string inline or pointer to blob. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Naive expression-tree evaluation** — per-tuple recursive tree walk via vtable dispatch; slow due to repeated indirection. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Compiled/pre-compiled expression evaluation** — flatten expression tree into a pre-compiled function called per batch (Gandiva, Postgres JIT, Velox). See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Constant folding / common subexpression elimination** — compute a repeated/shared computation once, reuse it. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Adaptive query execution (expression-level)** — runtime fast paths (predicate reorder, prefetch, no-null/ASCII fast path) without full replan. See [[Lecture 5 - Query Execution and Processing, Part 2]].
**Data parallelism / SIMD** — one instruction over several values via SIMD registers; realistic gains far below theoretical ceiling. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Flynn's taxonomy** — SISD/SIMD/MIMD classification SIMD's name comes from. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Horizontal vectorization** — reduce all lanes of one SIMD register to a scalar (ClickHouse, some aggregates). See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Vertical vectorization** — line up registers lane-for-lane across corresponding lanes; the DB workhorse technique. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**AVX-512** — 2017 Intel SIMD ext: 512-bit registers + dedicated predicate-mask registers; fragmented capability sub-groups. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Auto-vectorization** — compiler vectorizes loops on its own; blocked by pointer-aliasing uncertainty. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Compiler hints** — `restrict`/pragmas tell compiler pointers don't alias, unblocking auto-vectorization. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Explicit vectorization (intrinsics)** — hand-written ISA-specific SIMD calls; max control, min portability (BigQuery, Redshift). See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**AVX-512 downclocking** — heavy AVX-512 instructions can reduce CPU clock speed, sometimes net-slower. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Predication / masking** — AVX-512 bitmask selects which lanes operate; merge-masking vs. zero-masking. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Permute / selective load / selective store** — in-register lane reorder; move only masked-in lanes to/from memory. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Compress / expand** — pack masked-in values densely into front of output vs. spread a dense vector back to masked positions. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Scatter / gather** — write/read lanes to/from arbitrary memory offsets via an index vector. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Branchless SIMD scan** — two SIMD compares → AND → compress with index vector → dense selection vector, no scalar branch. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Amdahl's Law (applied here)** — SIMD speedup bounded by vectorizable fraction of total query time. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Lane underutilization** — predicate-failed tuples still occupy SIMD lanes downstream unless addressed. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Relaxed Operator Fusion (ROF)** — deliberate staging/buffering breakpoints inside a fused pipeline so expensive stages only run on filled batches. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Vector refill algorithms** — buffered refill (simple) vs. partial refill (spill only dead lanes; Umbra). See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Software prefetching** — explicit CPU hints to pre-load memory before needed; helps irregular access (join probe) most. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Vectorized hash tables (horizontal vs. vertical)** — pack multiple keys/slot + broadcast-compare vs. one key/slot + SIMD-gather 4 probes at once. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Nondeterministic SIMD output ordering** — vectorized probing doesn't guarantee stable output order across runs. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**SIMD histogram via replicated arrays** — per-lane private histogram copy, summed at the end to avoid collisions. See [[Lecture 6 - Vectorized Query Execution Using SIMD]].
**Code specialization (JIT)** — generate a program doing exactly what one query plan needs, no runtime dispatch. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Transpilation (source-to-source)** — generate C/C++, hand to GCC/clang; easier debug, slower compile (HIQUE, Redshift, Hekaton). See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Direct-to-IR JIT compilation** — generate LLVM IR/custom IR directly; faster, historically harder to debug (HyPer, Umbra, Tungsten). See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**HIQUE** — Edinburgh: generates C++, forks GCC, links shared object at runtime; ~600ms compile cost at SF1. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**HyPer** — 2011: LLVM IR + push-based register-resident fusion; compile time super-linear in query complexity. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Push-based fusion** — ride each tuple through as much of a pipeline as possible in CPU registers, no materialization between operators. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Adaptive execution (HyPer 2018)** — interpret bytecode immediately while compiling progressively optimized tiers in background. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Vectorwise's pre-compiled primitives** — compile every (op × type) combo at build time, dispatch via function pointer; zero query-time compile cost. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Redshift global compiled-code cache** — transpiled fragments cached across all AWS Redshift clusters, ~99.95% hit rate. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**System R (1970s)** — first code-gen attempt (IBM S/370 assembly); abandoned for DB2/SQL-DS due to API churn. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**SQLite's VM** — compiles queries to custom-VM opcodes, interpreted; chosen for portability over raw speed. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Umbra / Flying Start** — generates assembly directly via C++ macros, skips LLVM passes, custom RR-based debugger. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Compilation-latency problem** — compile cost must be repaid by execution savings; acute for OLAP's ad hoc queries. See [[Lecture 7 - JIT Query Compilation and Code Generation]].
**Operator instance / task / task set** — one operator invocation on part of the data / a bundle given to a worker / the full query's tasks. See [[Lecture 8 - Query Scheduling and Coordination]].
**Scheduler goals** — throughput, fairness, responsiveness (low tail latency), low overhead. See [[Lecture 8 - Query Scheduling and Coordination]].
**Push vs. pool task assignment** — central dispatcher assigns vs. workers pull from shared queue; pool wins on scalability. See [[Lecture 8 - Query Scheduling and Coordination]].
**Work stealing** — idle worker takes a non-local task rather than stall, at interconnect-traffic cost. See [[Lecture 8 - Query Scheduling and Coordination]].
**Static scheduling** — tasks assigned once up front, no runtime adaptation; vulnerable to stragglers. See [[Lecture 8 - Query Scheduling and Coordination]].
**Morsel-driven parallelism (HyPer, 2014)** — 1 worker/core, 1 morsel/task, pool-based global queue, NUMA-aware, work stealing. See [[Lecture 8 - Query Scheduling and Coordination]].
**Umbra's self-tuning stride scheduler (2021)** — dynamic task creation, growing morsel sizes (~1ms/task), lock-free thread-local masks. See [[Lecture 8 - Query Scheduling and Coordination]].
**SAP HANA scheduler** — soft (stealable) vs. hard (pinned) queues; found stealing worse than disabling it on huge multi-socket machines. See [[Lecture 8 - Query Scheduling and Coordination]].
**SQLOS (SQL Server)** — cooperative, non-preemptive in-process scheduler; 4ms yield quantum, hides HW/OS differences. See [[Lecture 8 - Query Scheduling and Coordination]].
**NUMA-aware scheduling** — schedule a task where its data already resides, avoiding ~2x interconnect latency. See [[Lecture 8 - Query Scheduling and Coordination]].
**Round-robin file-level partitioning** — pragmatic lakehouse default when the system doesn't control file layout. See [[Lecture 8 - Query Scheduling and Coordination]].

## Lectures 9–10 — Joins
See [[Lecture 9 - Parallel Hash Join Algorithms]] and [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].

**Three phases of hash join** — partition (optional), build hash table, probe + materialize matches. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Hardware-oblivious vs. hardware-conscious** — portable/maintainable vs. tuned to cache/NUMA/thread counts. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Two parallel-join design goals** — minimize cross-thread sync; minimize memory-access cost (cache/NUMA locality). See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Non-blocking partitioning (shared)** — all threads write any of N global partitions concurrently, needs per-write latches. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Non-blocking partitioning (private)** — each core builds own mini-partitions, no latches, needs a NUMA-crossing consolidation pass. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Radix (blocking) partitioning** — histogram + prefix-sum passes precompute offsets so the write pass is fully lock-free. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Software write-combine buffers** — batch tuples locally before flushing to a (possibly remote) partition. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Non-temporal streaming writes** — CPU writes bypassing cache pollution; ideal for write-once partitioning output. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Hash function choice** — highest-leverage, cheapest decision; use CRC32/MurmurHash/xxHash/CityHash, don't invent one. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Chained hashing** — bucket-pointer array to linked lists; HyPer repurposes unused pointer bits as an inline Bloom filter. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Open addressing / linear probing** — flat slot array, scan forward on collision; simplest, frequently wins in practice. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Robin Hood hashing** — open addressing minimizing distance-from-ideal-slot; faster lookup, slower insert, mixed adoption. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Hopscotch hashing** — bounds entry movement to cache-line-sized neighborhoods; more complex/slower to build than Robin Hood. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Cuckoo hashing** — two hash functions, O(1) lookup, potentially expensive inserts (DB2 BLU). See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Sideways information passing** — pass a build-side Bloom filter to the probe phase to cheaply rule out non-matches. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Hash join's real share of query time** — ~10-15% or less of total TPC-H time in the assigned paper's benchmark. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**ClickHouse's string hash table** — 4 length-bucketed internal tables; faster than Robin Hood/cuckoo/Hopscotch/F14/Swiss for its workload. See [[Lecture 9 - Parallel Hash Join Algorithms]].
**Binary join blowup** — a pairwise join tree can produce intermediate results bigger than inputs+output on cyclic queries. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Multi-way join** — join 3+ tables in one algorithm, by attribute rather than whole-table pairs. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Worst-case optimal join (WCOJ)** — multi-way join class never asymptotically worse than any binary join ordering, even worst-case. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Attribute evaluation order** — WCOJ's global order over join-key attributes, fixed by the optimizer, used across every trie. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Leapfrog Triejoin** — sorted per-attribute iterators that leapfrog to the next value ≥ current max across all iterators. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Trie (per table, one level per attribute)** — one attribute per level, de-duplicated sorted values; distinct from string/radix tries. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Umbra's hash trie** — stores 64-bit hashes not raw values per node; collisions resolved by final tuple equality check. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Tagged pointers** — packs singleton bit + expansion bit + 14-bit chain-length into a 64-bit pointer's unused upper bits. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Singleton optimization** — skip a single-entry trie level via a fast-path pointer straight to the bottom. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Lazy trie expansion** — only root/leaf levels populated up front; intermediate levels built on first access. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**Factorization** — store one copy of a repeated tuple + count instead of materializing duplicates. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**SQL/PGQ** — SQL:2023 property-graph query extension; the practical motivation for mainstream WCOJs. See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].
**perf vs. Valgrind/callgrind** — low-overhead HW counters (needs root) vs. heavyweight software instrumentation (no privilege needed). See [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].

## Lecture 11 — UDFs
See [[Lecture 11 - User-Defined Function Optimizations]].

**UDF vs. stored procedure** — UDF embeds in a SQL statement; stored proc is invoked standalone, often data-modifying. See [[Lecture 11 - User-Defined Function Optimizations]].
**SQL function** — pure-SQL UDF body; DB treats it as a macro, fully transparent to the optimizer. See [[Lecture 11 - User-Defined Function Optimizations]].
**External-language UDF** — procedural-language (PL/SQL etc.) UDF, opaque to the optimizer; the lecture's real focus. See [[Lecture 11 - User-Defined Function Optimizations]].
**RBAR** — "Row-By-Agonizing-Row": opaque UDF invoked once per row, serially. See [[Lecture 11 - User-Defined Function Optimizations]].
**Optimizer opacity (3 problems)** — no selectivity estimate, hidden implicit joins/parallelism, unknowable dynamic SQL. See [[Lecture 11 - User-Defined Function Optimizations]].
**Compilation (UDF)** — compile UDF body to native code; faster but still optimizer-opaque. See [[Lecture 11 - User-Defined Function Optimizations]].
**Language-extension hints** — pragmas giving the optimizer parallelization hints without full transparency (SingleStore MPL). See [[Lecture 11 - User-Defined Function Optimizations]].
**Inlining (Froid)** — convert the UDF into relational algebra/SQL, embedded before cost-based optimization. See [[Lecture 11 - User-Defined Function Optimizations]].
**Lateral join / APPLY** — FROM-clause subquery referencing a sibling subquery's columns; chains inlined UDF statements. See [[Lecture 11 - User-Defined Function Optimizations]].
**SSA → ANF → recursive CTE (German approach)** — compiler-pipeline alternative to Froid, ending in `WITH RECURSIVE`. See [[Lecture 11 - User-Defined Function Optimizations]].
**Batching** — convert UDF into UPDATE statements against a shared state table, processing many rows at once (CMU-originated). See [[Lecture 11 - User-Defined Function Optimizations]].
**Decorrelation** — flatten nested correlated subqueries into efficient joins; determines whether inlining pays off. See [[Lecture 11 - User-Defined Function Optimizations]].
**ProcBench** — Microsoft's open benchmark of realistic UDF patterns, compares inlining/batching across engines. See [[Lecture 11 - User-Defined Function Optimizations]].
**Dead-code elimination / constant folding (on UDFs)** — ordinary compiler optimizations apply "for free" once a UDF is inlined to relational form. See [[Lecture 11 - User-Defined Function Optimizations]].

## Lecture 12 — Networking
See [[Lecture 12 - Database Networking Protocols]].

**ODBC** — Microsoft/Simba early-1990s DB-agnostic C connectivity standard, device-driver model. See [[Lecture 12 - Database Networking Protocols]].
**JDBC** — Java's ODBC equivalent, converging on pure-Java native wire-protocol drivers. See [[Lecture 12 - Database Networking Protocols]].
**Wire protocol** — the actual request/response bytes between client driver and server; this lecture's real subject. See [[Lecture 12 - Database Networking Protocols]].
**Protocol reuse** — new systems build atop Postgres's or MySQL's wire protocol to inherit driver ecosystems (Snowflake is the exception). See [[Lecture 12 - Database Networking Protocols]].
**MonetDBLite paper** — by DuckDB's future creators; studies large simple data exports, directly preceding DuckDB. See [[Lecture 12 - Database Networking Protocols]].
**Row- vs. column-oriented wire format** — ODBC/JDBC row-oriented by historical accident; PAX/batching fixes columnar transmission. See [[Lecture 12 - Database Networking Protocols]].
**Apache Arrow / ADBC** — standard columnar format + JDBC/ODBC-equivalent API returning native Arrow vectors, zero-copy. See [[Lecture 12 - Database Networking Protocols]].
**Wire compression** — generic (gzip/Snappy/Zstd) vs. column-aware (dictionary/RLE/delta, rarely combined in practice). See [[Lecture 12 - Database Networking Protocols]].
**Serialization choice** — roll-your-own binary (avoids infra) vs. Protobuf/Thrift/FlatBuffers/Cap'n Proto (schema versioning). See [[Lecture 12 - Database Networking Protocols]].
**Text vs. binary encoding** — text avoids endianness issues but inflates size; binary is compact but endianness-sensitive. See [[Lecture 12 - Database Networking Protocols]].
**Fixed vs. variable-length fields** — length-prefix/null-terminator (compact) vs. fixed-width padding (O(1) offset jumps). See [[Lecture 12 - Database Networking Protocols]].
**Kernel bypass — DPDK/SPDK** — user-space direct NIC/storage access; rare, painful adoption (ScyllaDB, Yellowbrick). See [[Lecture 12 - Database Networking Protocols]].
**RDMA / RoCE** — remote memory access without notifying remote CPU; needs InfiniBand or RoCE Ethernet (Oracle Exadata). See [[Lecture 12 - Database Networking Protocols]].
**io_uring** — Linux async I/O via circular buffers, not full kernel bypass; ClickHouse's adoption was later walked back. See [[Lecture 12 - Database Networking Protocols]].
**eBPF** — verified, dynamically-loadable kernel programs pushing DB logic into the kernel; real wins for a Postgres proxy. See [[Lecture 12 - Database Networking Protocols]].
**Client-side cost (Pandas)** — DataFrame conversion dominates total time for data-science extraction; ADBC/ConnectorX work around it. See [[Lecture 12 - Database Networking Protocols]].

## Lectures 13–15 — Query Optimizer
See [[Lecture 13 - Query Optimizer Implementation 1]], [[Lecture 14 - Query Optimizer Implementation 2]], [[Lecture 15 - Query Optimizer Implementation 3]].

**Logical plan** — relational-algebra-style description of *what* to do, no algorithm specified. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Physical plan** — concrete algorithm + access method choice, depends on real data properties. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Cost model** — internal, unitless estimate used to compare candidate plans, not a real-world measurement. See [[Lecture 13 - Query Optimizer Implementation 1]].
**NP-completeness of query optimization** — join ordering alone is NP-hard; true optimality rarely achieved. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Heuristic-based optimizer** — if/else pattern-matching, no cost model; first thing most new systems build. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Predicate/projection pushdown, conjunctive-predicate splitting, cartesian-product elimination** — canonical cost-model-free logical rewrite rules. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Ingres's single-value-query rewriting** — 1970s: decompose into re-planned single-tuple queries; ancestor of adaptive optimization. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Oracle's "semantic optimizer"** — marketing term for a heuristic optimizer using SQL-string table order as join order. See [[Lecture 13 - Query Optimizer Implementation 1]].
**System R** — first cost-based optimizer; bottom-up DP restricted to left-deep join trees. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Generative vs. transformative enumeration** — bottom-up (System R/Starburst) vs. top-down (Cascades) DP search. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Physical properties (e.g. sort order)** — System R's DP gap, handled via a separate best-plan-with-property tracker. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Search termination strategies** — timeout, cost-improvement threshold, complexity-based budget, exhaustion, transformation-count. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Optimizer generators** — compile a declarative rule DSL into the actual optimizer (IBM Starburst, Exodus→Volcano→Cascades). See [[Lecture 13 - Query Optimizer Implementation 1]].
**Stratified search** — always-wanted heuristics first, then a separate cost-based search (Starburst/DB2). See [[Lecture 13 - Query Optimizer Implementation 1]].
**Unified search** — logical and physical transformations folded into one cost-based stage; Cascades's design intent. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Starburst's relational-calculus rewrite stage** — rewrites to relational calculus first, then back to a logical plan before join-order DP. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Volcano** — Graefe's iterator model, exchange operator, early top-down optimizer generator. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Cascades** — Graefe's unified top-down search with memoization; real reference is a 1998 thesis, not the paper itself. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Group / multi-expression / memo table** — all equivalent expressions for an output / an unexpanded placeholder / explored-transformation record. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Transformation rule vs. implementation rule** — logical→logical vs. logical→physical Cascades rules. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Branch-and-bound pruning** — cut a search branch once cost exceeds the best complete plan found. See [[Lecture 13 - Query Optimizer Implementation 1]].
**Principle of optimality** — any sub-plan of a truly optimal plan must itself be optimal; licenses branch-and-bound. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Transformation-count timeout** — Cascades bounds search by transformation count, not wall-clock, for reproducibility. See [[Lecture 14 - Query Optimizer Implementation 2]].
**SQL Server's staged Cascades** — normalization → pre-exploration → cost-based search (transformation-budget staged) → engine-specific rules. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Calcite** — Java, pluggable optimizer-as-a-service, multi-dialect; widely adopted. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Orca (GPORCA)** — standalone Cascades optimizer for Greenplum/HAWQ; full search-state dumps + self-validation. See [[Lecture 14 - Query Optimizer Implementation 2]].
**CockroachDB optimizer** — Cascades-based, Go, rules in a DSL transpiled to Go. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Simulated annealing (1987)** — random operator swaps, probabilistic accept/reject; unused today. See [[Lecture 14 - Query Optimizer Implementation 2]].
**GEQO (PostgreSQL)** — genetic-algorithm join-order search, above `geqo_threshold` (default 12 tables). See [[Lecture 14 - Query Optimizer Implementation 2]].
**Uncorrelated vs. correlated subquery** — inner query independent vs. dependent on outer row's values. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Dependent join** — logical-only operator for "cross product where right side depends on left row"; Neumann's 2015 unnesting pushes it down into an ordinary join. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Duplicate-elimination scan** — DISTINCT/GROUP BY-style scan preserving semantics once a dependent join is flattened. See [[Lecture 14 - Query Optimizer Implementation 2]].
**Adaptive query optimization (AQO)** — using runtime-observed data (not just stats) to decide/re-decide a query's plan. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Three AQO categories** — improve future invocations; replan current invocation; bake pivot points into the plan up front. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Reversion-based plan correction** — revert to a historically better plan if the new plan underperforms. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Plan Stitch (Ding et al., VLDB 2018)** — combine sub-plans from multiple historical plans via OR-operator search + bottom-up DP. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Redshift code-fragment caching** — caches compiled query fragments keyed by access pattern, shared across customers. See [[Lecture 15 - Query Optimizer Implementation 3]].
**IBM DB2 LEO** — production feedback-loop optimizer comparing estimated vs. actual cardinalities, updating catalog stats. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Replanning the current invocation** — restart whole plan, or preserve completed work and replan only the remainder. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Apache Quickstep look-ahead information passing** — star-schema Bloom filters on dimension tables before fact-table probing, reorders by sampled selectivity. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Parametric optimization (Volcano project, 1989)** — pre-generate candidate sub-plans + a runtime "choose plan" operator, no optimizer round-trip. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Proactive reoptimization** — parametric switching + bounding boxes on acceptable divergence; falls back to full reoptimization. See [[Lecture 15 - Query Optimizer Implementation 3]].
**Optimizer-as-a-service tension** — decoupled optimizers (Orca, Calcite) make AQO harder since engine/optimizer must co-design switching strategies. See [[Lecture 15 - Query Optimizer Implementation 3]].

## Lectures 17–22 — Real Systems
See [[Lecture 17 - Google BigQuery and Dremel]], [[Lecture 18 - Databricks Photon and Spark SQL]], [[Lecture 19 - Snowflake Data Warehouse Internals]], [[Lecture 20 - DuckDB Embedded Database System]], [[Lecture 21 - Yellowbrick Data Warehouse System]], [[Lecture 22 - Amazon Redshift Data Warehouse System]].

**In-situ data processing** — querying files the DB never ingested/controls, at the cost of native-managed-data performance. See [[Lecture 17 - Google BigQuery and Dremel]].
**Determinism + idempotence** — every task must reproduce identical output with no side effects; makes killing/restarting stragglers safe. See [[Lecture 17 - Google BigQuery and Dremel]].
**Coordinator (root)** — builds the logical plan, one batched catalog lookup up front, hands work to the scheduler. See [[Lecture 17 - Google BigQuery and Dremel]].
**Stage** — division of the logical plan, roughly a pipeline, containing many parallel tasks. See [[Lecture 17 - Google BigQuery and Dremel]].
**In-memory shuffle service** — dedicated horizontally-scaled KV store every stage writes to/reads from, not direct worker-to-worker. See [[Lecture 17 - Google BigQuery and Dremel]].
**Shuffle-as-checkpoint / "save point"** — shuffle boundary gives mid-query fault tolerance, unlike old parallel DBs' full restarts. See [[Lecture 17 - Google BigQuery and Dremel]].
**Stragglers** — tasks slowed by co-located workloads; handled by kill-and-reassign, safe due to idempotence. See [[Lecture 17 - Google BigQuery and Dremel]].
**Adaptive query optimization (Dremel)** — inspect real data volumes at shuffle checkpoints to rescale workers, switch join strategy, or repartition overflow. See [[Lecture 17 - Google BigQuery and Dremel]].
**Rule-based + light cost-based optimizer (BigQuery)** — rule-based always runs; cost-based only activates with real stats (materialized views). See [[Lecture 17 - Google BigQuery and Dremel]].
**Colossus** — Google's GFS-successor distributed file system; BigQuery's external storage layer. See [[Lecture 17 - Google BigQuery and Dremel]].
**Capacitor** — Google's proprietary columnar format, predicate pushdown on compressed data, nested data via def/rep levels. See [[Lecture 17 - Google BigQuery and Dremel]].
**Google SQL / Zeta SQL** — Google's internal SQL dialect, and its failed open-source counterpart. See [[Lecture 17 - Google BigQuery and Dremel]].
**Dremel-descended systems** — Drill, PrestoDB/Trino, Impala, Dremio, Celeborn/Uniffle — partial reimplementations of Dremel's architecture. See [[Lecture 17 - Google BigQuery and Dremel]].
**Photon** — proprietary C++ vectorized operator kernels injected into an unmodified Spark/Catalyst physical plan. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Operator kernels / primitives** — small type-templated precompiled batch functions, like Vectorwise/X100's primitives. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**JNI (Java Native Interface)** — JVM-to-native bridge, ~23-25ns/call, lets Java invoke C++ Photon code via pointers. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Adapter / transition operator** — converts Java row-store data to Photon columnar format and back across the JVM↔C++ boundary. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Catalyst optimizer** — Spark SQL's Cascades-style optimizer with a third physical-to-physical stage to inject Photon operators. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Expression fusion (horizontal fusion)** — combine co-occurring primitives into one fused function, unlike HyPer's vertical pipeline fusion. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Position list** — vector of still-valid tuple offsets; found to outperform bitmap-of-active-rows except near-fully-active cases. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Macro vs. micro adaptivity** — query-level shuffle-boundary replanning vs. within-operator variant switching on observed data. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Overflowing-partition handling (Photon)** — pre-allocate extra partitions, consolidate underutilized ones mid-run. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Delta Lake / Hudi / Iceberg** — ingestion-time services collecting lake statistics as data lands, following Kudu's lead. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Catalog (lakehouse)** — shared metadata/stats store (Hive metastore, AWS Glue) populated by ingestion services. See [[Lecture 18 - Databricks Photon and Spark SQL]].
**Virtual warehouse** — Snowflake's customer-facing compute abstraction, billed as a capacity tier not node count. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Cloud services layer** — Snowflake's front-end: coordinator, scheduler, catalog, optimizer. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Worker-side caching (Snowflake)** — local SSD cache per compute node for intermediate + recently fetched S3 data. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Kill-and-restart failure model** — Snowflake kills and restarts the entire query on any worker failure, not per-task retry. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Work stealing (Snowflake)** — idle workers pull files from falling-behind peers, always re-fetched from S3. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Flexible compute** — farm slow subtrees to other customers' idle nodes; intermediate results route through S3. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Micro-partition** — Snowflake's storage unit, ~50-500MB raw/~16MB compressed, periodically reclustered. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Zone map (Snowflake)** — per-partition per-column min/max, no histograms/sketches, used to prune micro-partitions. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Ingestion-time type inference** — Snowflake infers semi-structured field types at ingest, unlike Dremel/Photon's runtime inference. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Aggregation pushdown (adaptive, Snowflake)** — disabled-by-default partial-aggregation below a join, enabled if volume exceeds cost estimate. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Hybrid tables (Unistore)** — Snowflake's transactional row-store engine, background-compacted into columnar storage. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**FoundationDB catalog** — Snowflake's transactional metadata store, survived Apple's 2015 acquisition via source-access clause. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**TPC-DS benchmark feud** — Databricks vs. Snowflake dispute over counting benchmark data-prep time. See [[Lecture 19 - Snowflake Data Warehouse Internals]].
**Embedded / in-process database** — no standalone daemon; runs inside the host app's address space (DuckDB, modeled on SQLite but for OLAP). See [[Lecture 20 - DuckDB Embedded Database System]].
**MonetDB / MonetDBLite** — DuckDB's direct ancestor; the embeddable MonetDBLite attempt failed, motivating a from-scratch design. See [[Lecture 20 - DuckDB Embedded Database System]].
**Shared-everything architecture (DuckDB)** — no compute/storage separation, opposite of disaggregated cloud warehouses. See [[Lecture 20 - DuckDB Embedded Database System]].
**Push-based execution (DuckDB, vs. pull/Volcano)** — ~2021 switch to centralized morsel-based push scheduler; enables backpressure, scan sharing, async I/O. See [[Lecture 20 - DuckDB Embedded Database System]].
**Morsel-driven parallelism (DuckDB)** — reused from HyPer/Umbra; lets one embedded instance exploit many cores. See [[Lecture 20 - DuckDB Embedded Database System]].
**Unified vector format** — normalizes flat/constant/dictionary vector types into one representation to avoid code-size blowup. See [[Lecture 20 - DuckDB Embedded Database System]].
**dplyr / Ibis integrations** — DataFrame APIs compiling directly into DuckDB's logical plan, not SQL text. See [[Lecture 20 - DuckDB Embedded Database System]].
**Zero-copy Arrow interop** — shared address space lets data move as Arrow buffers with no serialization. See [[Lecture 20 - DuckDB Embedded Database System]].
**DuckDB file format** — proprietary single-file columnar format, 20,000-tuple row groups, more aggressive on-disk compression. See [[Lecture 20 - DuckDB Embedded Database System]].
**Extension ecosystem (DuckDB)** — dynamically-loaded shared objects (ICU, Postgres/SQLite attach, cloud connectors, MotherDuck) keep core binary small. See [[Lecture 20 - DuckDB Embedded Database System]].
**MotherDuck** — cloud product shipping query fragments to a hosted DuckDB instance based on data-transfer-cost comparison. See [[Lecture 20 - DuckDB Embedded Database System]].
**DuckDB Labs** — CWI spin-off doing core open-source engineering and commercial support, distinct from MotherDuck. See [[Lecture 20 - DuckDB Embedded Database System]].
**Database machine / appliance** — abandoned custom hardware (70s-80s) vs. still-viable commodity-hardware appliance model (Yellowbrick started here). See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Write-back cache (not shared-nothing)** — Yellowbrick's cloud arch fetches object-store data into local worker caches as needed. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Transpose operator / early materialization (Yellowbrick)** — converts columnar batches to row format before hash join/inter-worker transfer for L3 cache fit. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Fragment-splitting compilation** — split a plan into fragments so LLVM can compile them in parallel, then dynamically link. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Multi-tenant vs. single-tenant plan caching** — Yellowbrick caches per customer only; Redshift caches across its fleet. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Managed storage (non-Lakehouse)** — Yellowbrick requires data explicitly loaded/managed before querying, no in-situ arbitrary files. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**No adaptive query optimization (Yellowbrick)** — commits fully to the chosen plan, no mid-query adjustment. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Rendezvous (highest random weight) hashing** — hash each file against every worker, rank, assign top-ranked; O(n), simpler than consistent hashing. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Unikernel-style OS avoidance** — minimal boot-time syscalls, then never talk to the OS again. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Custom arena-style memory allocator** — grabs/mlocks nearly all memory at boot, hands out contiguous per-query chunks. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Huge pages (2MB/1GB)** — larger pages reduce TLB misses for large scans; Yellowbrick's 2MB chunks align to this. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Transparent huge pages (THP)** — OS auto-merges pages silently, blocking/invalidating; universally disabled for databases. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Approximate LRU-2 (young/old list) buffer eviction** — two-list scheme (resembles InnoDB) evicting single-touch scan pages faster than plain LRU. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Cooperative, non-preemptive thread scheduling (Yellowbrick)** — 100ms quantum, centrally coordinated, keeps instruction cache resident. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Custom NVMe/NIC drivers + DPDK (Yellowbrick)** — user-space drivers avoiding kernel-space copies. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Custom UDP-based network protocol** — hand-rolled reliable protocol over UDP replacing TCP for worker-to-worker comms. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Per-CPU-thread queue affinity** — sending threads address a specific receiving CPU thread directly, reducing lock contention. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**Custom S3 client (DPDK-based)** — replaces AWS's S3 client, measured ~3x faster. See [[Lecture 21 - Yellowbrick Data Warehouse System]].
**ParAccel** — shared-nothing Postgres fork Amazon licensed (~$20M) as Redshift's direct ancestor; later sold to Actian, discontinued. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Redshift Managed Storage (RMS)** — locally attached SSDs spilling to/from S3; proprietary format, not Parquet/ORC. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Spectrum** — lets Redshift compute query raw Parquet/ORC on S3 directly without loading into RMS. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Athena** — separate AWS service (rebranded Presto) for S3 file querying, Lakehouse-style; not mentioned in the Redshift paper. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Redshift Serverless** — provisioning-free deployment mode, matching BigQuery's long-standing serverless model. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Dual compilation strategy (Redshift)** — both pre-compiled primitives for scan/filter leaves AND full source-to-source C++ compilation. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Software prefetching + circular buffer (Redshift)** — hand-tuned explicit prefetch into cache ahead of need in AVX2 scan kernels. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Adaptive Bloom-filter sizing (Redshift)** — oversize the sideways Bloom filter when the build side spills to disk. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Fleet-wide (multi-tenant) compilation cache (Redshift)** — local per-cluster cache backed by a global cross-customer cache, ~99.95% hit rate. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**AQUA (Advanced Query Accelerator)** — FPGA-based computational-storage pushdown layer (2021), quietly retired ~2022. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Nitro** — AWS's custom hypervisor/hardware platform, now carrying AQUA's former acceleration role via custom silicon. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Query Rewriting Framework (QRF)** — Redshift's DSL for pattern-matching plan shapes and applying one-off rules, atop a stock Postgres optimizer core. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**AZ64** — Amazon's proprietary RMS compression encoding, claimed faster than Snappy, no public documentation. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Innovator's dilemma (as applied here)** — incumbents under-invest in disruptive approaches due to revenue-model disincentives (explains Snowflake/Redshift's market entry). See [[Lecture 22 - Amazon Redshift Data Warehouse System]].
**Commoditized OLAP internals (closing thesis)** — vectorization/push-execution/compilation are now baseline, even in open-source engines; differentiation shifted to UX and optimizer quality. See [[Lecture 22 - Amazon Redshift Data Warehouse System]].

## Cross-cutting techniques — syntax/technique quick reference

| Technique | Appears in | One-line gist |
|---|---|---|
| Radix / blocking partitioning | [[Lecture 9 - Parallel Hash Join Algorithms]] | Histogram + prefix-sum passes precompute offsets for a lock-free write pass |
| Vectorized / SIMD execution | [[Lecture 4 - Query Execution and Processing, Part 1]], [[Lecture 6 - Vectorized Query Execution Using SIMD]], [[Lecture 18 - Databricks Photon and Spark SQL]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Batch-of-tuples processing, exploited via AVX-512/intrinsics or vectorized operator kernels |
| JIT / code compilation | [[Lecture 7 - JIT Query Compilation and Code Generation]], [[Lecture 15 - Query Optimizer Implementation 3]], [[Lecture 21 - Yellowbrick Data Warehouse System]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Generate query-specific native code (transpile or direct-to-IR) to eliminate runtime dispatch |
| Pre-compiled primitives (no JIT) | [[Lecture 7 - JIT Query Compilation and Code Generation]], [[Lecture 18 - Databricks Photon and Spark SQL]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Compile every (op × type) combo at build time, dispatch via function pointer; zero query-time compile cost |
| Consistent / rendezvous hashing | [[Lecture 1 - Modern OLAP Database Systems]], [[Lecture 13 - Distributed Transactions]] (Database Internals), [[Lecture 21 - Yellowbrick Data Warehouse System]] | Minimal data/node reshuffling on cluster resize; Yellowbrick uses the simpler O(n) rendezvous variant |
| Morsel-driven / push-based scheduling | [[Lecture 8 - Query Scheduling and Coordination]], [[Lecture 9 - Parallel Hash Join Algorithms]], [[Lecture 20 - DuckDB Embedded Database System]] | Pool-based, NUMA-aware task queue with work stealing instead of static push assignment |
| Shuffle / exchange / repartition | [[Lecture 5 - Query Execution and Processing, Part 2]], [[Lecture 17 - Google BigQuery and Dremel]], [[Lecture 18 - Databricks Photon and Spark SQL]] | Many-to-many redistribution between pipeline stages; doubles as a fault-tolerance checkpoint in Dremel-style systems |
| Macro/micro adaptive query execution | [[Lecture 15 - Query Optimizer Implementation 3]], [[Lecture 17 - Google BigQuery and Dremel]], [[Lecture 18 - Databricks Photon and Spark SQL]], [[Lecture 19 - Snowflake Data Warehouse Internals]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Use runtime-observed data to rescale workers, switch join strategy, or swap operator variants |
| Sideways information passing (Bloom filters) | [[Lecture 9 - Parallel Hash Join Algorithms]], [[Lecture 15 - Query Optimizer Implementation 3]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Pass a build-side/dimension Bloom filter forward to prune non-matches cheaply before a real lookup |
| Dictionary / lightweight encoding | [[Lecture 2 - Data Formats and Encoding, Part 1]], [[Lecture 3 - Data Formats and Encoding, Part 2]] | Replace frequent/variable values with small fixed-length codes; most broadly effective single encoding |
| Late materialization | [[Lecture 5 - Query Execution and Processing, Part 2]], [[Lecture 21 - Yellowbrick Data Warehouse System]] | Pass tuple IDs/offsets, fetch actual column data only when strictly needed |
| Compilation fragment caching (global/fleet) | [[Lecture 7 - JIT Query Compilation and Code Generation]], [[Lecture 15 - Query Optimizer Implementation 3]], [[Lecture 21 - Yellowbrick Data Warehouse System]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Reuse compiled code fragments across queries/customers since they carry no customer-specific data |

## If you're trying to do X, see technique Y

| If you're trying to... | See... |
|---|---|
| Choose a columnar encoding scheme | [[Lecture 2 - Data Formats and Encoding, Part 1]] and [[Lecture 3 - Data Formats and Encoding, Part 2]] — dictionary/RLE/FOR/FSST/BtrBlocks |
| Speed up a filter/scan | [[Lecture 4 - Query Execution and Processing, Part 1]] through [[Lecture 7 - JIT Query Compilation and Code Generation]] — branchless scans, SIMD compress, selection vectors, JIT fusion |
| Pick a join algorithm | [[Lecture 9 - Parallel Hash Join Algorithms]] and [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] — radix hash join vs. WCOJ for cyclic/graph queries |
| Diagnose a slow query plan | [[Lecture 13 - Query Optimizer Implementation 1]] through [[Lecture 15 - Query Optimizer Implementation 3]] — cost model, memo table, AQO/replanning |
| Handle nested/semi-structured data | [[Lecture 3 - Data Formats and Encoding, Part 2]] (definition/repetition levels) and [[Lecture 17 - Google BigQuery and Dremel]] (Capacitor) |
| Push more computation into hardware/OS | [[Lecture 6 - Vectorized Query Execution Using SIMD]] (SIMD) and [[Lecture 12 - Database Networking Protocols]] (DPDK/RDMA/io_uring/eBPF) and [[Lecture 21 - Yellowbrick Data Warehouse System]] (unikernel-style OS avoidance) |
| Make an opaque UDF optimizer-friendly | [[Lecture 11 - User-Defined Function Optimizations]] — inlining (Froid), batching, decorrelation |
| Reduce client-side data-transfer overhead | [[Lecture 12 - Database Networking Protocols]] — Arrow/ADBC, columnar wire format, compression choice |
| Decide compute/storage separation | [[Lecture 1 - Modern OLAP Database Systems]] (shared-disk vs. shared-nothing) and [[Lecture 20 - DuckDB Embedded Database System]] (shared-everything/embedded) |
| Add mid-query fault tolerance | [[Lecture 17 - Google BigQuery and Dremel]] (shuffle-as-checkpoint) vs. [[Lecture 19 - Snowflake Data Warehouse Internals]] (kill-and-restart) |
| Compare a real system's architecture choices | [[Lecture 17 - Google BigQuery and Dremel]], [[Lecture 18 - Databricks Photon and Spark SQL]], [[Lecture 19 - Snowflake Data Warehouse Internals]], [[Lecture 20 - DuckDB Embedded Database System]], [[Lecture 21 - Yellowbrick Data Warehouse System]], [[Lecture 22 - Amazon Redshift Data Warehouse System]] |
