---
title: "Lecture 5 — Log-Structured Database Storage ✸ SingleStore Database Talk"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 5
tags: [book-notes, databases, storage, lsm-trees, course-notes]
status: done
---

# Lecture 5 — Log-Structured Database Storage ✸ SingleStore Database Talk

> [!cite] Source reference
> *CMU 15-445/645: Intro to Database Systems (Fall 2025)*, Lecture 5: "Log-Structured Database Storage." Instructor: Andy Pavlo, Carnegie Mellon University. Guest speaker (Database Flash Talk, ~1:07:21–1:17:51): Joseph Victor, SingleStore. Video: [#05 - Log-Structured Database Storage ✸ SingleStore Database Talk — YouTube](https://www.youtube.com/watch?v=2_sTdS4h-bY&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=5), published 11 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Fetched (transcript extracted) 2026-12-28. Stated runtime: 1:19:19. This note is built from the lecture's full auto-generated transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Log-structured storage (LSM trees) trades expensive in-place updates for cheap sequential appends by buffering writes in an in-memory mem-table and periodically flushing it to immutable, sorted SS-tables on disk — and the entire design then revolves around one unavoidable tax, compaction, which you can tune toward fast writes (universal compaction) or fast reads (leveled compaction), but never eliminate.

## Why this matters
This is lecture 5 of 25. Lecture 3 covered tuple-oriented (slotted-page) storage, the default for row stores like Postgres and Oracle. This lecture introduces the two major alternatives: index-organized storage (SQLite, InnoDB) and log-structured storage (LSM trees — RocksDB, LevelDB, Cassandra, and the storage engine underneath many "new" distributed databases). The LSM-tree material matters far beyond this course: it's the default storage engine choice for almost every write-optimized system built in the last 15 years, and understanding its write/read/space-amplification trade-off triangle is a prerequisite for reasoning about RocksDB, Cassandra, HBase, CockroachDB (which started on RocksDB), TiDB, and dozens of other systems. The lecture closes with a guest "Database Flash Talk" from SingleStore engineer Joseph Victor, who frames the row-store-vs-column-store divide this lecture is building toward (fully covered in Lecture 6) and explains SingleStore's niche as a column store with row-store tricks bolted on.

## Direct quotes from the source
> [!quote] On why log-structured storage exists at all
> "because of this... issues, there's a different way to store data called log structured storage... instead of doing in-place updates, the only thing we can do is append new records to data pages." (32:42–33:16)

> [!quote] On the core write/read trade-off
> "we're making this trade-off to make our writes go faster in exchange for slower reads, but we can add some additional data structures to make sure the reads aren't as bad." (42:11–42:20)

> [!quote] On why leveled compaction helps reads
> "when I do the compaction down to the second level... since now they're non-overlapping key ranges. If I need key Q, I know I only have to go look in [one] SS table." (52:01–52:15)

> [!quote] On RocksDB's lineage and its very first change
> "Rox DB was created by Facebook... it's actually a fork of something called level DB that came out of Google. This is built by Jeff Dean and the people working on bigtable... What's the first thing Facebook did when they forked level DB to RocksDB? ... Removed [m]mapAP, right? That is the very first thing they did... and switch to a buffer[pool] manager." (1:01:29–1:02:23)

> [!quote] Joseph Victor (SingleStore) on the fundamental row-store vs. column-store split
> "there's a fundamental fact of the universe: no column store will ever be as fast as [a] row store on point queries. And so, like, if you have a database, it's either a column store for analytics or a row store for transactional workloads... but that's what single store is. It's a hybrid row store/column store thingy." (1:13:03–1:13:27)

> [!quote] Joseph Victor on what SingleStore actually is
> "It would not be fair to say that we're some kind of Frankenstein thing. We're a column store with tricks is what we are. We're a column store with a row store bolted onto it that is... the first segment of that column store, and it's used to store the hot rows." (1:13:35–1:13:51)

## The chapter in full (so you never need to go back to the source)

### 1. Buffer pool optimizations, continued from Lecture 4 (4:36–17:16)
Before log-structured storage, Pavlo finishes three buffer-pool optimizations postponed from the prior lecture — these are things the DBMS can do that the OS's generic page cache cannot, because the DBMS (unlike the OS) knows the query plan:
- **Multiple buffer pools.** Instead of one monolithic buffer pool, split it into sub-pools — one per database, per table, or per page type (index pages vs. table pages) — each with its own eviction policy and page table. Benefits: tailored eviction decisions per workload, and reduced latch contention since concurrent workers no longer fight over one shared data structure. Routing a request to the right pool is done either by parsing the object ID out of the record ID (used by enterprise systems like DB2, which lets you declare a buffer pool per table/index/blob type) or by hashing the record ID mod the number of pools (MySQL's simpler approach). Invariant: any given physical page lives in exactly one pool at a time — never duplicated, to avoid write-consistency problems.
- **Pre-fetching.** Because the DBMS knows the query plan in advance, it can prefetch pages before they're needed. A sequential scan prefetches the next pages exactly like OS read-ahead would. But for a tree index (e.g., a B+Tree) scanning leaf nodes, the DBMS can prefetch the *correct* non-sequential leaf pages (e.g., page 3 and page 5, skipping 4) because it understands the index structure — something generic OS read-ahead cannot do, since the OS has no idea what the page contents mean.
- **Scan sharing (synchronized scans).** If query Q1 is already sequentially scanning table A and query Q2 arrives wanting to scan the same table, Q2 piggybacks on Q1's cursor instead of restarting from page 0 — reading whatever pages Q1 happens to be reading right now, then separately circling back to pick up pages it missed before Q1 started. This is distinct from result caching (reusing a finished query's output) — scan sharing operates at the lowest I/O level, sharing physical page reads across structurally different queries that happen to scan the same data. Supported by DB2, SQL Server, Teradata; Postgres is a notable top-tier exception that lacks it. Oracle has a weaker version that requires byte-for-byt-identical query text (hashed) to match, so trivial differences like capitalization or whitespace defeat it.

### 2. Tuple-oriented storage, refresher (17:16–25:40)
Quick recap of Lecture 3's slotted-page architecture: each page has a header (checksum, version, etc.), a slot array that grows from one end of the page, and tuple data that grows from the other end. The slot array provides indirection — tuples can be moved/compacted within a page by updating only their slot-array offset. Record IDs combine a file ID, page ID, and slot number. Reads are simple: look up the record ID (often via a separate index), find the page via the page directory, fetch it if not cached, jump to the right slot. Writes are the problem: inserts are cheap (just find a free slot or allocate a new page), but updates that don't fit in the original slot degenerate into a delete-then-insert.

### 3. Limitations of tuple-oriented storage, and the motivation for alternatives (25:40–32:42)
Three structural problems drive the search for alternative storage layouts:
1. **Double lookup cost.** To use a secondary index to find a tuple, you first look up the index (key → record ID), then separately fetch the page for that record ID — two lookups where one might suffice.
2. **Fragmentation and I/O waste.** Slot-array/tuple-data alignment never lines up perfectly, wasting space; and updating one small attribute may force reading/writing an entire large page.
3. **No in-place updates on some storage substrates.** Some storage systems are append-only by design — HDFS, Google's Colossus, and object stores like S3 only let you create new objects, never mutate bytes in place. If your underlying storage can't do in-place writes at all, your DBMS *must* use an append-based data layout.

**Index-organized storage** (covered first, as a partial fix for problem 1): instead of an index's leaf nodes storing record IDs that point elsewhere, store the full tuple directly in the leaf node. This collapses the two-lookup problem into one: traverse the tree (B+Tree, skip list, trie — any sorted structure), land on a leaf, binary-search a key→offset array, and the tuple is right there. SQLite and MySQL/InnoDB use this as their default table organization; Oracle and SQL Server support it as an opt-in table option. It does not solve the write-amplification or fragmentation problems — those motivate log-structured storage.

### 4. Log-structured storage (LSM trees) — core design (32:42–40:39)
**Origin**: LSM trees (log-structured merge trees) date to a 1996 paper by the same author behind the LRU-K buffer-replacement algorithm covered in Lecture 4, building on late-1980s/early-1990s log-structured *file systems*.

**Core idea**: abandon in-place updates entirely. The only operations are `put` (insert/update, semantically — a new record is physically appended) and `delete` (also implemented as an appended tombstone record, not a physical removal). All inserts and updates become sequential appends, trading random I/O for sequential I/O — exactly the performance lever the course has been emphasizing all semester.

**Two core data structures**:
- **Mem-table**: an in-memory, sorted data structure (B+Tree, skip list, trie — implementation detail) holding the most recent writes. Because it's in memory, in-place updates inside the mem-table are fine — overwriting key 101's value multiple times just keeps the latest version, no history retained. Durability is handled by also appending puts to a separate write-ahead log on disk before a transaction is considered committed (mentioned but deferred to a later lecture).
- **SS-table (Sorted String Table)**: an immutable, on-disk file. When the mem-table fills up (e.g., a few hundred MB), its entire sorted contents are flushed to a brand-new SS-table on disk, and a fresh empty mem-table is started. Within one SS-table, records are sorted by key, low to high. Across multiple SS-tables, files are ordered newest-to-oldest (e.g., via a timestamp in the filename).

### 5. Reads and deletes in a log-structured system (40:39–45:10)
**Read path for key K**: check the mem-table first (it has the newest data). If absent there, check SS-tables starting from the newest, since a key may exist in multiple SS-tables at different ages — always trust the newest version found. In the worst case, a read checks every SS-table, which is the expensive side of this trade-off. To avoid blind linear scans across files, systems maintain an in-memory **summary/filter structure** per SS-table — either a Bloom filter (probabilistic "might exist" check for point lookups, with possible false positives) or a key-range filter (for range scans, telling you a range definitely can't contain the key).

**Deletes** are cheap by construction: rather than fetching a page and marking a tuple as deleted (the tuple-oriented-storage approach), you simply append a delete/tombstone record for that key to the mem-table. Any later read that encounters the tombstone before an older `put` for the same key knows to treat the key as logically absent, even though old physical copies may still exist in older SS-tables until compaction removes them.

### 6. Compaction — the mechanism (45:10–50:04)
Because puts and deletes just keep accumulating as separate records, a key updated 1,000 times generates 1,000 SS-table entries even though only the latest matters. **Compaction** is the background process that merges SS-tables and discards superseded/tombstoned entries. It's triggered by policy — SS-table size thresholds, number of overlapping key ranges, etc.; RocksDB exposes several tunable triggers. Compaction is explicitly a resource trade-off against live query execution, analogous to the background page-cleaner/writer trade-off from the buffer-pool discussion: spend too much background effort on compaction and foreground query latency suffers; too little and SS-table/read-amplification balloons.

**The merge algorithm** (sort-merge, like the join algorithm covered two weeks later): given two (or more) SS-tables ordered newest-to-oldest, walk two cursors in sorted-key order. Whichever cursor points at the smaller key gets copied into the new merged SS-table and advances. When both cursors point at the same key, only the entry from the *newer* SS-table is kept and the older one is discarded. This naturally drops dead puts and resolves tombstones — this is where space gets reclaimed.

### 7. Leveled compaction (50:04–59:06)
**Leveled compaction** organizes SS-tables into levels of increasing size. Level 0 is special: it receives fresh mem-table flushes directly, so its SS-tables can have *overlapping* key ranges (e.g., one file spans A–R, another E–T, another B–Q) — a read for key Q in level 0 may need to check every file. Once level 0 fills (by size or file-count trigger), its files are merged via the sort-merge process above into level 1, producing SS-tables with **non-overlapping** key ranges. This is the critical property: once a level has non-overlapping ranges, a point lookup for a key needs to check at most one SS-table per level below level 0. The same key can appear redundantly at multiple levels simultaneously (level 0 and level 1, say) during the window before the next compaction clears it out; higher (newer) levels always win on conflict. The cost: compaction at level N must read the entire overlapping dataset in and write a comparable amount back out — "if I have 10 gigabytes of data on level one, I run compaction, I'm going to have to read 10 gigabytes in and I might be writing out another 10 gigabytes." The number of levels is not fixed in advance; it grows as needed, and in practice systems like RocksDB end up with a small number of levels where the bottom level holds most of the data in very large files. Leveled compaction optimizes for **read-heavy** workloads at the cost of more total compaction I/O.

### 8. Universal compaction (59:06–1:01:09)
**Universal compaction** keeps a single tier of SS-tables (no leveling) and merges files more surgically/opportunistically — e.g., merge three adjacent same-generation SS-tables into one larger one, repeat — rather than always reshuffling an entire level. This avoids leveled compaction's full level-rewrite amplification. It's well suited to workloads that are write/insert-heavy and mostly care about *recent* data — the lecture's example is time-series data (room temperature), where a query almost always wants the last few minutes, not data from a year ago, so lookups naturally resolve against the newest SS-tables first. This is the classic write-vs-read trade-off restated: universal compaction optimizes writes at a cost to worst-case point-lookup speed, the mirror image of leveled compaction.

### 9. Log-structured storage in industry (1:01:09–1:04:07)
LSM trees have become extremely common in the last ~15 years, substantially due to **RocksDB**. RocksDB supports both leveled and universal compaction (leveled is the default) and has become the embedded storage engine underneath many newer systems (e.g., early CockroachDB used it before eventually rewriting their own storage layer). RocksDB itself is a Facebook/Meta fork of Google's **LevelDB**, which was built by Jeff Dean's team (the BigTable people). The very first change Facebook made when forking LevelDB into RocksDB: ripping out `mmap()` and replacing it with an explicit buffer-pool manager — directly echoing Lecture 4's argument that `mmap()` is unsuitable as a DBMS's primary storage-management mechanism.

**The core cost of LSM trees — write/read/space amplification**: a tuple updated once but never touched again may still get read and rewritten multiple times as it migrates through successive compactions, something that never happens in tuple-oriented storage (write once to a page, done). This is explicitly *not* uniformly bad for read-heavy workloads — ClickHouse, named directly by Pavlo, is a counter-example of an LSM-based system that performs very well for reads — because systems layer additional mitigations on top of the base LSM design (deferred to the next lecture).

### 10. SingleStore Database Flash Talk — guest speaker Joseph Victor (1:07:19–1:17:51)
Joseph Victor, an engineer at **SingleStore**, gave a guest "Database Flash Talk." Key points:
- **Two broad database workload categories.** OLTP (online transaction processing): high concurrency, small point reads/writes, millisecond SLAs, strict ACID requirements (e.g., bank transactions, e-commerce checkouts). OLTP systems use row-oriented structures (B-trees, skip lists) because every row must be independently findable and updatable fast. Examples: Postgres ("basically synonymous with OLTP these days"), Oracle, SQL Server, CockroachDB, Spanner.
- OLAP (online analytical processing): large bulk/reporting queries that can take minutes to days, scanning terabytes-to-petabytes. These use column-oriented data structures, which are dramatically faster at scanning but structurally bad at single-row updates. Examples: Snowflake, ClickHouse, Redshift, BigQuery, Vertica.
- **Why not one data structure for both?** Victor frames it as near-physical law: "no column store will ever be as fast as a row store on point queries," and a column store that's fast at scans is structurally bad at concurrent single-row writes. Most databases pick one side.
- **What SingleStore actually is.** Not a "Frankenstein" hybrid, but (in Victor's framing) a column store with a row store "bolted onto it" as the first, hot segment — plus tricks: a column-store encoding made seekable, secondary hash indexes recording per-row offsets for fast seeks, and row-store-style locking for concurrency control over the column-store data. The result: decent (not row-store-class, but workable) transactional performance without sacrificing scan throughput. SingleStore also still offers dedicated in-memory row-store tables (a holdover from its earlier identity as MemSQL, before the product and name shifted away from being primarily an in-memory row store).
- **Benchmark positioning.** SingleStore is competitive with dedicated OLAP systems (Snowflake, BigQuery, ClickHouse) on analytical benchmarks like TPC-H/TPC-DS, where pure OLTP systems "don't stand a chance." It can *also* complete transactional benchmarks like TPC-C, where pure OLAP systems like Snowflake simply fail to run at all. Victor's claim: SingleStore may be the only commercially available system that can complete both benchmark families (he notes some academic systems may also manage this). His own summary: "an analytical database that doesn't fall over under high concurrency or point workloads" — good for dashboards, logistics, manufacturing, streaming AI, and other mixed workloads.
- The talk was cut short for time before a planned second half on modern cloud systems; Pavlo notes it sets up Lecture 6 (column stores) directly.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Mem-table | In-memory sorted structure holding the newest writes; supports in-place updates since it's volatile | Foundation of every LSM-tree discussion |
| SS-table | Immutable, sorted, on-disk file produced by flushing a full mem-table | Compaction, read-path discussions |
| Compaction | Background merge of SS-tables that drops superseded puts/tombstones and reclaims space | Lecture 6 (mitigations), real-world LSM tuning |
| Leveled compaction | Multi-level SS-table organization with non-overlapping ranges per level below L0 | Read-optimized LSM configurations (RocksDB default) |
| Universal compaction | Single-tier, more surgical merging; optimized for recent-data-heavy writes | Write-optimized LSM configurations, time-series stores |
| Write/read/space amplification | The LSM tax: a tuple may be re-read/re-written multiple times across compactions | ClickHouse and other LSM-based systems' mitigation strategies (Lecture 6) |
| Index-organized storage | Storing full tuples directly in index leaf nodes, collapsing the index→heap double lookup | SQLite, InnoDB default table organization |
| Scan sharing | Multiple concurrent queries piggybacking on one physical page-read cursor | Query execution lectures |
| Row store vs. column store | Row-oriented (OLTP, point lookups) vs. column-oriented (OLAP, scans) storage layout | Lecture 6 (Column-Store Databases), in full |

## Explain it simply (the Feynman test)
Imagine your kitchen junk drawer (that's your database). The normal way to "update" something is to dig into the drawer, find the exact item, and replace it in place — easy to find things later, but digging and rearranging constantly is slow and messy (that's tuple-oriented storage with in-place updates).

Log-structured storage instead works like a diary you never erase: every time something changes, you just write a new line at the top — "replaced the batteries," "threw out the dead batteries," never going back to cross anything out. Writing is now instant — always just add a new line (an append). But if you want to know "what's currently in the drawer," you have to read backward through potentially the *entire* diary, because the true current state is whatever the most recent line said. That's the trade: writes become trivially fast, reads become a treasure hunt through history.

To keep the treasure hunt manageable, you periodically rewrite the diary into a clean, sorted, de-duplicated summary — crossing out anything superseded or declared "removed," keeping only the latest fact per item — and you file the old diary pages away. That cleanup pass is **compaction**. Do it less often and more loosely ("universal compaction") and you favor fast new diary entries. Do it thoroughly and in strict, non-overlapping chunks ("leveled compaction") and you favor being able to quickly answer "what's the current state of item X?" without flipping through every page.

The Bloom filter / summary table is like a sticky note on each old diary page roughly saying "this page probably/definitely doesn't mention milk" — so you don't waste time re-reading pages that can't possibly have what you're looking for.

## First-principles breakdown

**Claim examined**: "Log-structured storage makes writes fast by making reads potentially slower, and compaction is the unavoidable price of that trade."

1. **Plain restatement**: because LSM trees never overwrite data in place, every logical update becomes a new physical append — fast to write, but it leaves behind multiple, non-consolidated versions of the same logical key scattered across files, each of which a future read might need to check.
2. **Ground truths underneath this**: (a) sequential appends to a log are strictly cheaper than random in-place writes, independent of storage medium (this is the reason append-only object stores like S3/Colossus/HDFS even exist as a category); (b) correctness requires that a read always surface the *newest* version of a key among however many stale copies exist; (c) the number of stale copies grows without bound unless something actively merges and discards them — that something is compaction, and it is not optional, only schedulable.
3. **Why compaction can't be free**: compaction is bounded below by needing to read every byte it's about to discard-or-keep and write out whatever survives. You cannot "skip" this work; you can only choose *when* (how aggressively) to pay it — pay a little, often, in small merges (universal), or pay more, rarely, in big, structured level rewrites (leveled) that buy you a stronger invariant (non-overlapping ranges) in exchange.
4. **Boundary condition this reveals**: the entire leveled-vs-universal choice is really a single knob — "how much do you care about worst-case point-read latency vs. worst-case write/compaction I/O" — and the right setting is a direct function of your workload's read:write ratio and recency sensitivity, not a property of the LSM tree abstractly. A time-series workload that only cares about "the last 10 minutes" (Pavlo's own example) gets to cheat the trade-off almost for free, because its reads concentrate exactly where universal compaction already keeps the freshest, most-searched data.
5. **Rebuilt plainly**: an LSM tree is not "slow at reads" or "fast at writes" in the abstract — it is a tunable surface, and the specific compaction policy you choose is where you spend the one unavoidable resource (I/O) that both reads and writes ultimately compete for.

## Visual representation

### LSM-tree structure: mem-table, flush, and leveled SS-tables
```mermaid
flowchart TD
    W[Writes: put / delete] --> MT["Mem-table (in-memory, sorted,\nin-place updates OK)"]
    MT -->|flush when full| SS0A["SS-table (Level 0)\noverlapping key ranges"]
    MT -->|next flush| SS0B["SS-table (Level 0)\noverlapping key ranges"]
    SS0A -->|compaction merge| SS1A["SS-table (Level 1)\nnon-overlapping range A-M"]
    SS0B -->|compaction merge| SS1B["SS-table (Level 1)\nnon-overlapping range N-Z"]
    SS1A -->|compaction merge| SS2["SS-table (Level 2, largest)\nnon-overlapping range A-Z"]
    SS1B -->|compaction merge| SS2

    style MT fill:#2b5,color:#fff
    style SS0A fill:#555,color:#fff
    style SS0B fill:#555,color:#fff
```
Reads check the mem-table first, then walk levels newest-first; Level 0 may require checking multiple overlapping files, while Level 1+ guarantees at most one file per level per key.

### Compaction flow (sort-merge of two SS-tables)
```mermaid
flowchart LR
    A["SS-table (newer)\ndel 100, put 101=A1, put 102=B1, put 103=X"] 
    B["SS-table (older)\nput 101=A0, put 102=B0, del 103"]
    A --> M{"Sort-merge cursor:\nsame key → keep newer,\ndrop older"}
    B --> M
    M --> C["New compacted SS-table\ndel 100, put 101=A1, put 102=B1, put 103=X"]
```

## Worked example — built directly in your vault
Built `Examples/Lecture5-lsm-compaction.py`: a small, in-memory simulation of the exact sort-merge compaction algorithm walked through on the whiteboard at ~47:40–49:55 (two SS-tables merged into one, discarding superseded puts and resolving tombstones), plus a leveled-compaction driver that flushes mem-table-sized batches into Level 0 and merges them down into non-overlapping Level 1 ranges, matching the Level 0 → Level 1 example at ~50:51–53:04. This is deliberately a toy, single-process model — no real file I/O, no Bloom filters, no concurrency — built purely to make the merge/discard logic and the "overlapping vs. non-overlapping key ranges" property visible and testable in isolation, exactly as the lecture builds it up on slides before any real system's complexity (RocksDB's actual implementation) gets layered on.

## Real-world implementation guide
1. If you're choosing a storage engine for a write-heavy service (high insert/update volume, append-like access patterns — logging, time-series, event streams), default to an LSM-based store (RocksDB, Cassandra, ScyllaDB) rather than a B-tree-based one, and expect to actively tune compaction rather than treat it as a black box.
2. Pick leveled compaction when point-read latency matters most and writes can tolerate more background I/O (e.g., a user-facing key-value lookup service). Pick universal/tiered compaction when writes dominate and reads skew toward recent data (e.g., metrics ingestion, time-series).
3. Budget for compaction as a first-class operational cost, not an afterthought: monitor write amplification (bytes actually written to disk per logical byte written by the application) and read amplification (SS-tables touched per read) — both are standard RocksDB-exposed metrics.
4. If you're embedding RocksDB or a similar engine, don't assume defaults are right for your workload — level count, SS-table size per level, and compaction trigger thresholds are all tunable and workload-sensitive, per the lecture's own "it depends on the system, depends how you set it up."
5. Remember the fundamental row-store/column-store split Joseph Victor laid out: don't reach for a column store (ClickHouse, Snowflake, BigQuery) for a workload with frequent single-row point updates, and don't reach for a classic OLTP row store for huge analytical scans — pick based on your actual read/write/scan shape, not fashion.

Checklist for this week:
- [ ] Run `Examples/Lecture5-lsm-compaction.py` and modify it to add a third SS-table to the merge, confirming you understand how ties resolve by recency.
- [ ] Look up RocksDB's `level_compaction_dynamic_level_bytes` and `compaction_style` options (universal vs. leveled) to see how the lecture's two schemes map onto a real, widely-used system's actual configuration surface.
- [ ] Before Lecture 6, skim what a column store physically looks like — Pavlo explicitly says Lecture 6 "breaks your preconceived notion" of row-oriented storage, and Joseph Victor's talk assumes you'll have that context.

## What the source doesn't tell you — community perspective (web, 2024–2026)
- **Write amplification in RocksDB is a well-documented, actively-fought problem in production.** RocksDB's own engineering wiki and numerous production write-ups (e.g., from companies running RocksDB at scale) describe write amplification factors commonly in the 10–30x range for leveled compaction under heavy write load — meaning a single logical byte written by an application can cost 10–30 physical bytes written to disk over the key's lifetime, exactly the "read it in, write it out, over and over" cost Pavlo describes. Tuning (level sizing, `max_bytes_for_level_multiplier`, switching to universal compaction) is the standard mitigation. *(Source: RocksDB project wiki, "RocksDB Tuning Guide.")*
- **Cassandra's compaction strategy choice is treated as a first-order operational decision, not a tuning afterthought.** Cassandra documentation and community guidance explicitly recommend Size-Tiered Compaction Strategy (closely related to the lecture's "universal compaction") for write-heavy/insert-heavy workloads, and Leveled Compaction Strategy (matching the lecture's "leveled compaction") for read-heavy workloads with frequent updates to existing rows — directly confirming the lecture's read/write trade-off framing as a real, production-facing choice rather than an academic simplification. *(Source: Apache Cassandra documentation, "Compaction" section.)*
- **ClickHouse is the lecture's own named counter-example to "LSM trees are bad for reads," and the "how" is publicly documented.** ClickHouse uses a MergeTree engine family (LSM-like append-and-merge storage) but achieves strong read/scan performance through aggressive column-oriented storage, sparse primary indexes, and data skipping indexes layered on top of the merge-tree base — i.e., it pairs the lecture's LSM write strategy with the column-store scan strategy Joseph Victor describes, which is exactly the kind of "extra stuff you can do to mitigate the issues" Pavlo gestures at but defers to the next lecture. *(Source: ClickHouse documentation, "MergeTree engine family.")*

## Deeper commentary — how this applies to your setup specifically
Your Java/Spring/Oracle/MongoDB background means your default mental model of "update" is Oracle's in-place, slotted-page row store — exactly the tuple-oriented architecture this lecture frames as the *baseline* that log-structured storage departs from. The translation that matters most going forward: if you've ever used RocksDB-backed systems indirectly (Cassandra, CockroachDB, or even embedded RocksDB inside some Spring Boot services for local caching/state stores — e.g., Kafka Streams' state stores are RocksDB-backed), the "why are writes suddenly cheap but my point reads got weird latency spikes under heavy write load" behavior you may have seen in production is directly explained by this lecture's compaction trade-off, not a bug. If you're ever evaluating a new data store for a write-heavy service (event sourcing, audit logs, time-series metrics — all common in backend systems), this lecture gives you the actual vocabulary (leveled vs. universal compaction, write/read amplification) to ask vendors and docs the right tuning questions instead of treating the storage engine as a black box the way MongoDB's WiredTiger (itself LSM-adjacent, B-tree by default but with an LSM-tree option) often gets treated.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run and modify `Examples/Lecture5-lsm-compaction.py` to confirm you understand sort-merge compaction and the overlapping-vs-non-overlapping-range property before Lecture 6.
- [ ] Look at RocksDB's actual `compaction_style` options and connect each to "leveled" vs. "universal" as presented in this lecture.
- [ ] If you use Kafka Streams, Cassandra, or CockroachDB at work, check whether you know which compaction strategy they're running and why — this lecture gives you the vocabulary to find out.

## Questions / things to decide for your own vault
- Whether to track RocksDB/Cassandra production tuning notes (write/read amplification numbers from your own systems, if any) alongside this note as it gets referenced again in later LSM-adjacent lectures.
- Whether to build a second, slightly larger worked example later (once indexes/B+Trees are covered) comparing LSM-tree point-read latency against a B+Tree-based index under the same synthetic workload.

## Practice
- Exercises: [[Lecture 5 - Exercises]] · Answers: [[Lecture 5 - Exercises - Answers]]
- Quiz: [[Lecture 5 - Quiz]] · Answers: [[Lecture 5 - Quiz - Answers]]
- First-principles assignments: [[Lecture 5 - First-Principles Assignments]] · Answers: [[Lecture 5 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture5`

## Sources (external, beyond the original material)
- [RocksDB Tuning Guide — RocksDB Wiki](https://github.com/facebook/rocksdb/wiki/RocksDB-Tuning-Guide) — write-amplification figures and leveled-compaction tuning
- [Apache Cassandra: Compaction — Cassandra documentation](https://cassandra.apache.org/doc/latest/cassandra/managing/operating/compaction/) — Size-Tiered vs. Leveled compaction strategy guidance
- [ClickHouse MergeTree engine family — ClickHouse documentation](https://clickhouse.com/docs/engines/table-engines/mergetree-family/mergetree) — how ClickHouse pairs LSM-style merging with column-store scan performance
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes
- [SingleStore](https://www.singlestore.com/) — guest speaker's company, referenced in the Database Flash Talk

## Footnotes
[^1]: O'Neil, Patrick; Cheng, Edward; Gawlick, Dieter; O'Neil, Elizabeth. "The Log-Structured Merge-Tree (LSM-Tree)." 1996 — the paper Pavlo references as the origin of LSM trees, by the same author as the LRU-K buffer-replacement paper from Lecture 4, cited at ~33:50–34:08.
[^2]: RocksDB's fork lineage from LevelDB (Google/Jeff Dean, BigTable team) to Facebook/Meta's RocksDB, and the removal of `mmap()` as its first change, discussed at ~1:01:29–1:02:23.
[^3]: Joseph Victor (SingleStore), Database Flash Talk, ~1:07:19–1:17:51 — OLTP/OLAP workload taxonomy, SingleStore's hybrid column-store-with-row-store-bolted-on architecture, and benchmark positioning (TPC-H/TPC-DS vs. TPC-C).

## Claude's pick — what I'd flag as most important
- The single most reusable idea: leveled vs. universal compaction is really one tunable knob (worst-case read latency vs. worst-case write/compaction I/O), and the right setting is a function of your workload's read:write ratio and recency sensitivity — not a property of "LSM trees" as a category.
- Joseph Victor's "fundamental fact of the universe" framing (no column store beats a row store on point queries, and vice versa for scans) is worth carrying into Lecture 6 as the exact question that lecture answers in full.
- The RocksDB/LevelDB fork story — and the fact that the very first change was ripping out `mmap()` — is a concrete, memorable confirmation of Lecture 4's abstract argument against `mmap()` as DBMS storage, from a real, widely-deployed system.

## Related
- Previous: [[Lecture 4 - Memory Management and Buffer Pools]]
- Next: [[Lecture 6 - Column-Store Databases]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
