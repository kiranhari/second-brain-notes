# CMU Intro to Database Systems — Cheat Sheet

Dense, low-prose reference. Every named term/structure/algorithm/protocol from the course, one line each, organized by unit. Full explanation lives at the linked lecture note.

## Foundations

| Term | Definition |
|---|---|
| Relational model | Data = sets of tuples (relations), related by shared values, accessed declaratively — [[Lecture 1 - Relational Model and Algebra]] |
| Relational algebra (σ, π, ⋈, ×, ∪, ∩, −) | Small procedural operator set: select, project, join, product, union, intersect, difference — [[Lecture 1 - Relational Model and Algebra]] |
| Data independence | Logical schema insulated from physical storage changes — [[Lecture 1 - Relational Model and Algebra]] |
| Bag semantics | SQL's default: unordered, duplicates allowed (unlike relational model's sets) — [[Lecture 2 - Modern SQL]] |
| Window function | Per-row aggregate computation without collapsing rows — [[Lecture 2 - Modern SQL]] |
| CTE (WITH) | Named, disposable intermediate query result — [[Lecture 2 - Modern SQL]] |
| LATERAL / CROSS APPLY | Join letting a subquery reference a sibling subquery's output — [[Lecture 2 - Modern SQL]] |
| dbt model | Version-controlled SQL SELECT materialized as table/view with tracked lineage — [[Lecture 2 - Modern SQL]] |

## Storage

| Term | Definition |
|---|---|
| Disk-oriented architecture | Authoritative data on disk; pages staged into memory to operate on — [[Lecture 3 - Database Storage Files Pages Tuples]] |
| Heap file / page directory | Unordered page collection / page-ID → location map — [[Lecture 3 - Database Storage Files Pages Tuples]] |
| Slotted page | Growing slot array + tuple data growing toward each other from opposite ends — [[Lecture 3 - Database Storage Files Pages Tuples]] |
| Record ID (RID) | Logical tuple identifier, typically (page ID, slot number) — [[Lecture 3 - Database Storage Files Pages Tuples]] |
| Overflow page / German strings | Separate page for oversized values / inline prefix to skip pointer-chasing — [[Lecture 3 - Database Storage Files Pages Tuples]] |
| Buffer pool / frame | Pre-allocated memory region of fixed-size page slots — [[Lecture 4 - Memory Management and Buffer Pools]] |
| Page table (buffer pool) | page ID → frame + dirty bit + pin count — [[Lecture 4 - Memory Management and Buffer Pools]] |
| Clock / LRU-K / ARC | Page-replacement policies: cheap approx-LRU / recency+frequency+spike-immune / self-tuning with ghost lists — [[Lecture 4 - Memory Management and Buffer Pools]] |
| Sequential flooding | A full scan evicts genuinely hot pages — [[Lecture 4 - Memory Management and Buffer Pools]] |
| mmap anti-pattern | OS page cache can't know what the DB knows; DBs avoid mmap — [[Lecture 4 - Memory Management and Buffer Pools]] |
| Mem-table / SS-table | In-memory sorted write buffer / immutable sorted on-disk flush target — [[Lecture 5 - Log-Structured Database Storage]] |
| Compaction (leveled / universal) | Background SS-table merge; leveled = read-optimized, universal = write-optimized — [[Lecture 5 - Log-Structured Database Storage]] |
| Write/read/space amplification | The unavoidable LSM tax from repeated re-read/re-write across compactions — [[Lecture 5 - Log-Structured Database Storage]] |
| NSM (row store) / DSM (column store) | All attributes contiguous per tuple / all values contiguous per column — [[Lecture 6 - Column-Store Databases]] |
| PAX | Hybrid: row-group partition, column-organize within each group — what ~99% of real "column stores" actually are — [[Lecture 6 - Column-Store Databases]] |
| RLE / bit-packing / bitmap / delta / dictionary encoding | Five named columnar compression schemes, all enabled by column-domain uniformity — [[Lecture 6 - Column-Store Databases]] |

## Indexes & Auxiliary Structures

| Term | Definition |
|---|---|
| Hash table (3 parts) | Hash function + collision scheme + storage layout, independently chosen — [[Lecture 7 - Database Hash Tables]] |
| Linear probing / cuckoo hashing | Static schemes: scan forward on collision / evict-and-relocate across k hash functions — [[Lecture 7 - Database Hash Tables]] |
| Chained / extendible / linear hashing | Dynamic schemes: bucket chains / directory-doubling split-on-overflow / split-pointer-driven growth — [[Lecture 7 - Database Hash Tables]] |
| Tombstone | "Logically deleted, keep scanning" delete marker — [[Lecture 7 - Database Hash Tables]] |
| B+Tree | Self-balancing ordered tree; values only in leaves; O(log n) — [[Lecture 8 - B+Trees]] |
| Split / steal / merge | Overflow → new node + push up key / underflow → borrow from sibling / underflow → combine nodes — [[Lecture 8 - B+Trees]] |
| Sibling pointers | Same-level links enabling sequential leaf range scans — [[Lecture 8 - B+Trees]] |
| Clustered index | Physical row order matches B+Tree key order — [[Lecture 8 - B+Trees]] |
| Pointer swizzling | Cache a real pointer in place of a page number once pinned — [[Lecture 8 - B+Trees]] |
| Bloom filter | Bit vector + k hashes; no false negatives, tunable false positives, no delete — [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] |
| Skip list | Coin-flip multi-level linked list, ~O(log n) average search — [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] |
| Trie / Radix tree / ART | One-key-char-per-level tree / compressed trie / dynamically-resized-node radix tree — [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] |
| Inverted index / posting list | Term → matching record IDs map / the list itself — [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] |
| IVF / HNSW | Vector-index ANN variants: K-means cluster + centroid lookup / layered proximity graph (skip-list descendant) — [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] |
| Latch | Short, in-memory primitive protecting physical correctness (pointers/bytes); no deadlock detector — [[Lecture 10 - Latching in Data Structures]] |
| Latch crabbing | Hold parent+child, release ancestors once current node is "safe," repeat to leaf — [[Lecture 10 - Latching in Data Structures]] |
| Safe node | Node provably unable to propagate a structural change upward — [[Lecture 10 - Latching in Data Structures]] |
| No-wait / kill-yourself policy | Fail to get a latch → abort, undo, retry from root; never block indefinitely — [[Lecture 10 - Latching in Data Structures]] |

## Query Processing Algorithms

| Term | Definition |
|---|---|
| External merge sort | Sort small in-memory runs, then repeatedly K-way merge — [[Lecture 11 - Sorting and Aggregation Algorithms]] |
| Early / late materialization | Carry full tuple vs. carry only key + RID through a sort/hash/join — [[Lecture 11 - Sorting and Aggregation Algorithms]] |
| Sort-based vs. hash-based aggregation | Piggyback GROUP BY on an existing sort / partition-then-aggregate by hash — [[Lecture 11 - Sorting and Aggregation Algorithms]] |
| Nested loop join (naive / block / index) | Rescan inner per outer tuple / per block / via index probe — [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] |
| Sort-merge join / backtracking | Sort both sides, merge with two cursors; rewind cursor on duplicate keys — [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] |
| Hash join (basic / Grace / hybrid) | Build+probe hash table / partition-then-join when build side overflows / keep one hot partition resident — [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] |
| Bloom join | Pre-filter probe side with a Bloom filter from the build phase — [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] |
| Query plan / pipeline / pipeline breaker | Operator tree / maximal no-stall tuple-flow run / an operator that must consume all input first — [[Lecture 13 - Query Execution Part 1]] |
| Iterator (Volcano) / vectorized / materialization model | Per-tuple next() / fixed-size batch per call / all output in one call — [[Lecture 13 - Query Execution Part 1]] |
| Pull vs. push execution | Root-driven next() calls / scheduler-driven bottom-up execution — [[Lecture 13 - Query Execution Part 1]] |
| Zone map (SMA) | Per-block min/max used to skip non-matching blocks — [[Lecture 13 - Query Execution Part 1]] |
| Halloween problem | A scan re-modifies the same logical tuple after an update moves it — [[Lecture 13 - Query Execution Part 1]] |
| Process-per-worker / thread-per-worker | Fork a full OS process per connection / shared-address-space thread (modern default) — [[Lecture 14 - Parallel Query Engine Architectures]] |
| Inter- vs. intra-query / intra- vs. inter-operator parallelism | Different queries concurrently / one query split; same op on partitions / different ops pipelined — [[Lecture 14 - Parallel Query Engine Architectures]] |
| Exchange operator | Implementation-only gather/distribute/repartition coordinator, no relational-algebra counterpart — [[Lecture 14 - Parallel Query Engine Architectures]] |

## Query Optimization

| Term | Definition |
|---|---|
| Logical plan / physical plan | What a query wants / concrete executable operators — [[Lecture 15 - Database Query Optimizers Part 1]] |
| Predicate / projection pushdown | Move filters / drop unneeded columns as early as possible — [[Lecture 15 - Database Query Optimizers Part 1]] |
| SARGable | Predicate shape matches what an available index can directly serve — [[Lecture 15 - Database Query Optimizers Part 1]] |
| Heuristic (rule-based) vs. cost-based optimization | Always-correct static rewrites, no stats needed / stats-driven search for NP-hard choices like join order — [[Lecture 15 - Database Query Optimizers Part 1]] |
| Left-deep vs. bushy join tree | Always attach one more base table / join two intermediate results — [[Lecture 15 - Database Query Optimizers Part 1]] |
| Bottom-up (System R DP) vs. top-down (Cascades) search | Build from leaves upward with per-level pruning / search from goal downward with branch-and-bound — [[Lecture 16 - Query Optimization Part 2]] |
| Histogram (equi-width / equi-depth / N-biased) | Per-bucket counts; equal-range buckets / equal-count buckets / exact-top-N + catchall — [[Lecture 16 - Query Optimization Part 2]] |
| Uniformity / independence assumptions | Every bucket value equally likely / predicates' selectivities uncorrelated — the two false assumptions every cost model relies on — [[Lecture 16 - Query Optimization Part 2]] |
| Join cardinality formula | (N_R × N_S) / max(V(A,R), V(A,S)) — [[Lecture 16 - Query Optimization Part 2]] |
| Adaptive query processing | Runtime detection of bad estimates; switch strategy or re-optimize mid-execution — [[Lecture 16 - Query Optimization Part 2]] |

## Concurrency Control

| Term | Definition |
|---|---|
| ACID | Atomicity, Consistency, Isolation, Durability — [[Lecture 17 - Concurrency Control Theory]] |
| Conflict serializability / precedence graph | Equivalent-conflict-order-to-some-serial-schedule / cycle test that verifies it — [[Lecture 17 - Concurrency Control Theory]] |
| Dirty read / unrepeatable read / lost update / phantom read | Write-read / read-write / write-write / range-insert-or-delete anomalies — [[Lecture 17 - Concurrency Control Theory]] |
| Two-phase locking (2PL) | Growing phase (acquire only) then shrinking phase (release only) — [[Lecture 18 - Transactions with Two-Phase Locking]] |
| Strong strict (rigorous) 2PL | All locks held to commit/abort; no cascading aborts — what real systems implement — [[Lecture 18 - Transactions with Two-Phase Locking]] |
| Deadlock detection / prevention (Wait-Die, Wound-Wait) | Waits-for cycle check + victim / timestamp rule that makes cycles impossible — [[Lecture 18 - Transactions with Two-Phase Locking]] |
| Intention lock (IS/IX/SIX) | Hierarchy-level hint describing lower-level lock activity without traversal — [[Lecture 18 - Transactions with Two-Phase Locking]] |
| Timestamp ordering (T/O) | Per-object W-TS/R-TS metadata enforcing a serializable order without locks — [[Lecture 19 - Timestamp Ordering Concurrency Control]] |
| Optimistic Concurrency Control (OCC) | Private workspace → validate at commit → install — [[Lecture 19 - Timestamp Ordering Concurrency Control]] |
| Gap lock / key-range lock / predicate locking | Lock the space between keys / key + adjacent gap / abstract predicate-space regions (impractical) — [[Lecture 19 - Timestamp Ordering Concurrency Control]] |
| MVCC | Multiple tagged physical versions per tuple; orthogonal to 2PL/OCC/T-O, not a replacement — [[Lecture 20 - MVCC Multi-Version Concurrency Control]] |
| Snapshot isolation / write skew | See only pre-start-committed updates / an anomaly SI permits that 2PL cannot — [[Lecture 20 - MVCC Multi-Version Concurrency Control]] |
| Append-only / time-travel / delta version storage | Full copy in main table / old copies moved out / only diffs stored (best) — [[Lecture 20 - MVCC Multi-Version Concurrency Control]] |
| GC watermark | Smallest active-transaction timestamp; below it is reclaimable — [[Lecture 20 - MVCC Multi-Version Concurrency Control]] |

## Recovery

| Term | Definition |
|---|---|
| Steal/no-steal, force/no-force | May dirty pages hit disk pre-commit? / must all dirty pages flush at commit? — [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] |
| Shadow paging | Copy-on-write pages + atomic master-pointer flip on commit — [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] |
| Write-ahead logging (WAL) / write-ahead rule | Append-only change log / log record must hit disk before its data page — [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] |
| Physical / logical / physiological logging | Byte-level diff / replay the statement / page+slot+description hybrid (what real systems use) — [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] |
| Group commit | Batch many transactions' log flushes into one periodic flush — [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] |
| ARIES | Three fixed phases: analysis, redo (everything), undo (losers only) — [[Lecture 22 - Database Crash Recovery]] |
| LSN / pageLSN / flushedLSN / recLSN / lastLSN | Global monotonic log ID / per-page latest-mod LSN / on-disk boundary / DPT oldest-mod LSN / per-txn latest LSN — [[Lecture 22 - Database Crash Recovery]] |
| CLR (compensation log record) | Logs the reversal of a change during undo, so a second crash is itself recoverable — [[Lecture 22 - Database Crash Recovery]] |
| Fuzzy checkpoint / ATT / DPT | Non-blocking checkpoint / active-transaction snapshot / dirty-page snapshot — [[Lecture 22 - Database Crash Recovery]] |

## Distributed

| Term | Definition |
|---|---|
| Shared-nothing / shared-disk | Each node owns its own CPU/mem/disk / nodes share one storage device (e.g. S3) — [[Lecture 23 - Distributed Databases Part 1]] |
| Hash / range / consistent / rendezvous partitioning | mod-N assignment / contiguous ranges / circular keyspace / highest-score-per-key-node — [[Lecture 23 - Distributed Databases Part 1]] |
| Primary-replica / multi-primary replication | One writer propagates to replicas / any node writes, conflicts need resolution — [[Lecture 23 - Distributed Databases Part 1]] |
| Synchronous / asynchronous replication | Wait for replica ack before commit / commit immediately, propagate after — [[Lecture 23 - Distributed Databases Part 1]] |
| Two-phase commit (2PC) | Prepare-vote then commit/abort; unanimous, blocks on one down node — [[Lecture 24 - Distributed Databases Part 2]] |
| Paxos / Multi-Paxos / Raft | Majority-quorum consensus / + stable elected leader / simplified, more understandable reformulation — [[Lecture 24 - Distributed Databases Part 2]] |
| CAP theorem / PACELC | Pick 2 of Consistency/Availability/Partition-tolerance / + latency-consistency trade-off even without a partition — [[Lecture 24 - Distributed Databases Part 2]] |
| Replicated / partitioned / broadcast / shuffle join | No movement (full replica) / no movement (aligned partitions) / copy small table / repartition both tables — [[Lecture 24 - Distributed Databases Part 2]] |

## Industry Capstone

| Term | Definition |
|---|---|
| Branchless scan code | Always compute, conditionally advance output pointer — avoids branch misprediction — [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] |
| SIMD / selection vector | One instruction, many packed values / offset array marking which tuples passed so far — [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] |
| JIT compilation vs. pre-compiled primitives | Compile plan to machine code at runtime / stitch pre-built compiled functions together — [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] |
| ClickHouse sparse index / granule | Index only first row per 8,192-row block / that fixed-size scan block — [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] |
| NOT IN / NULL three-way divergence | NOT IN, NOT EXISTS, EXCEPT agree on NULL-free data, diverge once NULLs appear — [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] |

## Quick lookup: "I'm trying to do X"

| If you're trying to… | See technique | In lecture |
|---|---|---|
| Choose a join algorithm | Hash join by default; sort-merge if already sorted; index nested loop if an index exists | [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] |
| Pick an isolation level | Check what your DB actually defaults to (most don't default to serializable) vs. snapshot isolation's write-skew risk | [[Lecture 19 - Timestamp Ordering Concurrency Control]], [[Lecture 20 - MVCC Multi-Version Concurrency Control]] |
| Diagnose slow OLAP scans | Column store + compression + vectorized/SIMD execution; check zone maps / sparse indexes are being used | [[Lecture 6 - Column-Store Databases]], [[Lecture 13 - Query Execution Part 1]], [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] |
| Diagnose slow point lookups after switching to OLAP storage | Row store / B+Tree beats column store for point queries — check if you need HTAP, not pure OLAP | [[Lecture 5 - Log-Structured Database Storage]], [[Lecture 6 - Column-Store Databases]] |
| Debug why EXPLAIN's row estimate is wrong | Correlated columns break the independence assumption; check for `geqo_threshold`-style cliffs | [[Lecture 16 - Query Optimization Part 2]] |
| Fix a query an index "should" be using but isn't | Check SARGability — casts, function wraps, `col + 0`-style rewrites silently disable index use | [[Lecture 15 - Database Query Optimizers Part 1]] |
| Design a sharding scheme | Hash for equality lookups, range for range queries, consistent/rendezvous hashing to minimize churn on resize | [[Lecture 23 - Distributed Databases Part 1]] |
| Choose between 2PC and a consensus protocol | 2PC is a degenerate (unanimous, N=all) case of Paxos; use Raft/Paxos for availability under node failure | [[Lecture 24 - Distributed Databases Part 2]] |
| Build approximate set-membership / typo-tolerant search | Bloom filter (membership) vs. inverted index + n-grams (fuzzy keyword) vs. vector index (semantic) — not interchangeable | [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] |
| Avoid cascading aborts under locking | Use strong strict 2PL (all locks held to commit) and a consistent lock-acquisition order everywhere | [[Lecture 18 - Transactions with Two-Phase Locking]] |
| Make crash recovery provably correct after a second crash mid-recovery | ARIES's CLRs + idempotent 3-phase structure (analysis/redo/undo) handle this with no special case | [[Lecture 22 - Database Crash Recovery]] |
