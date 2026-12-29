---
title: "CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards"
tags: [flashcards, spaced-repetition, database-systems]
---

# CMU Advanced Database Systems (15-721, Spring 2024) — Flashcards

Spaced-repetition deck for this course, written for the community plugin **Obsidian Spaced Repetition** (`st3v3nmw/obsidian-spaced-repetition`). Install it yourself via Settings → Community plugins → browse → "Spaced Repetition" — this file is plain Markdown and works for manual review with or without the plugin.

Card syntax: `Question::Answer` (basic), `Question:::Answer` (reversed), or a multi-line block ending in a line containing only `?`. Each card below is tagged `#flashcards/cmu-adb/lecN` so the plugin can treat each lecture as a sub-deck.

## Lecture 0 — Course Overview and Logistics
No cards — pure logistics lecture, no technical claims to test. See [[Lecture 0 - Course Overview and Logistics]].

## Lecture 1 — Modern OLAP Database Systems
Tag: `#flashcards/cmu-adb/lec1` — see [[Lecture 1 - Modern OLAP Database Systems]].

What architectural era preceded specialized data warehouses, where analytical queries ran directly on operational row-store systems?::The monolithic, centralized-storage era (e.g., early Postgres/row-store systems) — the database fully controlled both storage and execution. #flashcards/cmu-adb/lec1

A ==data cube== required what two things to stay up to date, per the lecture?:::An administrator had to define it, and a human had to manually trigger refreshes (e.g., a cron job) — it was not automatic. #flashcards/cmu-adb/lec1

Name three real systems the lecture identifies as Postgres forks.::Redshift (via ParAccel), Vertica, and Greenplum. #flashcards/cmu-adb/lec1

What is the key structural difference between a data lake and a Lakehouse, per the lecture?::A data lake requires someone to separately register written files with a catalog; a Lakehouse unifies ingestion and catalog bookkeeping into one front end. #flashcards/cmu-adb/lec1

In the lecture's six-part architecture diagram, which component resolves table/column names against the catalog and rewrites queries into canonical form?::The binder (part of the planner). #flashcards/cmu-adb/lec1

Why does the lecture insist the execution engine — not the planner or I/O service — owns knowledge of scanned file contents?::To avoid duplicating scanning/parsing logic across multiple components, which would risk the components silently diverging over time. #flashcards/cmu-adb/lec1

What does Snowflake use to implement its catalog, and what does this illustrate?::FoundationDB, an entirely separate transactional database — illustrating that the catalog is a genuinely hard sub-problem requiring real transactional guarantees. #flashcards/cmu-adb/lec1

Per the lecture, is shared-disk architecture's dominance explained by raw performance or by something else?::By operational/engineering economics — Pavlo explicitly says shared-nothing "potentially is faster"; shared-disk wins on flexibility, inherited vendor improvements, and avoided replication engineering. #flashcards/cmu-adb/lec1

Why can't persistent data in an object store like S3 be updated in place?::S3 objects are immutable — any change requires rewriting the entire object, driving log-structured append/compact storage designs. #flashcards/cmu-adb/lec1

What does the lecture say about reusing ==intermediate query results== across different (separate) queries?::No known system does this, because it's functionally equivalent to defining a materialized view. #flashcards/cmu-adb/lec1

What tradeoff does the lecture name for predicate pushdown (e.g., S3 Select) vs. local caching?::If the same data block is reused across many queries with different predicates, repeated pushdown can cost more than fetching once and caching locally. #flashcards/cmu-adb/lec1

What did Yellowbrick do after converting from a shared-nothing appliance to a cloud shared-disk architecture and finding the object store too slow?::Rewrote large parts of their storage-access stack themselves — a custom S3 client over Intel DPDK and a custom UDP-based network protocol. #flashcards/cmu-adb/lec1

## Lecture 8 — Query Scheduling and Coordination
Tag: `#flashcards/cmu-adb/lec8` — see [[Lecture 8 - Query Scheduling and Coordination]].

In this lecture's terminology, what is the difference between an "operator instance," a "task," and a "task set"?::An operator instance is one operator invocation on part of the data; a task bundles multiple operator instances (typically same pipeline) for one worker; a task set is the full collection of tasks for one query. #flashcards/cmu-adb/lec8

Why does the lecture say a database system should do its own scheduling rather than rely on the OS?::The OS scheduler has no knowledge of operator dependencies, data locality (NUMA), or per-query latency sensitivity — information only the database itself has. #flashcards/cmu-adb/lec8

What are the lecture's four scheduler design goals?::Throughput, fairness (no starvation), responsiveness/low tail latency (especially for short queries), and low scheduling overhead. #flashcards/cmu-adb/lec8

Push-based vs. pool-based task assignment — which does the lecture say "everyone" ends up choosing, and why?::Pool-based (pull): workers pull from a shared queue themselves, which distributes scheduling logic across workers and tolerates worker failure better than a central dispatcher tracking every worker's state. #flashcards/cmu-adb/lec8

Why does HyPer's morsel-driven design turn off hyperthreading?::For CPU-bound, cache-conscious workloads, a second hyperthread mostly adds contention for the same core's cache/pipeline rather than filling genuinely idle cycles. #flashcards/cmu-adb/lec8

What is a "morsel" in HyPer's scheduler, and roughly how large was it in the original 2014 paper?::A chunk of table data (conceptually like a Parquet row group) assigned one-to-one with a task; the paper used about 100,000 tuples per morsel. #flashcards/cmu-adb/lec8

Name two weaknesses of HyPer's morsel scheduler that the lecture flags explicitly.::(1) The lock-free global hash table's synchronization cost is hand-waved in the paper; (2) every tuple in a morsel is assumed equal cost to process, and there's no query priority/QoS mechanism. #flashcards/cmu-adb/lec8

What is the "straggler problem" in static scheduling, per the lecture?::If data/predicate selectivity is uneven, one statically-assigned task runs far longer than the others, and because of pipeline dependency barriers, every other worker must stall waiting for it before the next stage can start. #flashcards/cmu-adb/lec8

## Lecture 9 — Parallel Hash Join Algorithms
Tag: `#flashcards/cmu-adb/lec9` — see [[Lecture 9 - Parallel Hash Join Algorithms]].

Why does the lecture say hash join is preferred over sort-merge join in almost every real case?::Hash join wins "99 times out of 100" — sort-merge only wins when the data already happens to be sorted on the join key, which is rare in a lakehouse/data-lake setting. #flashcards/cmu-adb/lec9

What are the three phases of a hash join, and which one is optional?::Partition (optional), build (construct a hash table from the build-side relation), probe (look up probe-side tuples and materialize matches). #flashcards/cmu-adb/lec9

What is the difference between "hardware-oblivious" and "hardware-conscious" algorithm design, per the lecture?::Hardware-oblivious ignores concrete hardware specifics (cache size, NUMA layout) for portability; hardware-conscious explicitly tunes to them for speed, at the cost of needing re-tuning as hardware changes. #flashcards/cmu-adb/lec9

What extra cost does private (per-core) non-blocking partitioning pay that shared (global) partitioning avoids?::A second consolidation pass merging every core's mini-partitions into final partitions, which can cross NUMA regions — shared partitioning avoids this but pays latch contention on every write instead. #flashcards/cmu-adb/lec9

What do the histogram and prefix-sum passes accomplish in radix partitioning?::They precompute every tuple's exact final write offset ahead of time, so the actual write pass needs zero cross-thread synchronization. #flashcards/cmu-adb/lec9

What is a "software write-combine buffer" in the partitioning step, and why doesn't it reintroduce a consolidation-pass cost?::A small thread-local buffer batching several tuples before flushing to their (already precomputed, unique) remote destination — it only amortizes writes to an already-determined final location, unlike private partitioning's genuinely separate merge-many-cores-into-one pass. #flashcards/cmu-adb/lec9

What trick does HyPer use with the unused bits of a 64-bit pointer?::x86-64 hardware only uses 48 of the 64 bits in a pointer; HyPer stores a 16-bit Bloom filter for that bucket's chain in the unused upper bits, since the pointer is already being read into cache anyway. #flashcards/cmu-adb/lec9

How does Robin Hood hashing decide whether an incoming key steals a resident key's slot?::It compares distances from each key's ideal slot; the incoming key steals the slot only if its own current distance exceeds the resident key's distance — "stealing from the rich to give to the poor." #flashcards/cmu-adb/lec9

What did the lecture say happened when QuestDB and InfluxDB reportedly tried Robin Hood hashing in production?::Both reportedly found it made performance worse in practice and reversed the change, despite published academic benchmarks (Saarland, Umbra) reporting it as an improvement. #flashcards/cmu-adb/lec9

What does Hopscotch hashing add on top of Robin Hood hashing's idea?::It bounds how far any entry can move using fixed, cache-line-sized neighborhoods, declaring the table "full" (triggering a resize) if no room exists within a neighborhood, even if free slots exist elsewhere. #flashcards/cmu-adb/lec9

What guarantee does cuckoo hashing provide, and at what cost?::Guaranteed O(1) lookups — exactly two candidate slots, via two independent hash functions — at the cost of potentially expensive or cycling inserts that require cycle detection and full-table rehashing. #flashcards/cmu-adb/lec9

What is "sideways information passing" in the probe phase?::Passing a Bloom filter built during the build phase over to the probe side, so a cheap filter check can rule out non-matches before a real (more expensive) hash-table lookup. #flashcards/cmu-adb/lec9

Per the lecture's TPC-H Query 19 benchmark, roughly what fraction of total query time does hash join itself consume?::Roughly 10-15% or less — most of the query's time goes to scanning, filtering, and materializing output, not the join itself. #flashcards/cmu-adb/lec9

Why does ClickHouse implement its string hash table as four separate internal tables instead of one generic table?::Bucketing by string length (e.g., 0-8, 9-16, 17-24, >24 bytes) avoids wasting cache locality and hashing efficiency on a one-size-fits-all approach — short strings are handled more cheaply than long ones. #flashcards/cmu-adb/lec9

How does Umbra's scheduler avoid a global queue, per the lecture?::It keeps a global array of pointers to task metadata, but tracks whether a worker needs to recheck it via per-worker thread-local "change" and "return" masks updated with atomic compare-and-swap, instead of locking a shared queue. #flashcards/cmu-adb/lec8

What mechanism does Umbra use to keep long queries from starving short ones while still letting long queries eventually finish?::A stride-scheduling-derived priority decay: a query's priority decays exponentially as it runs, but a globally advancing watermark ensures every query eventually becomes eligible to run again. #flashcards/cmu-adb/lec8

What target duration does Umbra's exponentially-growing morsel size aim for per task, per the lecture?::Roughly one millisecond. #flashcards/cmu-adb/lec8

What did SAP HANA's experiments reportedly find about work stealing on very large, many-socket machines, per the lecture?::That disabling work stealing entirely performed better at very large socket counts — the opposite of HyPer's smaller-machine assumption that stealing always helps. #flashcards/cmu-adb/lec8

What distinguishes a "hard queue" from a "soft queue" in the SAP HANA scheduler design the lecture describes?::Hard-queue tasks must run on a specific socket/NUMA region and cannot be stolen (e.g., region-local garbage collection); soft-queue tasks are stealable, similar to HyPer's model. #flashcards/cmu-adb/lec8

What is SQLOS, and what kind of thread scheduling does it implement inside SQL Server?::An abstraction layer (built 2006) hiding hardware/OS differences from the database; it implements non-preemptive (cooperative) scheduling, where operator code must explicitly yield at safe points (e.g., a 4ms quantum check). #flashcards/cmu-adb/lec8

What extra capability does a SQLOS-style cooperative yield have that an ordinary OS thread yield does not, per the lecture?::It can yield with a specific wait condition attached (e.g., "don't reschedule me until this lock is available"), giving the database precise control over exactly when a stalled task resumes. #flashcards/cmu-adb/lec8

What advantage does a DAG-shaped query plan have over a tree-shaped one (e.g., DataFusion's)?::A DAG lets one computed sub-result feed two or more downstream consumers; a tree (one parent per node) cannot represent that reuse — relevant for nested queries/CTEs. #flashcards/cmu-adb/lec1

What technique does Snowflake use to avoid reshuffling all data-to-node assignments when scaling compute, per the lecture?::Consistent hashing — only a fraction of keys (close to 1/new_node_count) need reassignment, unlike naive hash % N partitioning. #flashcards/cmu-adb/lec1

What is the practical difference between Kubernetes and the "coordinator" an OLAP system needs, per the lecture?::Kubernetes only knows whether a pod process is alive; the database system must build its own tracking of worker execution stage and data volumes. #flashcards/cmu-adb/lec1

## Lecture 2 — Data Formats and Encoding, Part 1
#flashcards/cmu-adb/lec2

Why doesn't OLAP typically need a B+tree for its primary access pattern?::OLAP's primary access pattern is sequential scans for aggregate information, not finding individual tuples, which is what B+trees are optimized for. #flashcards/cmu-adb/lec2

What is the core structural difference between NSM and DSM?::NSM (row store) stores all of a tuple's attributes contiguously; DSM (pure column store) stores each attribute's values contiguously across tuples. #flashcards/cmu-adb/lec2

Why must DSM column values be fixed-length?::So the system can compute offsets with simple arithmetic to jump directly to a given row's value across separate column files. #flashcards/cmu-adb/lec2

What does ==PAX== add on top of pure DSM, and who invented it?:::PAX reintroduces tuple-level spatial locality by grouping tuples into row groups and laying out each row group's data by column within the group; invented by Natassa Ailamaki (2002 paper, taught 15-721 before Pavlo). #flashcards/cmu-adb/lec2

What is the Parquet term for a single column's data within one row group? What's the ORC term for the same thing?::Parquet: column chunk. ORC: stripe. #flashcards/cmu-adb/lec2

Why do Parquet/ORC store file metadata (the footer) at the end of the file rather than the beginning?::The metadata's final size isn't known until all data is written, and the underlying append-only file systems (HDFS/S3) don't support in-place updates to already-written bytes. #flashcards/cmu-adb/lec2

How does a reader find the footer in a Parquet/ORC file?::The last 32 bits of the file encode the length of the footer; read that, then seek back that many bytes. #flashcards/cmu-adb/lec2

Define the difference between an index and a filter, per the lecture.::An index tells you where something is (with a location); a filter only tells you whether something could exist or definitely doesn't, with no location. #flashcards/cmu-adb/lec2

What guarantee does a ==Bloom filter== give, and what can go wrong?:::No false negatives (guaranteed), but false positives are possible. #flashcards/cmu-adb/lec2

What is dictionary encoding's single biggest counterintuitive finding in this lecture?::It's effective for all data types, not just strings — floats and ints (e.g. ML model weights) often compress well via dictionary coding too. #flashcards/cmu-adb/lec2

At what dictionary size does Parquet stop dictionary-encoding a column chunk and fall back to plain encoding?::1 megabyte. #flashcards/cmu-adb/lec2

What RLE run-length threshold does ORC use vs. Parquet?::ORC: 3 or more repeated values. Parquet: 8 or more repeated values. #flashcards/cmu-adb/lec2

Why did the lecture's real-data study find Parquet faster than ORC on queries, despite ORC sometimes compressing better?::ORC's four candidate encoding schemes per chunk require runtime branching to pick the active scheme, and that branching causes CPU branch mispredictions on modern superscalar hardware, outweighing ORC's compression advantage. #flashcards/cmu-adb/lec2

Why did block compression (Snappy/Zstandard) make sense in 2013 but arguably not now, per the lecture?::In 2013 disk/network were the bottleneck so trading CPU for smaller I/O made sense; now CPU is the comparatively scarcer resource, and block-compressed data is opaque (must fully decompress before any access). #flashcards/cmu-adb/lec2

What file format does the lecture cite as exposing its dictionary to the query engine for predicate pushdown, unlike Parquet/ORC?::Google's Artus format (built for YouTube's Procella system). #flashcards/cmu-adb/lec2

What are the two competing techniques for storing nested/semi-structured data as columns?::Record shredding (Dremel's approach: separate column per nesting level plus repetition/definition columns) and length-and-presence encoding (ORC-style: presence flag plus blank space for missing values). #flashcards/cmu-adb/lec2

## Lecture 4 — Query Execution and Processing, Part 1
See [[Lecture 4 - Query Execution and Processing, Part 1]]. Tag: `#flashcards/cmu-adb/lec4`

What are the three hardware optimization goals for query execution, in the order the lecture names them? #flashcards/cmu-adb/lec4::(1) Reduce the number of instructions executed, (2) reduce cycles per instruction via cache/register locality, (3) parallelize execution.

In the iterator (Volcano) model, what does a single `next()` call on an operator return? #flashcards/cmu-adb/lec4::Either a single tuple, or an end-of-file/null marker.

In the materialization model, what does a single `next()` call on an operator return? #flashcards/cmu-adb/lec4::The operator's entire output all at once (could be one row, one column, or the whole table) — never asked for more after that.

In the vectorized model, what does a single `next()`/`next_batch()` call return? #flashcards/cmu-adb/lec4::A batch ("vector") of tuples — not one tuple, not the whole result. Typical batch size ~1024 (MonetDB/X100) to 2048 (DuckDB).

Why is the vectorized model described as "the best of both worlds"? #flashcards/cmu-adb/lec4::It keeps the iterator model's incremental pipelining (so you're never stuck holding a fully materialized result) while drastically cutting the per-tuple function-call overhead of the iterator model by batching calls.

What is a ==pipeline breaker==? #flashcards/cmu-adb/lec4::An operator that must consume all of its child's tuples before it can produce any output — e.g. the build side of a hash join, ORDER BY/sorting, or MIN/MAX aggregation.

What 2005 paper does this lecture treat as seminal for OLAP query execution, and what award did it later win? #flashcards/cmu-adb/lec4::MonetDB/X100: Hyper-Pipelining Query Execution (Boncz, Zukowski, Nes) — won a CIDR test-of-time award.

Trace the corporate lineage from the MonetDB/X100 prototype to a modern cloud product, per the lecture. #flashcards/cmu-adb/lec4::X100 prototype → spun out as startup Vectorwise → acquired by Actian (2010) → rebranded Vector, with cloud version Avalanche.

Which company did Marcin Żukowski found after Vectorwise was acquired by Actian? #flashcards/cmu-adb/lec4::Snowflake.

What two failure modes cause a superscalar CPU's pipeline to stall or be wasted? #flashcards/cmu-adb/lec4::(1) Dependencies, where one instruction needs another's output before it can run; (2) branch misprediction, where a speculatively-executed guessed branch path turns out wrong, forcing a costly pipeline flush and restart.

Why is predicate evaluation during a sequential scan a classic worst case for branch prediction? #flashcards/cmu-adb/lec4::Because whether a WHERE-clause predicate is true or false is data-dependent — there's no exploitable pattern for the predictor to learn in advance, unlike many other branches in a program.

Describe the "branchless scan" rewrite of a range-predicate filter, and why it can be faster despite doing more copying. #flashcards/cmu-adb/lec4::Unconditionally copy every tuple into the output buffer; compute the range predicate as a 0/1 value via ternary/bitwise ops; if 0, overwrite the same slot on the next iteration instead of advancing. It's faster because it's deterministic straight-line code the CPU runs without speculating on a branch at all — no misprediction penalty is possible.

At roughly what predicate selectivity does the branching version of a scan outperform the branchless version, per the lecture's cited benchmark? #flashcards/cmu-adb/lec4::Below roughly 5% selectivity — the branch predictor is almost always correct ("not matching"), so there's little misprediction cost to avoid, and branchless's constant per-row copy cost dominates.

What problem does code specialization (pre-compiled or JIT-generated type-specific operators) solve, using Postgres's numeric-add function as the counter-example? #flashcards/cmu-adb/lec4::It avoids repeated runtime type-dispatch (giant switch statements / nested ifs) per row by generating or selecting exactly the right instructions ahead of time, since the catalog already knows every column's type.

What is the difference between ==pull-based== and ==push-based== control flow? #flashcards/cmu-adb/lec4::Pull: top-down, a parent operator's `next()` call blocks on and recursively invokes its child's `next()`. Push: bottom-up, an external scheduler invokes leaf operators directly, and each operator pushes its output forward to the next one once ready.

Which real system/paper is associated with pioneering push-based execution and JIT query compilation, per the lecture? #flashcards/cmu-adb/lec4::HyPer (and its successor Umbra), from the research group that also co-invented push-based execution in their JIT-compilation paper.

Name two genuine structural advantages of push-based execution the lecture calls out beyond raw speed. #flashcards/cmu-adb/lec4::(1) Naturally supports DAG-shaped query plans (one operator's output pushed to multiple consumers); (2) gives the scheduler full, explicit control over when/where each pipeline runs and where output is routed.

Per the lecture's class discussion, does pull-based or push-based execution have an edge for LIMIT clauses, and why? #flashcards/cmu-adb/lec4::Pull has the edge — a pull-based caller can simply stop calling `next()` once it has enough tuples, whereas a push-based producer may already generate more data in a batch than a downstream LIMIT actually wants.

Why can't the iterator model send up a filtered-out row, but the vectorized model needs an explicit mechanism for it? #flashcards/cmu-adb/lec4::The iterator model only ever handles one tuple at a time, so a non-matching tuple is simply never emitted. The vectorized model moves whole batches at once, so some rows in a batch may fail a predicate while others survive — some way to mark survivors is needed without physically copying/reallocating.

What is a ==selection vector== (a.k.a. position list)? #flashcards/cmu-adb/lec4::A densely packed array of the offsets of tuples within a batch that are still valid/active — e.g. `[1, 3, 4]` if only those offsets survived a predicate.

What is a bitmap mask, and what specific hardware feature can consume it directly? #flashcards/cmu-adb/lec4::A bit array the same length as the batch, one bit per tuple marking valid/invalid. AVX-512 SIMD instructions can take this directly as a lane mask, telling the CPU to skip processing those lanes.

Per the lecture, does current research literature favor selection vectors or bitmaps for representing filtered rows, and what paper is cited? #flashcards/cmu-adb/lec4::Selection vectors (position lists) — cited as the faster approach per the Databricks Photon paper and the instructor's own research.

## Lecture 3 — Data Formats and Encoding, Part 2
#flashcards/cmu-adb/lec3

What does the ==definition level== record for a shredded value in Dremel-style record shredding?::How many optional/repeated fields on the value's path are actually present (non-null) — not the schema's full nominal path depth.

What does the ==repetition level== record for a shredded value?::At which repeated ancestor field (counting from the document root) this value began a new repetition of that field; 0 means the first value in a brand-new record.

Why were Parquet (2011) and ORC (2012) designed to lean on heavyweight block compression (Z-standard, Snappy)?:::Because network and disk were the dominant bottleneck relative to CPU at the time they were designed — not because the choice was ever a mistake in principle.

Name the four properties of Parquet/ORC that make them hostile to SIMD-vectorized scanning.::(1) variable-size encoding runs force branchy decode conditionals; (2) opaque block compression hides data from the DB; (3) Delta/RLE create inter-value dependencies SIMD can't cross; (4) hand-written low-level intrinsics aren't portable across CPU vendors/ISAs.

What is BtrBlocks's core mechanism for choosing an encoding scheme per column chunk?::A greedy algorithm samples ~1% of the chunk (10 locations × 64 contiguous values) and tries every applicable lightweight encoding on the sample, picking the best, at ~2% measured overhead.

Why does BtrBlocks sample 64 *contiguous* values at each of 10 jump points, rather than purely random scattered positions?::Purely scattered sampling would make run-length encoding look artificially bad by missing contiguous runs; grabbing contiguous chunks preserves the continuity needed to fairly evaluate RLE.

What is ==frequency encoding== (as used in BtrBlocks, borrowed from IBM DB2 BLU)?::Factor out a column's single most common value (store it once + a bitmap of its positions), store the remaining values separately, then recursively re-encode the residual.

How does FSST differ from traditional whole-string dictionary encoding?::FSST replaces frequently occurring *substrings* (up to 8 bytes) with single-byte codes, rather than mapping an entire string value to one code — and its symbol table is exposed to the database, unlike an opaque compressor's internals.

Why does FSST's symbol-table construction use a greedy, evict-on-collision hash table instead of linear probing or chaining?::Unconditional overwrite-on-collision requires no probing loop or branch, which keeps the construction process vectorizable with SIMD — probing/chaining inherently need conditionals/loops that SIMD can't express.

What determines whether a roaring-bitmap chunk is stored as a dense bitmap vs. a sparse 16-bit-integer array?::Whether the number of set positions within that chunk crosses a density threshold (4,096 in the lecture's example) — below it, a sparse array; above it, a dense bitmap.

How does a roaring bitmap differ from a Bloom filter?::A roaring bitmap gives an exact yes/no set-membership answer with no false positives, at the cost of real (if compressed) storage; a Bloom filter is probabilistic and can yield false positives, trading accuracy for a smaller, fixed memory footprint.

Is FastLanes a complete file format like BtrBlocks?:::No — FastLanes is a low-level, SIMD-first tuple-reordering/encoding scheme, not a full file format; it supports the same encodings as BtrBlocks plus delta encoding.

Why is FastLanes free to reorder tuples arbitrarily within a column chunk?::Because the relational model treats a relation as an unordered set — no particular physical tuple order is guaranteed to a query unless it explicitly uses `ORDER BY`.

What SIMD register width does the FastLanes paper's virtual ISA hypothesize, beyond what shipping hardware supports (512-bit AVX-512)?::Up to 1024 bits.

Why can't a run-length-encoded column be decoded directly using SIMD instructions?::Expanding a run of arbitrary length requires a data-dependent loop/branch, which SIMD's fixed-lane, branch-free instruction model cannot express.

What is the core idea of ==bit-slicing==?::Instead of storing each value's bits together, store each *bit position* across all values in the column contiguously (e.g., all values' bit 0 together, all values' bit 1 together, etc.) — an "extreme case of the column store."

What early-exit property does bit-slicing enable for range predicates (e.g. `WHERE zip < 15217`)?::If a tuple's bit is set to 1 at a high-order position where the predicate's corresponding bit is 0, the tuple can be excluded immediately as too large, without inspecting any lower-order bits.

How does bit-slicing make SUM aggregation fast?::Run a population-count (popcount) instruction on each bit slice, multiply by that slice's positional weight (2^k), and sum across slices — much cheaper than scalar per-value addition.

What are the two layouts in Jignesh Patel's BitWeaving (2013), and how do they differ?::Horizontal = row store at the bit level, with one padding "result" bit per tuple to record predicate outcomes using only scalar bitwise instructions; Vertical = closer to pure bit-slicing, built to maximize real SIMD short-circuiting.

What is the lecture's single recurring theme tying shredding, BtrBlocks, FastLanes, and bit-slicing/bit-weaving together?::Logical/physical data independence — none of these physical encoding choices are ever visible to, or require any change from, the SQL-writing application programmer.

## Lecture 10 — Multi-Way Join Algorithms and Worst-Case Optimal Joins
Tag: `#flashcards/cmu-adb/lec10` — see [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]].

When is a binary join the preferred approach, per the lecture?::When the join operator's output is going to be smaller than its inputs. #flashcards/cmu-adb/lec10

What is the core reframing a multi-way join uses compared to a binary join?::Rather than joining whole tables pairwise, compare a single attribute at a time across ALL participating tables at once, synthesizing output only once matches are confirmed. #flashcards/cmu-adb/lec10

What is ==Pavlo's alternative, non-circular definition== of "worst-case optimal join"?:::A join algorithm whose runtime, under the worst possible query/data scenario, is still better than every binary join ordering — not merely matching a self-referential "lower bound" definition. #flashcards/cmu-adb/lec10

What happened to LogicBlox and the people behind it, per the lecture?::LogicBlox (an early Datalog-based commercial system with an early Leapfrog Triejoin implementation) was acquired; key people left and founded RelationalAI, a Julia-based relational system using a newer Leapfrog Triejoin variant. #flashcards/cmu-adb/lec10

What new SQL standard feature does the lecture cite as the practical reason mainstream engines will need efficient worst-case optimal joins?::SQL/PGQ (Property Graph Queries), added to SQL:2023, enabling graph pattern-matching/traversal queries directly in SQL. #flashcards/cmu-adb/lec10

In Leapfrog Triejoin, what does an iterator do when its value is less than the max other iterators are pointing at?::It "leapfrogs" forward — jumps directly to the next value in its own sorted list that is ≥ the current max across all iterators, rather than scanning linearly. #flashcards/cmu-adb/lec10

In the per-table trie structure Leapfrog Triejoin builds, what does each trie level correspond to?::One attribute in the join key — different from a radix/string trie, where levels correspond to character/digit positions. #flashcards/cmu-adb/lec10

What determines the single global order in which attributes are compared across all tables' tries?::The query optimizer fixes one evaluation order ahead of time (analogous to join-table ordering for binary joins) — every table's trie must respect that order even for attributes it lacks. #flashcards/cmu-adb/lec10

Why did Umbra's authors reject EmptyHeaded's nested-hash-table approach for multi-way joins?::Many nested hash-table lookups cause more CPU-cache-thrashing random access and per-lookup collision bookkeeping than one binary join's single, more cache-local hash table. #flashcards/cmu-adb/lec10

What does Umbra's ==hash trie== store in place of raw attribute values, and why?:::64-bit hashes — a cheap first comparison to rule out most non-matches, with a final tuple-level equality check only on an apparent hash match (to catch rare collisions). #flashcards/cmu-adb/lec10

How does Umbra pack extra metadata into a 64-bit pointer, and why is this possible at all?::x86-64 hardware only uses 48 bits for real memory addresses, ignoring the rest — so the remaining 16 bits store a singleton bit, an expansion bit, and a 14-bit chain-length counter. #flashcards/cmu-adb/lec10

What does the "singleton" bit in Umbra's tagged pointers let a traversal do?::Skip a trie level that has exactly one entry via a fast-path pointer straight to the bottom, usable at any depth in the trie. #flashcards/cmu-adb/lec10

What is "lazy trie expansion," and what specific problem does it solve?::Only the root and leaf levels of a trie are populated up front; intermediate levels are built only on first access — solves the memory-pressure problem of fully materializing nested structures for every joined table at once. #flashcards/cmu-adb/lec10

What happened to EmptyHeaded and the original Leapfrog Triejoin, vs. Umbra's lazy hash trie, on the highly-connected Twitter graph benchmark?::The eager approaches timed out trying to fully materialize their nested structures; Umbra's lazily-materializing hash trie completed. #flashcards/cmu-adb/lec10

Per the lecture's own TPC-H-style benchmark discussion, does a multi-way/worst-case-optimal join beat an ordinary binary join on typical, non-blowup-prone workloads?::No — even unfiltered, binary joins outperform multi-way joins on ordinary TPC-H-style workloads; WCOJs only win when intermediate results would otherwise balloon. #flashcards/cmu-adb/lec10

What practical implication follows from WCOJs losing to binary joins on ordinary workloads?::A real system needs BOTH algorithms available, with the optimizer deciding per-join which to use — directly analogous to choosing hash vs. sort-merge vs. nested-loop join. #flashcards/cmu-adb/lec10

What heuristic does the lecture cite as a strong "safe to use a binary join" signal, and what's a counter-signal for preferring a WCOJ instead?::Primary-key/foreign-key joins are a safe binary-join signal (bounded result size); self-joins on edge tables for graph traversals, or joins on non-key attributes, are blow-up-prone signals favoring a WCOJ. #flashcards/cmu-adb/lec10

What is ==factorization==, as described in the lecture's closing DuckDB/CWI section?:::Storing one copy of a repeated tuple plus a counter column (how many times it would have appeared) instead of materializing every duplicate — directly targets the intermediate-blowup problem, but requires every operator to be factorization-aware. #flashcards/cmu-adb/lec10

What did the DuckDB(+SQL/PGQ+WCOJ)-vs-Neo4j benchmark on the LDBC Social Network Benchmark show, per the lecture?::Neo4j was "crushed" (on a log scale) by both the extended DuckDB and by Umbra, despite Neo4j's much larger funding and brand recognition — attributed to relational engines' decades of orthogonal optimizations (vectorization, compression, better joins) that Neo4j's dedicated vertex/edge structures lack. #flashcards/cmu-adb/lec10

In the lecture's closing bonus topic on database profiling, what is the key difference between `perf` and Valgrind's callgrind tool?::`perf` uses low-overhead hardware performance counters (needs root/admin privileges) and runs close to full speed; callgrind is heavyweight software instrumentation that slows the program substantially but needs no special privileges. #flashcards/cmu-adb/lec10

<!-- Subsequent lectures: append a new "## Lecture N — Title" section below this line. Read this file first, then append — do not overwrite existing sections. -->

## Lecture 5 — Query Execution and Processing, Part 2
Tag: `#flashcards/cmu-adb/lec5` — see [[Lecture 5 - Query Execution and Processing, Part 2]].

What is the difference between inter-query and intra-query parallelism?::Inter-query: multiple queries running concurrently, scheduled by a coordinator (often first-come-first-served). Intra-query: one query's own work distributed across multiple concurrent workers. #flashcards/cmu-adb/lec5

Between intra-operator ("horizontal") and inter-operator ("vertical"/pipeline) parallelism, which does the lecture say is far more common?::Intra-operator (horizontal) parallelism. #flashcards/cmu-adb/lec5

What is an ==operator instance==?::One of several independent copies of an operator, each running the same computation on a different chunk/partition of data, with no need to coordinate with other instances while running. #flashcards/cmu-adb/lec5

What is the job of an ==exchange operator==?::Collecting and/or redistributing results across parallel operator instances; it can also act as a pipeline breaker across instances (e.g., nothing can probe until all build-side instances finish). #flashcards/cmu-adb/lec5

Describe the three-way exchange-operator taxonomy (gather / distribute / repartition).::Gather: many workers' outputs combined into one output stream (most common). Distribute: one input fanned out to multiple consumers, can duplicate output. Repartition: many-to-many redistribution, generalizes the other two, used for skew handling and rescaling. #flashcards/cmu-adb/lec5

What do BigQuery, Databricks, and classic Hadoop/MapReduce all call their repartition-style exchange?::Shuffle. #flashcards/cmu-adb/lec5

What concretely motivated Meta to build Velox as a shared, composable execution-engine library?::A survey found 12 different, inconsistent implementations of the substring function across the company (different indexing conventions, null handling, exception behavior). #flashcards/cmu-adb/lec5

What does Velox explicitly NOT provide, that an embedding system must supply itself?::A query optimizer, a SQL parser/front end, a metadata catalog, and a networking/distribution layer. #flashcards/cmu-adb/lec5

What is the difference between ==early== and ==late== materialization?::Early: assemble the full tuple immediately at scan time (cheap for row stores/OLTP, wasteful for wide OLAP tables). Late: pass up only the minimal data (e.g., a tuple ID) needed so far, fetching more attributes later on demand — what nearly all modern OLAP engines do. #flashcards/cmu-adb/lec5

Why is early materialization a reasonable default for OLTP but a poor one for OLAP?::OLTP queries typically touch very few rows, so materializing the whole tuple costs little extra; OLAP queries can touch billions of rows, so passing unneeded columns up the plan wastes enormous bandwidth. #flashcards/cmu-adb/lec5

What is the key structural difference between Apache Arrow and on-disk formats like Parquet/ORC?::Arrow optimizes for efficient sequential scanning/vectorized in-memory processing; Parquet/ORC also optimize for efficient random access to an arbitrary offset without full decode. #flashcards/cmu-adb/lec5

Which two encoding schemes does Arrow support, and which does it deliberately omit (that Parquet/BtrBlocks-style formats use)?::Dictionary encoding and a run-length-encoding variant; it omits delta encoding and heavier bitmap-based schemes. #flashcards/cmu-adb/lec5

Describe the ==German/Umbra-style== short-string storage layout.::A 16-byte fixed-length slot: size and a 4-byte prefix are always stored inline; if the string fits, the rest is stored inline too (no pointer); if not, the remaining bytes hold a pointer to the full string in a separate blob region — but the prefix stays inline either way. #flashcards/cmu-adb/lec5

Why does German/Umbra-style string storage help even for long strings that require a pointer?::Operations that only need to check/match a string's first few characters (e.g., prefix matching) can use the always-inline prefix and skip the pointer dereference entirely, even though the full string lives elsewhere. #flashcards/cmu-adb/lec5

What is ==Substrate==, and how does it differ in scope from Apache Arrow?::An open specification for serializing relational-algebra query plans (not data), meant to decouple a query optimizer from the execution engine that runs the resulting plan — Arrow standardizes in-memory data layout, Substrate standardizes query plan representation. #flashcards/cmu-adb/lec5

Why is naively walking an expression tree once per tuple slow on modern hardware, per the lecture's detailed answer?::Each tree node typically requires a virtual-function-table lookup/indirection to dispatch to the right implementation, and this indirection repeats per tuple across potentially billions of rows. #flashcards/cmu-adb/lec5

What does Velox's default (non-experimental) approach to fast expression evaluation actually do?::Flattens the expression tree and dispatches to pre-compiled, type-specialized function pointers invoked once per BATCH rather than walked once per tuple — amortizing the dispatch cost. #flashcards/cmu-adb/lec5

What is the difference between compiling individual expressions (what Velox/Gandiva do) and holistic query compilation (covered the following week)?::Expression compilation compiles only predicate/function evaluations and can coexist with an otherwise fully interpreted engine; holistic query compilation compiles the entire query plan's control flow. #flashcards/cmu-adb/lec5

Name two compiler-style optimizations Velox applies to expressions even without full machine-code compilation.::Constant folding (compute a repeated constant operation once and substitute the result) and common subexpression elimination (compute an identical repeated sub-tree's result once and reuse it). #flashcards/cmu-adb/lec5

Why does the lecture say full JIT compilation isn't always worth it, even though compiled code runs faster?::Compilation itself has a real cost (e.g., Velox's fork-exec-GCC path can take on the order of seconds); if a query only runs for ~10ms but compiling takes ~500ms, compiling is a net loss. #flashcards/cmu-adb/lec5

List Velox's four adaptive expression-evaluation fast paths described in the lecture.::(1) Predicate reordering — run the more selective/cheaper-tradeoff function first; (2) common prefetching — async-fetch a second needed column while processing the first; (3) not-all-null fast path — skip null-checking logic when a popcount shows zero nulls in the batch; (4) ASCII fast path — skip general UTF-8-aware string logic when a column is observed to be all-ASCII. #flashcards/cmu-adb/lec5

Roughly how much does the ASCII fast path save on some string functions, per the Velox paper's own benchmark, and how much more does buffer reuse add on top?::An order-of-magnitude difference for the ASCII fast path alone; buffer reuse (overwriting the input buffer in place instead of allocating a new one) adds roughly another 25-40% on top. #flashcards/cmu-adb/lec5

What is the most extreme form of adaptive query execution the lecture mentions, and why does Pavlo say almost no production system actually does it?::Aborting the whole query mid-execution and restarting with a different plan when estimates turn out to be badly wrong; almost no production system does this (mostly academic systems), even though the best-vs-worst plan gap can be orders of magnitude. #flashcards/cmu-adb/lec5

## Lecture 6 — Vectorized Query Execution Using SIMD
Tag: `#flashcards/cmu-adb/lec6` — see [[Lecture 6 - Vectorized Query Execution Using SIMD]].

What does SIMD stand for, and which 1960s classification scheme does the term originate from?::Single Instruction, Multiple Data — from Flynn's taxonomy. #flashcards/cmu-adb/lec6

What is the difference between ==horizontal== and ==vertical== vectorization?:::Horizontal reduces all lanes within one SIMD register to a single scalar output (e.g., summation); vertical lines up two or more registers lane-for-lane and operates across corresponding lanes — the technique databases mostly rely on. #flashcards/cmu-adb/lec6

What is the headline new capability AVX-512 (2017) added over prior x86 SIMD extensions?::Dedicated predicate/permutation mask registers (~32) letting the database specify exactly which lanes an operation applies to, without emulating a bitmask in a general-purpose register. #flashcards/cmu-adb/lec6

Why is AVX-512, unlike SSE and AVX2, described as internally fragmented?::AVX-512 is split into separate sub-groups a CPU may support independently, rather than being all-or-nothing like earlier extensions — so code must check actual CPU feature flags for the specific sub-group it needs. #flashcards/cmu-adb/lec6

What does the C99 `restrict` keyword (`__restrict` in C++) tell the compiler, and why does that unblock auto-vectorization?::That a pointer is the only reference to its memory region for its lifetime in the function — removing the aliasing uncertainty that otherwise forces the compiler to conservatively refuse to vectorize. #flashcards/cmu-adb/lec6

What is ==AVX-512 downclocking==?::The CPU reducing its own clock speed when running AVX-512 ("heavy") instructions, which can make overall execution slower despite doing more work per instruction. #flashcards/cmu-adb/lec6

Why does Intel reportedly fuse off AVX-512 entirely on consumer-grade CPUs?::To avoid customers perceiving their system as running slower than it should, due to the downclocking effect. #flashcards/cmu-adb/lec6

What do the SIMD primitives ==compress== and ==expand== do, and how do they relate?::Compress packs only masked-in values densely into the front of an output vector (producing a selection vector); expand is the reverse, spreading a dense vector back out to masked positions — they are inverses of each other. #flashcards/cmu-adb/lec6

What is the difference between SIMD ==scatter== and ==gather==?::Scatter writes each lane's value to an arbitrary memory offset given by an index vector; gather reads from arbitrary offsets given by an index vector into one packed output vector. #flashcards/cmu-adb/lec6

Describe the four-instruction sequence for a branchless vectorized range scan (`key BETWEEN low AND high`).::SIMD compare (key >= low) → SIMD compare (key <= high) → SIMD AND of the two bitmasks → SIMD compress (with a sequential index vector) to produce a dense selection vector of surviving offsets. #flashcards/cmu-adb/lec6

The lecture measured up to a 2.3x isolated speedup from vectorizing hashing, but a much smaller speedup once embedded in a full query. What principle explains the gap?::Amdahl's Law — total speedup is bounded by what fraction of total query time is actually spent in the vectorized code path; most of a full query's time goes to non-vectorizable work (materialization, data movement). #flashcards/cmu-adb/lec6

What problem does Relaxed Operator Fusion (ROF) solve, and how?::Lane underutilization (dead/predicate-failed tuples being carried through expensive downstream computation) — ROF inserts deliberate staging/buffering breakpoints inside a fused pipeline so expensive stages only run once a batch is filled with genuinely live tuples. #flashcards/cmu-adb/lec6

What is the difference between the ==buffered refill== and ==partial refill== vector-refill algorithms?::Buffered refill simply fetches more data into fresh, unused registers without overwriting staged data (simple, little bookkeeping); partial refill spills only dead lanes to the next operator for fresh replacements, tracking per-lane fill state (fine-grained, more bookkeeping-heavy). #flashcards/cmu-adb/lec6

Between horizontal and vertical approaches to vectorized hash-table probing, which does the lecture say is "clearly better" most of the time, and what debugging-relevant side effect does vectorized probing introduce either way?::Vertical is clearly better most of the time; vectorized probing can produce non-deterministic output row ordering across repeated runs on identical data (relationally harmless, but a real debugging/reproducibility annoyance). #flashcards/cmu-adb/lec6

How does the SIMD histogram technique avoid cross-lane increment collisions?::Each SIMD lane gets its own private copy of the full histogram array; lanes always increment into their own private copy, then a final SIMD add sums the per-lane copies together once the batch is processed. #flashcards/cmu-adb/lec6

## Lecture 7 — JIT Query Compilation and Code Generation
Tag: `#flashcards/cmu-adb/lec7` — see [[Lecture 7 - JIT Query Compilation and Code Generation]].

What 2011 Microsoft paper observation motivates the entire code-specialization discussion in this lecture?::To run a database 10x faster requires executing roughly 90% fewer instructions than before; 100x faster requires ~99% fewer — no compiler flag achieves this, only careful engineering and code specialization. #flashcards/cmu-adb/lec7

What is ==code specialization==, as this lecture defines it?::Hardcoding a program that does exactly and only what a specific query plan needs, eliminating runtime type/operator dispatch — possible because SQL is declarative and the catalog makes all types/schemas known ahead of time. #flashcards/cmu-adb/lec7

What are the two main approaches to code generation this lecture distinguishes?:::Transpilation (source-to-source: generate C/C++, run an off-the-shelf compiler) and direct-to-IR JIT compilation (generate a low-level IR like LLVM IR, feed it to an embedded compiler). #flashcards/cmu-adb/lec7

What does HIQUE actually do when a query arrives?::Generates C++ source code, forks/execs GCC to compile it into a shared object, then links that shared object into the running database process at runtime. #flashcards/cmu-adb/lec7

What is the single biggest problem with HIQUE's approach, per the lecture?::Compilation is slow — forking a general-purpose compiler process incurs config-reading, library-path resolution, and memory-allocation overhead it wasn't designed to skip when run in a query's critical path. #flashcards/cmu-adb/lec7

Why did HIQUE's generated C++ code actually outperform a hand-optimized implementation written by a grad student?::The code-generation component only needs to be built once and can bake in every known optimization trick, whereas hand-optimizing each query individually requires redoing that work per query — yielding fewer branch mispredictions, less memory allocation, and more effective inlining. #flashcards/cmu-adb/lec7

What two ideas does the HyPer (2011) paper introduce together, which the lecture warns are easy to mistakenly treat as inseparable?::LLVM-IR-based code compilation, and push-based execution with operator/code fusion — the lecture stresses these are compatible, not mutually required, techniques. #flashcards/cmu-adb/lec7

According to the lecture, how does compilation time scale with query characteristics in HyPer's own observation?::Super-linearly with query complexity (number of joins, aggregations, predicates) — largely independent of data volume. #flashcards/cmu-adb/lec7

What was the Tableau/PG Admin anecdote about HyPer, and what caused it?::After Tableau acquired HyPer, users connecting via PG Admin experienced ~20-second pauses, because PG Admin's catalog-enumeration queries had to be fully compiled by HyPer before running — unlike native Postgres, which responds instantly. #flashcards/cmu-adb/lec7

What is ==adaptive execution== (HyPer's 2018 follow-up), and what problem does it solve?::Immediately interpret a custom bytecode form of the generated IR so the query starts right away, while compiling progressively more optimized machine code (`-O0`, then `-O2`) in the background, swapping in whichever tier is ready at the next task/pipeline boundary — solves the compilation-latency problem without sacrificing eventual peak performance. #flashcards/cmu-adb/lec7

What is Vectorwise's strategy for avoiding query-time compilation entirely?::Pre-generate and pre-compile every (operation × data type) combination ahead of time, at build time, shipped in the binary; at runtime, select the right pre-built function pointer and amortize its call cost across a batch of tuples. #flashcards/cmu-adb/lec7

What is distinctive about Redshift's compiled-code cache?::It is a single cache shared globally across every Redshift database in all of AWS (not per-customer) — ~99.95% global hit rate, ~85% local hit rate — safe to share because generated C++ fragments carry no customer-specific data. #flashcards/cmu-adb/lec7

Why was System R's (1970s) code-generation component, which compiled to IBM System/370 assembly, not carried over into DB2/SQL-DS?::Constant internal API churn in the still-evolving System R kept breaking the hand-generated assembly code, and failures were extremely hard to trace back to their cause — an unsustainable engineering/debugging burden. #flashcards/cmu-adb/lec7

Why does SQLite compile queries into opcodes for a custom virtual machine instead of generating native machine code directly?::Portability — SQLite ships on effectively any hardware (phones, embedded devices, aircraft avionics, satellites), and porting to a new platform only requires modifying the VM implementation, not every other subsystem. #flashcards/cmu-adb/lec7

What makes Umbra's ==Flying Start== backend different from generating LLVM IR, and what extra tooling did this force the team to build?::Flying Start uses C++ macros to generate x86/ARM assembly directly, skipping LLVM's optimization passes for faster compilation than even a bytecode interpreter — this reintroduced the debuggability problem so severely that the team built a custom debugger (based on RR) specifically to trace crashes back to the generating code. #flashcards/cmu-adb/lec7

What documented failure mode did Spark's Tungsten engine have with complex queries, and how does a Vectorwise-style approach avoid it?::Sufficiently complex queries could generate JVM bytecode too large for the JVM to compile, forcing a fallback to the interpreted engine; a pre-compiled-primitives approach has no single giant function to blow past a compiler's size limit. #flashcards/cmu-adb/lec7

What did QuestDB's own benchmark show about the order of adding JIT compilation vs. multithreading, and what was Pavlo's reaction?::Multi-threading without JIT outperformed single-threading with JIT, and combining both gave the best result — Pavlo found it surprising/backwards that QuestDB built JIT first, arguing parallelism should typically come first. #flashcards/cmu-adb/lec7

Per the lecture's class discussion, what latency figure is commonly cited as the threshold most non-HFT workloads care about, and where does that number come from?::Roughly 50 milliseconds, originating from internet advertising auction response-time contracts (an ad exchange must return a bid within about that window of a page-visit bid request). #flashcards/cmu-adb/lec7

Why does the lecture explicitly scope security (e.g., malicious-query code injection) out of this entire semester's treatment of code generation?::The course assumes any query supplied has already been sanitized/authorized by another layer; systems that do care (Hekaton, SQL Server, Oracle Pro*C) instead compile into a deliberately restricted C dialect that prevents arbitrary memory access/jumps. #flashcards/cmu-adb/lec7

## Lecture 11 — User-Defined Function Optimizations
Tag: `#flashcards/cmu-adb/lec11` — see [[Lecture 11 - User-Defined Function Optimizations]].

What is the number one problem the lecture identifies with UDFs written in an external procedural language?::The query optimizer cannot see inside the function, so it has no basis for estimating selectivity/cost of predicates that call it. #flashcards/cmu-adb/lec11

What does Microsoft's term ==RBAR== stand for, and what does it describe?::"Row-By-Agonizing-Row" — invoking an opaque UDF once per row of the outer query, serially, because the optimizer has no better option. #flashcards/cmu-adb/lec11

What historical example does the lecture give for why UDFs/user-defined types were originally introduced in Ingres?::Banks needed to compute interest on the Julian calendar, which Ingres had no built-in date type for; UDTs let developers extend the system without modifying the database binary. #flashcards/cmu-adb/lec11

What specific UDF behavior does the lecture say no static optimization technique (inlining or batching) can ever address?::A UDF that dynamically constructs and executes a SQL query string at runtime — the actual query isn't knowable until the function runs. #flashcards/cmu-adb/lec11

What is Froid's core idea, in one sentence?::Convert an entire UDF into a relational algebra/SQL expression and embed it into the calling query before cost-based optimization, so the existing optimizer can treat it like ordinary SQL. #flashcards/cmu-adb/lec11

What SQL construct does Froid rely on to chain together UDF-derived regions that depend on each other's output, in the UDF's original order?::==Lateral joins== (APPLY/CROSS APPLY) — they let a FROM-clause subquery reference a sibling subquery's columns at the same nesting level. #flashcards/cmu-adb/lec11

In the lecture's TPC-H Query 12 example, what were the three runtimes: without the added UDF, with the naive UDF, and after Froid inlining?:::0.8 seconds (no UDF) -> 13 hours (naive UDF call) -> 900 milliseconds (Froid-inlined). #flashcards/cmu-adb/lec11

Why does dead-code elimination and constant folding apply to an inlined UDF "for free," per the lecture?::Once the UDF is relational-algebra form, the query optimizer's pre-existing optimizations (already used on ordinary SQL) apply automatically — Froid only translates, it adds no new optimizer logic. #flashcards/cmu-adb/lec11

What did Froid's authors argue was one of their approach's biggest practical advantages, and what did this enable?::That it required no changes to the query optimizer itself, meaning no regression risk for other workloads — this let Froid ship in SQL Server roughly three years after the paper, an unusually fast timeline. #flashcards/cmu-adb/lec11

What are Froid's stated limitations — what control-flow/SQL constructs can it NOT handle?::Exception handling and dynamic SQL; it does support DECLARE/SET, SELECT, IF/ELSE IF/ELSE, multiple RETURN points, and standard relational predicates (EXISTS, IS NULL, IN). #flashcards/cmu-adb/lec11

What four-step compiler pipeline does the "German group's" alternative inlining approach use to convert a UDF to SQL?::SSA form -> Administrative Normal Form (ANF, introducing mutual tail recursion) -> direct recursion -> SQL using WITH RECURSIVE common table expressions. #flashcards/cmu-adb/lec11

In the lecture's live Postgres demo, which was faster: calling the UDF directly, or the German group's recursive-CTE inlined rewrite — and what explanation does the lecture give?::Calling the UDF directly was faster, for this small example; Pavlo attributes this to Postgres's optimizer not being sophisticated enough to extract a net benefit from the exposed structure, not to a flaw in the technique itself. #flashcards/cmu-adb/lec11

How does CMU's ==batching== approach represent a UDF's variables, and how does this differ mechanically from inlining?::As columns in a shared temporary state table, one row per input tuple, updated via a sequence of UPDATE statements applied across many rows at once — unlike inlining, which chains dependent regions via lateral joins. #flashcards/cmu-adb/lec11

Per the lecture, who independently discovered the batching technique, and in what order?::First the Froid paper's own PhD advisor in 2008 (requiring optimizer changes); then the Tübingen/German group's master's thesis; then, independently, a CMU 15-721 student project (no optimizer changes required). #flashcards/cmu-adb/lec11

What is ProcBench, and what two UDF categories does it split real-world UDFs into?::An open benchmark of realistic UDF patterns mined from customer workloads; it splits UDFs into those with no input parameters (invoked once, no inlining/batching benefit) and those with an input value iterated per row by the calling query (where both techniques help). #flashcards/cmu-adb/lec11

In the lecture's cross-engine ProcBench comparison, why could SQL Server only inline a small fraction of UDFs despite Froid being a real shipped feature?::SQL Server's hand-written, rule-based decorrelation logic (designed in 2001, predating Froid) was never updated to handle the complex lateral-join-heavy queries full UDF inlining generates. #flashcards/cmu-adb/lec11

What specific contribution did a CMU 15-721 student project make directly to DuckDB, explaining DuckDB's strong ProcBench results?::They implemented and upstreamed a real pull request adding support for flattening/decorrelating arbitrarily nested lateral joins. #flashcards/cmu-adb/lec11

What philosophical contrast does Pavlo draw between this lecture's UDF-inlining approach and the following lecture on database networking protocols/Arrow?::This lecture's approach is "embed your application logic inside the database"; the Arrow-based approach is the near-opposite — "embed the database inside your application" via fast, zero-copy data interchange. #flashcards/cmu-adb/lec11

## Lecture 12 — Database Networking Protocols
Tag: `#flashcards/cmu-adb/lec12` — see [[Lecture 12 - Database Networking Protocols]].

Why are ODBC and JDBC inherently row-oriented APIs, per the lecture?::Both were designed in the early-to-mid 1990s, before real production column-store database systems existed (the lecture credits Sybase IQ, ~1997-98, as roughly the first true implementation). #flashcards/cmu-adb/lec12

What is the ==wire protocol==, and why is it the one thing this lecture actually cares about regardless of ODBC/JDBC/raw access?::The actual request/response bytes exchanged between client driver and database server; every connectivity API (ODBC, JDBC, a native C library) ultimately reduces to sending and receiving these same bytes. #flashcards/cmu-adb/lec12

What are the two most commonly reused database wire protocols today, and roughly how often do new systems reuse an existing protocol vs. build their own?::MySQL's and Postgres's protocols are the two most common (Postgres growing via forks like Neon and Redshift); it's roughly 50/50 reuse vs. build-new. #flashcards/cmu-adb/lec12

Which major analytical database wrote its own wire protocol AND its own SQL dialect entirely from scratch, and why does the lecture call this a hard decision to repeat today?::Snowflake (founded ~2011-2012); because reusing an existing protocol now lets a new system inherit that protocol's entire client-driver ecosystem for free, a benefit forgone by building from scratch. #flashcards/cmu-adb/lec12

What constraint does the lecture say explains almost every "nobody does this" finding about wire-protocol optimizations (compression, column-aware encoding)?::Any server-side optimization must be matched by support in every client driver in every target language, or the resulting data is unusable, not just suboptimal — this coordination cost, not raw engineering difficulty, is what limits adoption. #flashcards/cmu-adb/lec12

What is ==ADBC== (Arrow Database Connectivity), and what does it provide that JDBC/ODBC do not?::A JDBC/ODBC-equivalent connectivity API that returns query results as native Apache Arrow columnar vectors, usable directly with zero copying or deserialization. #flashcards/cmu-adb/lec12

Per the lecture's benchmark, under what network condition does enabling gzip compression on the wire protocol actually hurt performance, and why?::On a fast network — the CPU cost of compressing/decompressing outweighs the small amount of transfer time saved when bytes are already cheap to send. #flashcards/cmu-adb/lec12

Why was MonetDB, despite using text encoding (the "worse" theoretical choice), the second- or third-fastest system in the lecture's single-tuple benchmark?::Its protocol construction is simply simpler, with less infrastructure overhead layered on top — overhead dominates at tiny message sizes more than the text-vs-binary encoding choice does. #flashcards/cmu-adb/lec12

Why was Hive the slowest system in the lecture's single-tuple benchmark?::It uses Thrift, which requires extra memory copies into/out of Thrift buffers on both server and client, plus transmission of additional message-structure metadata on every request. #flashcards/cmu-adb/lec12

What do DB2 and Oracle have in common in the lecture's benchmark explanation for their relative slowness, and what is the important caveat about this explanation?::Both are speculated (not confirmed, since both protocols are proprietary and unobservable) to be reimplementing their own acknowledgement/retransmission logic redundantly on top of TCP/IP's own. #flashcards/cmu-adb/lec12

In the lecture's own Peloton/NoisePage/Arrow/RDMA benchmark (with Wes McKinney), what four configurations were compared, from slowest to fastest?::Default row-oriented Postgres wire protocol -> vectorized/PAX-style Postgres wire protocol -> native Arrow transfer (zero translation) -> RDMA (kernel-bypass hardware transfer of native Arrow blocks). #flashcards/cmu-adb/lec12

What does the lecture say is the dominant cost when a data scientist runs a SQL query and loads the result into a Pandas DataFrame?::Copying and converting result bytes off the wire into DataFrame form — not the query's own execution time. #flashcards/cmu-adb/lec12

What does ==ConnectorX== do differently from a standard single-query database export, and why?::It rewrites one query into several range-partitioned sub-queries, dispatches them concurrently from multiple threads, and has each thread populate its own chunk of the destination DataFrame in parallel — a practical alternative to ADBC for systems that don't support it. #flashcards/cmu-adb/lec12

Why does standard OS-mediated networking (interrupt-driven TCP/IP) involve at least two full memory copies per incoming message, per the lecture?::Data from the NIC is copied first into the kernel's own internal buffers, then copied again into the requesting application's user-space buffers. #flashcards/cmu-adb/lec12

What is ==DPDK== (Data Plane Development Kit), and what Unix convention does it explicitly break?::Intel's user-space library letting an application talk directly to the NIC, bypassing the kernel's network stack; it breaks the "everything is a file" Unix philosophy by treating the device as raw hardware the application manages itself. #flashcards/cmu-adb/lec12

What real-world engineering consequence follows from using DPDK, since the kernel's own TCP/IP stack is bypassed?::The application itself must reimplement TCP/IP (sequence numbers, acknowledgements, retransmission) from scratch or via a user-space library like F-Stack. #flashcards/cmu-adb/lec12

What does RDMA let a client do, and what does the lecture name as its one production example of RDMA sold directly as a feature?::Read/write memory on a remote machine's hardware as if it were local, without notifying the remote CPU; Oracle Exadata (tightly-coupled compute+storage rack hardware) is the named example. #flashcards/cmu-adb/lec12

What is io_uring, and why does the lecture say it is NOT full kernel bypass?::A Linux extension using circular submission/completion buffers for asynchronous I/O requests; the OS still physically marshals data to/from the device in its own kernel thread — only the blocking system-call overhead is avoided. #flashcards/cmu-adb/lec12

Summarize the ClickHouse io_uring saga the lecture traces through one engineer's own public statements over time.::2021 blog post called it "a big win"; a 2022 PR comment from the same person called it "an engineering nightmare" causing rare query hangs; it was merged anyway; a Feb 2023 livestream called it "the magic pill"; a later PR comment from the same person said he "couldn't find cases when it's faster." #flashcards/cmu-adb/lec12

What is ==eBPF==, and what does its verifier do to keep a loaded program safe?::Extended Berkeley Packet Filter — a way to write safety-checked programs the kernel dynamically loads and runs; its verifier performs branch-expansion analysis across every possible code path and rejects programs exceeding an instruction-count limit, while disallowing dynamic memory allocation and unbounded loops. #flashcards/cmu-adb/lec12

In the lecture's eBPF-based Postgres proxy benchmark (vs. PgBouncer and Odyssey), under what condition did the eBPF version show the largest performance improvement?::On small machines specifically — because it eliminates kernel-to-user-space copy overhead that dominates proportionally more on constrained hardware. #flashcards/cmu-adb/lec12

## Lecture 15 — Query Optimizer Implementation 3
Tag: `#flashcards/cmu-adb/lec15` — see [[Lecture 15 - Query Optimizer Implementation 3]].

Per the lecture, what is the single most common, most expensive root cause of a poor analytical query plan?::Incorrect join ordering, driven by inaccurate cardinality estimation. #flashcards/cmu-adb/lec15

What is the core definition of ==adaptive query optimization (AQO)== as the lecture states it?::Using data observed while actually executing a query — not just pre-execution statistical estimates — to decide or re-decide the right plan. #flashcards/cmu-adb/lec15

What triggers a revert to a historical plan under reversion-based plan correction?::The newly-generated plan's actual observed performance is worse than a plan already recorded in execution history — not the estimated cost alone. #flashcards/cmu-adb/lec15

What does Plan Stitch do that simple whole-plan reversion cannot?::Recombine logically-equivalent sub-plans drawn from multiple historical plans into a new stitched plan that can beat any single historical plan. #flashcards/cmu-adb/lec15

Why is general sub-plan logical-equivalence detection fundamentally hard, per the lecture?::It has been proven undecidable — no algorithm can always correctly determine equivalence for arbitrary sub-plans; Plan Stitch falls back on relational-algebra heuristics instead. #flashcards/cmu-adb/lec15

What synthetic operator does Plan Stitch introduce purely for search (never execution), and what does it mean?:::An "OR" operator, indicating the sub-plans below it are logically equivalent alternatives the search may choose between. #flashcards/cmu-adb/lec15

What schema restriction applies to Apache Quickstep's look-ahead information-passing technique?::It only works for star schemas (one fact table, relatively independent dimension tables) — not arbitrary join graphs. #flashcards/cmu-adb/lec15

How does Quickstep decide to reorder fact-table join probes, and when does it make that decision?::It builds Bloom filters on dimension tables, samples their real selectivity against the fact table, and reorders probes accordingly — all *before* the actual probes execute. #flashcards/cmu-adb/lec15

What distinguishes "replanning the current invocation" (Category 2) from "plan pivot points" (Category 3) in this lecture's framing?::Category 2 round-trips back to the optimizer mid-query on detecting divergence; Category 3 pre-plans alternative paths at planning time so no optimizer round-trip is needed at runtime. #flashcards/cmu-adb/lec15

What is parametric optimization, and which project does the lecture trace it to?::Pre-generating multiple candidate sub-plans connected by a runtime-conditional "choose plan" operator; traced to the Volcano project, 1989. #flashcards/cmu-adb/lec15

What does proactive reoptimization add on top of parametric optimization?::Explicit "bounding boxes" on acceptable divergence between planning-time assumptions and observed reality, falling back to full reoptimization if the divergence exceeds the bounds. #flashcards/cmu-adb/lec15

Why does the lecture say optimizer-as-a-service architectures (Orca, Calcite) face friction adopting AQO techniques?::They are deliberately decoupled from any specific execution engine, but AQO techniques require the optimizer and execution engine to be co-designed so the optimizer knows which runtime-switching strategies the engine actually supports. #flashcards/cmu-adb/lec15

Which lecture number is missing from the public 15-721 Spring 2024 playlist, immediately after this lecture?::Lecture 16 — the playlist jumps directly from Lecture 15 to Lecture 17 (Google BigQuery/Dremel). #flashcards/cmu-adb/lec15

## Lecture 17 — Google BigQuery and Dremel
Tag: `#flashcards/cmu-adb/lec17` — see [[Lecture 17 - Google BigQuery and Dremel]].

What was the original motivating problem behind Dremel, per the lecture?::Letting engineers run SQL queries over data artifacts scattered across GFS, instead of writing C++ MapReduce jobs. #flashcards/cmu-adb/lec17

Why is the 2020 "decade retrospective" Dremel paper assigned instead of the original 2010 paper?::Because it covers the in-memory shuffle service, which the original paper does not, and which is what most distinguishes BigQuery's architecture. #flashcards/cmu-adb/lec17

What does ==in-situ data processing== mean, and what tradeoff does the paper itself name for it?::Querying files the database never ingested or controls; users sacrifice native-managed-data performance in exchange for not having to define a schema and load data first. #flashcards/cmu-adb/lec17

Why must every task in BigQuery's execution model be deterministic and idempotent?:::So a straggler or crashed task can be safely killed and re-executed on another worker, guaranteed to produce the exact same result. #flashcards/cmu-adb/lec17

What is the in-memory shuffle service, architecturally?::A dedicated, horizontally-scaled, partitioned in-memory key-value store that every stage writes its output to, and the next stage pulls its input from — not direct worker-to-worker communication. #flashcards/cmu-adb/lec17

Why does the lecture call the shuffle boundary a "checkpoint," and what historical capability did classical parallel databases lack because of this?::It gives the query a genuine mid-query fault-tolerance point; classical parallel databases had none, so a single node failure meant the whole query had to restart from scratch. #flashcards/cmu-adb/lec17

Name the three adaptive mechanisms the shuffle checkpoint enables, per the lecture's worked examples.::(1) Dynamic worker-count rescaling, (2) switching between shuffle join and broadcast join, (3) dynamic (recursive) repartitioning of an overflowing hash partition. #flashcards/cmu-adb/lec17

When does BigQuery's cost-based optimizer actually activate, per the lecture?::Only when real statistics exist — in practice, mostly only when querying a materialized view; otherwise only the rule-based optimizer runs. #flashcards/cmu-adb/lec17

What special rule does BigQuery's rule-based optimizer apply to detected star schemas?::It builds hash tables on all dimension tables first, then streams the fact table through a single pipeline probing each hash table in turn. #flashcards/cmu-adb/lec17

What is Capacitor, and what can it do that Parquet/ORC cannot, per the lecture?::Google's proprietary closed-source columnar file format; it supports predicate/expression pushdown directly on compressed data without decompressing first, and stores its own schema/metadata in columnar form. #flashcards/cmu-adb/lec17

What happened to Google's "Zeta SQL" standardization effort?::It is effectively dead — infrequent updates, unanswered GitHub issues, "not officially supported by Google," and essentially only Apache Beam implements it. #flashcards/cmu-adb/lec17

What broader lesson does Pavlo draw from Zeta SQL's failure?::Even a company as influential as Google cannot unilaterally impose a new SQL standard on the industry today — the last time that succeeded was IBM establishing SQL itself in the early 1980s. #flashcards/cmu-adb/lec17

How does the lecture contrast BigQuery's shuffle policy with Snowflake's?::BigQuery shuffles unconditionally between every stage; Snowflake only shuffles when a given query actually needs it. #flashcards/cmu-adb/lec17

How did Impala's architecture deliberately depart from "true" disaggregated storage?::It installed a lightweight execution component directly on each HDFS data node, enabling genuine predicate/expression pushdown co-located with the data, rather than pulling data to remote compute workers. #flashcards/cmu-adb/lec17

Name the five Dremel-inspired systems the lecture surveys.::Apache Drill, PrestoDB/Trino, Impala, Dremio, and Apache Celeborn (plus Uniffle as a less-mature alternative). #flashcards/cmu-adb/lec17

What does Dremio brand as "Reflections," and what are they really, per the lecture?::Materialized views under different terminology. #flashcards/cmu-adb/lec17

## Lecture 14 — Query Optimizer Implementation 2
Tag: `#flashcards/cmu-adb/lec14` — see [[Lecture 14 - Query Optimizer Implementation 2]].

What is a ==group== in Cascades terminology?::The container holding all known-equivalent logical and physical expressions that produce the same output, plus the physical properties each alternative provides. #flashcards/cmu-adb/lec14

What is a ==multi-expression==, and why does Cascades use it instead of immediately materializing full expressions?::A placeholder standing in for "something below me resolves this" — it avoids Volcano's eager, memory-exploding materialization of every alternative the moment a search reaches a node. #flashcards/cmu-adb/lec14

What is the ==principle of optimality==, and what search technique does it license?::Any sub-plan of a truly optimal plan must itself be optimal; it licenses branch-and-bound pruning — stopping exploration of a partial plan once its cost already exceeds the best complete plan found so far. #flashcards/cmu-adb/lec14

Why does Cascades base its search timeout on transformation count rather than wall-clock time?::A wall-clock timeout would make the chosen plan depend on incidental system load (same query/data, different plan if the system is busy); transformation-count timeouts guarantee the same plan regardless of load. #flashcards/cmu-adb/lec14

What does the memo table store besides a multi-expression's lowest cost?::The physical properties (e.g. required sort order) that the best-known plan for that multi-expression actually provides, tracked per distinct required-property combination. #flashcards/cmu-adb/lec14

Why can bottom-up join-order search sometimes prune earlier than top-down search?::Bottom-up search reaches physical, truly-costable sub-plans sooner; a purely logical sub-plan has no true cost, only a rough estimate, so pruning decisions based on it are weaker. #flashcards/cmu-adb/lec14

What are SQL Server's four Cascades search stages, in order?::Simplification/normalization → pre-exploration (memo seeding, can trigger statistics collection) → cost-based search (staged by transformation budget) → engine-specific transformations. #flashcards/cmu-adb/lec14

What distinguishes Apache Calcite from GPORCA (Orca) as optimizer-as-a-service designs?::Calcite (Java) bundles a SQL parser and multi-dialect connectors alongside the optimizer and is far more widely adopted; Orca is narrowly focused on pure query optimization and is mainly used by Greenplum. #flashcards/cmu-adb/lec14

What two notable engineering techniques does the Orca paper describe, beyond the optimizer's core search?::(1) Serializing the entire search state for a query so developers can replay and debug a bad plan without the customer's exact environment; (2) running the top-N estimated-best plans in the background to check whether estimated cost ranking matches measured reality, recalibrating the cost model on mismatch. #flashcards/cmu-adb/lec14

How does CockroachDB's Cascades-based optimizer differ from SQL Server's in how rules are defined?::CockroachDB defines rules via its own DSL, transpiled into Go (with an escape hatch to hand-written Go); SQL Server's rules are written directly as C++ if/else logic with no DSL layer. #flashcards/cmu-adb/lec14

What is ==GEQO== in PostgreSQL, and at what join count does it engage by default?::The Genetic Query Optimizer — a genetic-algorithm-based join-order search; it only engages once a query joins more than `geqo_threshold` tables (default 12). #flashcards/cmu-adb/lec14

Per the instructor, why isn't randomized/genetic query-plan search more widely adopted despite sounding appealing?::Building the mutation/crossover machinery correctly — ensuring every mutated plan stays semantically valid (e.g. respecting outer-join ordering) — carries real, ongoing engineering cost; a greedy search is likely a better tradeoff at very large join counts. #flashcards/cmu-adb/lec14

What distinguishes an uncorrelated from a correlated subquery?::Uncorrelated: the inner query doesn't reference the outer query, so it can run once and be reused. Correlated: the inner query references the outer row's values, naively requiring a full re-run of the inner query per outer row. #flashcards/cmu-adb/lec14

What is the ==dependent join==, and is it ever actually executed?::A logical (never physical) operator representing a cross product where the right side depends on, and is conceptually re-evaluated per row of, the left side; it exists purely as a reasoning device inside the optimizer and is rewritten away before execution. #flashcards/cmu-adb/lec14

What does the ==duplicate-elimination scan== introduced during dependent-join push-down guarantee?::Exactly one inner result stream per distinct correlated value, so that once the dependent join is flattened into an ordinary join, no spurious duplicate matches are produced. #flashcards/cmu-adb/lec14

Why were SQL Server's ~22 hand-written subquery-decorrelation rules (2001) considered fundamentally incomplete?::Correlated subqueries can combine any predicate type (=, <, >, EXISTS, anti-join, semi-join) with any clause position, and hand-enumerating every combination doesn't scale — motivating Neumann's 2015 general dependent-join method instead. #flashcards/cmu-adb/lec14

As of this lecture, which systems does the instructor say implement the dependent-join unnesting technique close to fully?::DuckDB, Umbra, and HyPer; Databricks implements almost all of it but not everything. #flashcards/cmu-adb/lec14

## Lecture 13 — Query Optimizer Implementation 1
Why is "query optimizer" an aspirational name rather than a literal one?::The full problem of finding the truly optimal query plan is NP-complete (join ordering alone is NP-hard), so real optimizers almost never find the provably optimal plan except in trivial cases. #flashcards/cmu-adb/lec13

What is the key difference between a ==logical plan== and a ==physical plan==?::A logical plan describes *what* to do (scan, join) in relational-algebra-like terms without specifying an algorithm; a physical plan commits to a concrete algorithm and depends on real data properties like sort order and compression. #flashcards/cmu-adb/lec13

What optimizer-implementation style does almost every brand-new database system build first, and why?::A heuristic-based optimizer (if/else pattern matching with no cost model) — it's simple to implement and codifies known-good human domain knowledge without needing statistics or a cost model. #flashcards/cmu-adb/lec13

How does MongoDB's query-plan selection work, per the lecture?::It generates multiple candidate plans, runs them competitively, caches whichever returns first, and reuses that cached winner for roughly the next 20 occurrences of a similar query before re-competing. #flashcards/cmu-adb/lec13

What is ==predicate pushdown==?::A heuristic rewrite that pushes filter operators as far down the query plan tree as possible (ideally right above the table access they filter), discarding unneeded rows before joins process them. #flashcards/cmu-adb/lec13

What limitation did the first version of Ingres (c. 1973-75) have, and how did it work around it?::It could not execute joins at all; it rewrote multi-table queries into a chain of single-tuple, single-table queries, materializing each result into a temp table and substituting it into the next query — re-running the optimizer fresh on every single-value query. #flashcards/cmu-adb/lec13

Why does the lecture call Oracle's early "semantic optimizer" more marketing than engineering?::It could not do cost-based search, so join order was simply the order tables appeared in the SQL string — branded as "semantic" rather than admitted as a heuristic fallback. #flashcards/cmu-adb/lec13

What was System R's key contribution, and what search-space restriction did it make to stay tractable?::It was the first cost-based query optimizer; it restricted its bottom-up dynamic-programming search to left-deep join trees only, excluding bushy/right-deep plans to limit the search space on 1970s hardware. #flashcards/cmu-adb/lec13

In System R's bottom-up search, in what order are access methods and join ordering decided, and what problem does this create?::Access methods for each table are chosen independently first, then join ordering is enumerated separately — this can miss cases where a different access method would have been better for a different join order than the one assumed. #flashcards/cmu-adb/lec13

How did System R handle a query needing a physical property (e.g. sorted output) its cheapest plan didn't naturally provide?::It separately tracked the cheapest plan overall and the cheapest plan already satisfying the needed property, then compared (cheapest-overall + an explicit added Sort) against the property-satisfying plan at the end, keeping whichever was cheaper. #flashcards/cmu-adb/lec13

What is Microsoft's distinctive, hardware-independent search-termination metric?::Counting the number of transformations actually applied during the search and stopping once a calibrated threshold is reached — independent of wall-clock speed, so the same query plans identically on a phone or a server. #flashcards/cmu-adb/lec13

What is an ==optimizer generator==?::Tooling that compiles a high-level declarative rule DSL (patterns + transformations) into the actual optimizer/search code, replacing hand-written if/else logic — pioneered by IBM Starburst and Exodus/Volcano/Cascades in the late 1980s/1990s. #flashcards/cmu-adb/lec13

What distinguishes ==stratified search== from ==unified search==?::Stratified search applies always-wanted heuristic (non-cost-based) transformations first, then a separate cost-based search (Starburst/DB2, and Microsoft's real Cascades implementation); unified search folds logical-to-logical and logical-to-physical transformations into one cost-based search stage (Cascades's design intent). #flashcards/cmu-adb/lec13

What does Starburst's rewrite stage distinctively convert the query plan into, before converting it back to a logical plan?::Relational calculus (not relational algebra) — a more expressive, mathematical form that allows certain rewrites more naturally but maps less directly to executable code. #flashcards/cmu-adb/lec13

Why does the instructor not assign the original Cascades paper as required reading?::He considers it poorly written and effectively unimplementable as written, recommending the first ~30 pages of a 1998 Portland State master's thesis as a clearer practical account instead. #flashcards/cmu-adb/lec13

What is a ==multi-expression== in Cascades, and why does it matter for search efficiency?::A placeholder standing in for an unexpanded, not-yet-detailed part of the search tree — it lets a top-down search reason about and prune at a placeholder level without having fully expanded everything beneath it, avoiding the "ballooning" cost of eager full expansion. #flashcards/cmu-adb/lec13

What is a ==group== in Cascades terminology?::The complete set of logical and physical expressions (plus required physical properties) that all produce some equivalent output — e.g., every logical ordering and physical implementation of "the join of A, B, and C." #flashcards/cmu-adb/lec13

Why does Cascades need a memo table, derived from relational algebra's equivalence rules?::Join commutativity and associativity mean the same logical result is reachable via multiple distinct transformation-rule sequences; a rule-firing search with no record of already-explored states risks cycling forever (e.g. repeatedly flipping A⋈B to B⋈A and back). #flashcards/cmu-adb/lec13

What distinguishes a ==transformation rule== from an ==implementation rule== in Cascades?::A transformation rule maps logical-to-logical (e.g. left-deep to right-deep rotation); an implementation rule maps logical-to-physical (e.g. an equi-join converted into a concrete hash join or sort-merge join). #flashcards/cmu-adb/lec13

What does Cascades's branch-and-bound pruning cut off, per the lecture's worked memo-table example?::Any search branch whose cumulative cost already exceeds the best complete plan cost found so far, or that provably cannot satisfy a required physical property. #flashcards/cmu-adb/lec13

Per the instructor, what happens in most systems today if a cost estimate turns out to be wrong mid-execution?::Nothing — the already-chosen plan keeps running as-is; adaptive query optimization (covered the following week) adds hooks for mid-execution replanning, and some systems feed runtime statistics back to improve only future queries. #flashcards/cmu-adb/lec13

## Lecture 19 — Snowflake Data Warehouse Internals

Who founded Snowflake, and what were their technical backgrounds?::Benoit Dageville and Thierry Cruanes (both prominent ex-Oracle engineers) plus Marcin Żukowski (the VectorWise developer), recruited together by the VC firm Sutter Hill Ventures. #flashcards/cmu-adb/lec19

What was unusual about Snowflake's cloud-only strategy at launch, per the lecture?::It ran exclusively in the cloud from day one and explicitly refused on-premises deployment despite early customer pressure to support it — nearly unheard of for a database vendor 10-12 years ago. #flashcards/cmu-adb/lec19

Why does Snowflake invest heavily in worker-side (local) caching rather than relying purely on S3?::Because Snowflake pays S3's per-request costs directly out of its own margin and S3 is comparatively slow; caching recently fetched persistent data and intermediate results on local SSD reduces both cost and query latency. #flashcards/cmu-adb/lec19

What happens when a single worker node fails mid-query in Snowflake, and why?::The entire query is killed and restarted from scratch at the customer's expense — a deliberate choice to avoid the engineering complexity of per-task fault tolerance (unlike Dremel/Spark's task reassignment), justified by Snowflake's queries running fast on relatively few machines. #flashcards/cmu-adb/lec19

In Snowflake's work-stealing mechanism, why does a stealing worker always re-fetch data from S3 rather than from the struggling peer's cache?::Pulling data from the already-slow peer would consume that peer's own resources (CPU, network, memory), making it even slower and compounding the problem the steal was meant to fix. #flashcards/cmu-adb/lec19

What is Snowflake's "flexible compute," and why can't borrowed nodes cache intermediate results locally?::Flexible compute farms slow query-plan subtrees out to other customers' currently-idle compute nodes; because the borrowing query doesn't control that hardware and the owning customer could reclaim it at any moment, intermediate results are written back to S3 instead of the borrowed node's local disk. #flashcards/cmu-adb/lec19

What is a Snowflake micro-partition, and what size does it target after compression?::Snowflake's storage unit, roughly 50-500MB of raw data per partition, compressed down to about 16MB — analogous to a Parquet row group. #flashcards/cmu-adb/lec19

What statistics does Snowflake's catalog maintain for query-optimizer pruning, and what does it deliberately omit?::Basic zone maps (per-partition, per-column min/max ranges) only — no histograms, no sketches — on the assumption that detailed statistics would be too stale/unreliable to be worth maintaining. #flashcards/cmu-adb/lec19

How does Snowflake handle semi-structured data (VARIANT/ARRAY/OBJECT) differently from Dremel and Photon?::Snowflake infers field types at ingestion time, since it controls its own proprietary storage format and sees data as it's loaded; Dremel and Photon must infer types at query runtime because they query pre-existing files on object storage they never ingested. #flashcards/cmu-adb/lec19

Why does Snowflake's optimizer reuse the same expression-evaluation codebase for both runtime execution and optimizer-time statistical reasoning?::To guarantee consistent semantics between how an expression is actually evaluated on real data and how the optimizer reasons abstractly about whether a partition's zone map could satisfy it — avoiding two separate, potentially inconsistent implementations. #flashcards/cmu-adb/lec19

What adaptive optimization does Snowflake apply to aggregations below joins, and what triggers it?::A disabled-by-default partial-aggregation operator is injected below a join when it could shrink the join's input; it's enabled at runtime only if observed data volume exceeds what the cost model anticipated. #flashcards/cmu-adb/lec19

What was the core dispute between Databricks and Snowflake over their November 2021 TPC-DS benchmark comparison?::Databricks claimed a 2.7x speed and 12x price-performance advantage; Snowflake rebutted with its own reproducible numbers; Databricks counter-argued that Snowflake's fast results relied on data already ingested and reclustered into its proprietary format, omitting real preparation time that TPC rules require counting. #flashcards/cmu-adb/lec19

What is Snowflake's "hybrid tables" (Unistore) feature, and how does it reconcile row-store and column-store data?::A separate transactional row-store engine inside Snowflake; writes land in a log-structured row format, then get background-compacted into the columnar proprietary format, with the execution engine transparently merging both representations — the fractured-mirror pattern. #flashcards/cmu-adb/lec19

How did Snowflake's catalog survive FoundationDB's 2015 acquisition by Apple?::Snowflake had a pre-negotiated escrow/source-access clause triggered by exactly this kind of acquisition event, given how central FoundationDB already was to Snowflake's catalog; Snowflake engineers still cannot commit code directly upstream and route patches through Apple employees. #flashcards/cmu-adb/lec19

## Lecture 18 — Databricks Photon and Spark SQL

What is Photon, architecturally, and how does that differ from Dremel or Snowflake?::A library embedded inside the existing Spark/Databricks Runtime, providing fine-grained precompiled operator kernels — not a standalone system; it is injected into an otherwise-unmodified Spark/Catalyst physical plan rather than running independently. #flashcards/cmu-adb/lec18

Why did Spark SQL's original in-memory shuffle implementation become unreliable, and what did Photon do differently?::It relied on the OS page cache to keep shuffle data in memory, spilling to disk only when the OS decided to, which became non-scalable due to syscall/journaling overhead the system couldn't control; Photon's design removes this OS dependency. #flashcards/cmu-adb/lec18

Why did Databricks choose precompiled vectorized primitives (VectorWise/X100-style) over JIT compilation (Hyper-style) for Photon, even though Spark SQL had already partially used JIT?::JIT-compiled engines demand heavy ongoing investment in custom debugging/profiling tooling (crashes land in assembly with no lineage back to the query plan) and require specialized compiler-internals expertise that's hard to hire for at scale; precompiled primitives are slower in theory but easier to iterate on and staff a team around. #flashcards/cmu-adb/lec18

What is the JNI (Java Native Interface), and what does it cost per call in Photon's design?::The JVM-to-native bridge letting Java code invoke C++ Photon code by passing memory pointers within the same process; roughly 23-25 nanoseconds overhead per call, comparable to a C++ virtual function lookup. #flashcards/cmu-adb/lec18

What is a ==position list==, and why did Photon choose it over a bitmap of active rows?::A vector of still-valid tuple offsets within a batch, tracking which rows remain logically active after a filter; a CMU 721 student's master's thesis found position lists outperform bitmaps except when nearly all tuples in a batch remain active. #flashcards/cmu-adb/lec18

Why does Photon avoid Hyper-style operator fusion (combining multiple pipeline operators into one generated function)?::It requires code generation, which Photon has already ruled out on engineering-cost grounds, and fused operators make it very hard to give users meaningful per-operator query-profiling information (you can't map fused for-loop time back to the SQL operators a user wrote). #flashcards/cmu-adb/lec18

What is ==expression fusion== in Photon, and how does it differ from operator fusion?::Combining multiple frequently co-occurring primitives *within a single operator* (horizontal fusion) into one fused, templated function — e.g., fusing a BETWEEN predicate's <= and >= checks into one function — contrasted with Hyper's operator fusion, which combines multiple operators *across* a pipeline (vertical fusion). #flashcards/cmu-adb/lec18

Why can Databricks confidently decide which primitives to fuse together using its own telemetry, when the original on-premises VectorWise/X100 system could not?::Databricks runs Photon as a multi-tenant cloud service and can directly observe real customer query patterns across its whole customer base; on-premises VectorWise/X100 had no such visibility and had to guess which primitive combinations mattered ahead of time. #flashcards/cmu-adb/lec18

How does Photon manage memory rather than writing its own C++ memory allocator?::It relies on Spark's existing JVM-based memory manager — allocating blocks tracked like any other JVM memory and handing the resulting pointers to C++ code — getting memory reporting/profiling infrastructure for free; when memory is scarce, the manager reclaims from whichever running task holds the least memory that still satisfies the request. #flashcards/cmu-adb/lec18

What is Catalyst's unique "physical-to-physical" transformation stage, and why does it run bottom-up?::A third stage (beyond the textbook Cascades logical-to-logical and logical-to-physical stages) that decides where to inject Photon operators into an existing physical plan, specifically minimizing JVM<->C++ transitions; it runs bottom-up because most queries have more data volume near the bottom of the plan, maximizing the length of each contiguous Photon-only execution run. #flashcards/cmu-adb/lec18

What is the difference between Photon's "macro" and "micro" adaptivity?::Macro adaptivity is query-level, happening at shuffle-stage boundaries using real observed statistics (worker rescaling, shuffle-to-broadcast join switching) — the same mechanism as BigQuery/Dremel; micro adaptivity happens within a single operator, switching between precompiled implementation variants based on a specific batch's observed characteristics (e.g., ASCII vs. Unicode, null presence). #flashcards/cmu-adb/lec18

How does Spark/Photon's handling of an overflowing hash partition differ from BigQuery/Dremel's approach?::Spark pre-allocates more partitions than it expects to need, then consolidates underutilized ones into a new partition and frees their memory, once it detects some are underused — the inverse of Dremel's approach of dynamically adding new partitions on overflow; both pay an equivalent extra data-redistribution cost ("no free lunch"). #flashcards/cmu-adb/lec18

What specific 1.5x speedup does Photon report from vector compaction, and why does it help?::Compacting sparse position-list vectors into a smaller, denser memory footprint improves CPU cache-line locality for later operations like hash-table probes, yielding roughly a 1.5x speedup specifically on the probe phase. #flashcards/cmu-adb/lec18

Why does Pavlo say "only old people care about TPC results" despite Databricks's official audited TPC-DS 100TB record?::Official TPC auditing is an expensive, laborious process (Databricks had to pull a retired engineer out of retirement to do it) that mostly serves enterprise-procurement checkbox purposes; it rarely drives actual purchasing decisions compared to realistic workload-specific benchmarking. #flashcards/cmu-adb/lec18

What do Delta Lake, Apache Hudi, and Apache Iceberg have in common, and what earlier Cloudera/Impala system pioneered this pattern?::Each is an ingestion-time service that collects real statistics as data lands in a data lake (rather than leaving the query engine to discover files cold) and records them in a catalog the optimizer can use; Kudu (Cloudera's extension to Impala, 2015) pioneered this exact pattern years before Delta Lake. #flashcards/cmu-adb/lec18

Why does the lecture describe Spark SQL's native 2015 release as a "Trojan horse" against Cloudera?::Because Spark SQL shipped native SQL support directly inside the core open-source Spark runtime, Cloudera could no longer withhold SQL-on-Spark capability from its own distribution to push customers toward its own monetized Impala product, undermining Cloudera's competitive position. #flashcards/cmu-adb/lec18

## Lecture 21 — Yellowbrick Data Warehouse System

What was Yellowbrick's original (pre-cloud) hardware architecture?::An on-premises, shared-nothing appliance built from commodity hardware plus custom FPGA acceleration for hashing/Bloom filters, decompression, and row-to-column transposition. #flashcards/cmu-adb/lec21

Why does Pavlo argue the Yellowbrick paper's own "shared-nothing" self-description is inaccurate for the cloud version?::The paper describes a write-back cache model where workers fetch data from the object store as needed, with the object store as the system of record — a genuinely shared-nothing system would never need to do this, since it would already permanently own its data locally. #flashcards/cmu-adb/lec21

What database project did Yellowbrick originally fork, and in what language is the system written?::Postgres 9.5, rewritten/extended in C++ — retaining the Postgres front end (JDBC/ODBC wire protocol), parser, and catalog (pg_catalog). #flashcards/cmu-adb/lec21

What is Yellowbrick's "transpose operator," and why does it exist?::A plan operator that converts vectorized columnar batches into row-oriented format before a hash join and before inter-worker data transfer, so the receiving side's working set fits entirely within L3 cache. #flashcards/cmu-adb/lec21

Why does Yellowbrick split query plans into fragments before C++ compilation?::LLVM's core compiler is single-threaded per compilation unit; splitting a plan into independent fragments lets multiple threads compile different fragments in parallel, which are then reassembled via dynamic linking. #flashcards/cmu-adb/lec21

What hashing technique does Yellowbrick use to assign files to worker nodes, and how does it differ from Snowflake's approach?::Rendezvous (highest random weight) hashing — hash each file against every candidate worker and assign to the top-ranked one; O(n) lookup vs. consistent hashing's (Snowflake's choice) O(log n), but simpler to implement and sufficient given Yellowbrick's relatively stable cluster topology. #flashcards/cmu-adb/lec21

Why are Yellowbrick's on-disk chunks sized at 2MB?::To align with Linux huge-page sizing (reducing TLB misses during large scans) while staying small enough to comfortably fit within L3 cache. #flashcards/cmu-adb/lec21

What is the key danger of Linux's transparent huge pages (THP) for database workloads, per the lecture?::THP silently merges pages in the background without the application's knowledge, blocking process access during reorganization and risking wide cache/consistency invalidation across a merged region from even a small write — "cancer for databases," universally recommended to disable. #flashcards/cmu-adb/lec21

How does Yellowbrick's managed-storage model differ from the Lakehouse systems covered elsewhere in this course (Dremel/BigQuery, Databricks, Iceberg-enabled Snowflake)?::Yellowbrick requires all data to be explicitly bulk-loaded/imported into its own managed format before it can be queried — it cannot query arbitrary files sitting in-situ in an object store the way a Lakehouse system does. #flashcards/cmu-adb/lec21

Does Yellowbrick support adaptive (mid-query) optimization?::No — unlike Dremel/BigQuery, Snowflake, and Databricks, Yellowbrick commits fully to the query optimizer's chosen plan and does not adjust execution based on data observed mid-query. #flashcards/cmu-adb/lec21

What is Yellowbrick's approximate buffer-pool eviction policy modeled on?::A two-list ("young"/"old") LRU-2-style scheme closely resembling MySQL InnoDB's eviction design — first-time-accessed pages go to the easier-to-evict "old" list; repeat access promotes them to the protected "young" list. #flashcards/cmu-adb/lec21

Why does Yellowbrick run its own custom NVMe and NIC drivers in user space?::To eliminate the kernel-space memory copy that standard OS-mediated I/O otherwise requires when moving data from hardware into application memory. #flashcards/cmu-adb/lec21

Why did Yellowbrick build a custom UDP-based network protocol instead of using TCP?::Standard TCP was too slow for their needs after migrating off on-prem InfiniBand/RDMA to the cloud; they implemented their own reliability guarantees (sequence numbers, retransmission) over UDP using DPDK for kernel-bypass I/O. #flashcards/cmu-adb/lec21

What measured improvement did Yellowbrick's custom UDP/DPDK network stack show over TCP on TPC-DS, and what's the notable outlier?::Roughly ~20% improvement on average across cluster sizes; one specific data-heavy query showed as much as ~70% improvement, since the benefit scales with how much data a query actually transfers. #flashcards/cmu-adb/lec21

What is the lecture's single most important closing thesis, per Pavlo himself?::None of the low-level OS-avoidance engineering (custom allocator, scheduler, drivers, network protocol) matters if the query optimizer picks a bad plan — a wrong join order defeats every other optimization in the system. #flashcards/cmu-adb/lec21

If advising a new database startup today, which networking technology does Pavlo say he'd recommend instead of what Yellowbrick actually used?::Yellowbrick used DPDK (kernel-bypass networking); Pavlo says he'd favor eBPF today (noting io_uring could help too), for comparable benefits with less engineering risk. #flashcards/cmu-adb/lec21

## Lecture 20 — DuckDB Embedded Database System

What does it mean for a database system to be "embedded" (in-process), per the lecture?::It has no `main()` of its own and runs only when a host application process invokes it, executing within that host's own address space — unlike a daemon a client connects to over a socket. #flashcards/cmu-adb/lec20

What marketing pitch does DuckDB use to describe its own ambition?::"The SQLite of analytics" — matching SQLite's ubiquity as the world's most widely deployed embedded database, but targeting fast OLAP instead of OLTP. #flashcards/cmu-adb/lec20

What was MonetDBLite, and why did it fail to become what DuckDB is today?::An attempt by CWI researchers to embed MonetDB (an early column-store) for R/pandas users; MonetDB's ~15-20 years of accumulated legacy code was too heavy to strip into a lightweight embeddable package, directly motivating DuckDB's from-scratch rewrite. #flashcards/cmu-adb/lec20

Why did DuckDB switch from a pool-based (pull/Volcano) execution model to a push-based one around 2021?::Pull-based execution made per-operator parallelism infrastructure a growing maintenance burden, and its implicit call-stack control flow had no clean way to pause a leaf operator blocked on remote I/O and resume a different pipeline in the meantime. #flashcards/cmu-adb/lec20

What are DuckDB's four in-memory intermediate vector types?::Flat (uncompressed), constant (single repeated value), dictionary (values plus a selection-offset vector), and sequence (delta-encoded base plus increment). #flashcards/cmu-adb/lec20

What problem does DuckDB's "unified vector format" solve?::It normalizes flat, constant, and dictionary vectors into one shared in-memory representation so a single compiled primitive can operate on any of the three without conversion or copying, avoiding a combinatorial explosion of primitives across vector-type × data-type combinations. #flashcards/cmu-adb/lec20

How do DuckDB's dplyr (R) and Ibis (Python) integrations actually work under the hood?::They construct DuckDB's internal logical plan representation directly — as if it had been parsed from SQL — and hand it to DuckDB's optimizer, rather than generating a SQL string at all. #flashcards/cmu-adb/lec20

Why can DuckDB exchange data with its host Python/R process at zero serialization cost?::Because DuckDB runs in the same address space as the host process (the defining property of being embedded), data can be shared as Apache Arrow buffers with no copying — only buffer-ownership/freeing responsibility remains a separate concern. #flashcards/cmu-adb/lec20

What is MotherDuck, and what is it explicitly NOT, per the lecture?::A remote-compute option where a local DuckDB instance ships query fragments to a cloud-hosted DuckDB instance based on a data-transfer-cost comparison — explicitly not a horizontally-scaled, distributed rewrite of DuckDB like Snowflake or Dremel. #flashcards/cmu-adb/lec20

What cost model decides whether MotherDuck ships a local table up to the cloud or pulls a remote table down locally?::A purely data-transfer-cost comparison (estimated bytes moved each direction) — not computational complexity or join-cost estimation. #flashcards/cmu-adb/lec20

Why does MotherDuck's cross-boundary local/remote execution require no new scheduling machinery, per the lecture?::Because DuckDB's push-based execution model (switched to around 2021) already separates control flow from data flow, so pausing a pipeline to await data in flight over the network needs no additional mechanism beyond what already supports async local I/O. #flashcards/cmu-adb/lec20

What is the difference between DuckDB Labs and MotherDuck?::DuckDB Labs is the CWI spin-off doing most of DuckDB's core open-source engineering and official commercial support; MotherDuck is a separately-funded startup providing the cloud remote-compute product built around DuckDB. #flashcards/cmu-adb/lec20

Per Pavlo's closing synthesis, what three factors explain DuckDB's rapid adoption?::Timing (SQL's industry-wide resurgence), problem selection (an embedded-analytics niche, not another Dremel/Snowflake), and technical inheritance (reimplementing published HyPer/Umbra ideas as a genuinely open-source system). #flashcards/cmu-adb/lec20

Why does the lecture say DuckDB uses jemalloc rather than glibc's default allocator?::jemalloc's lightweight-latch, small-critical-section design scales far better across many cores, making it close to a default choice across high-performance database engines generally, not a DuckDB-specific choice. #flashcards/cmu-adb/lec20

## Lecture 22 — Amazon Redshift Data Warehouse System
Tag: `#flashcards/cmu-adb/lec22` — see [[Lecture 22 - Amazon Redshift Data Warehouse System]].

What system did Amazon license (not acquire outright) the source code of to create Redshift, and roughly how much did the license cost?::ParAccel, a shared-nothing Postgres fork — roughly $20 million. #flashcards/cmu-adb/lec22

What eventually happened to ParAccel after Amazon had already licensed its code?::It was acquired by Actian in 2013, rebranded Actian Matrix, and discontinued by 2016. #flashcards/cmu-adb/lec22

What makes Redshift's compilation strategy unusual compared to most other systems covered this semester?::It does both — pre-compiled, hand-written AVX2 vectorized primitives for scan/filter leaves, and full holistic source-to-source C++ compilation for the rest of the plan. #flashcards/cmu-adb/lec22

What two cache layers does Redshift use to avoid recompiling query-plan fragments, and what were the lecture's quoted hit-rate figures?::A local per-cluster cache, backed by a global cache shared across Redshift's entire multi-tenant fleet — quoted at ~99.95% effective hit rate fleet-wide, with 87% of local-cache misses caught by the global cache. #flashcards/cmu-adb/lec22

Why can Redshift safely reuse one customer's compiled query fragment for a completely different customer, per the lecture?::Cached fragments encode only physical/structural shape (column type, filter pattern) — never actual customer data — so "a column of data is a column of data" regardless of whose table it is. #flashcards/cmu-adb/lec22

What was AQUA, and what happened to it around 2022?::Advanced Query Accelerator — an FPGA-based computational storage layer doing predicate/aggregation pushdown between compute and storage, introduced in 2021 and quietly retired around 2022 without a formal public announcement (replaced by generic Nitro-based acceleration). #flashcards/cmu-adb/lec22

What is Redshift Spectrum, and what is a common misconception about it the lecture's Q&A corrects?::Software on Redshift's regular compute/worker nodes that queries raw Parquet/ORC files directly on S3 without first loading them into managed storage — the misconception is that it runs on a separate, standalone compute tier with its own dedicated nodes. #flashcards/cmu-adb/lec22

What is Amazon Athena, and how does it differ from Redshift Spectrum?::A wholly separate AWS service (2016) that is Facebook's Presto, rebranded — not mentioned in the Redshift paper at all — versus Spectrum, which is a feature of the Redshift service's own compute layer. #flashcards/cmu-adb/lec22

What are the only two query-plan adaptivity mechanisms the Redshift paper discloses, per the lecture?::A vectorized-first string-function fallback (falls back to a slower Unicode-correct path if the fast-path assumption is wrong), and adaptively oversizing a hash join's build-side Bloom filter when the hash table is spilling to disk. #flashcards/cmu-adb/lec22

What is Redshift's Query Rewriting Framework (QRF), and what does Pavlo compare it to from the immediately preceding lecture?::A DSL-based pattern-matching and transformation-rule system for one-off query-plan fixes, layered on the stock Postgres optimizer — philosophically the same as Yellowbrick's own hardcoded, per-customer rule-patching approach. #flashcards/cmu-adb/lec22

What is AZ64, and what does the lecture say about its documentation?::Amazon's proprietary compression encoding for Redshift Managed Storage data, claimed comparable-but-faster than Snappy — with no public technical documentation beyond a presumed (deliberately unread) patent filing. #flashcards/cmu-adb/lec22

Per the lecture's advice for Redshift Spectrum star-schema workloads, where should fact tables vs. dimension tables be stored, and why?::Fact tables on S3 (queried via Spectrum), dimension tables in Redshift Managed Storage — so the optimizer has real ANALYZE-derived statistics on the dimension side to inform hash-join build-side selection. #flashcards/cmu-adb/lec22

Why, per Pavlo, do academic papers more often benchmark TPC-H while commercial vendors (including Redshift) more often report TPC-DS?::TPC-DS (with CTEs and more complex joins) requires a substantially more capable optimizer and is harder to implement correctly — a higher bar for an academic project, but a more realistic stress test for a mature commercial system. #flashcards/cmu-adb/lec22

What is the "innovator's dilemma," as Pavlo applies it to explain Snowflake's rise over Oracle/Teradata/the cloud giants?::Incumbents already earning substantial revenue from an existing product are disincentivized from building a disruptive replacement that would cannibalize that revenue, leaving room for a newcomer with nothing to protect to capture the new market first. #flashcards/cmu-adb/lec22

What is the lecture's (and the course's) closing thesis about OLAP database internals?::Techniques like vectorized execution, push-based processing, and query compilation have become commoditized — available even via open-source engines (Velox, DataFusion) — so genuine competitive differentiation has shifted to front-end user experience and query-optimizer quality. #flashcards/cmu-adb/lec22

Was Lecture 22 (Amazon Redshift) taught by a guest speaker, and what was notable about its place in the course?::No — confirmed from the full transcript that Andy Pavlo taught it himself; it is the final lecture of the entire 15-721 course, explicitly closing the "real production systems" arc that ran from Lecture 17 (BigQuery) through Lecture 21 (Yellowbrick). #flashcards/cmu-adb/lec22
