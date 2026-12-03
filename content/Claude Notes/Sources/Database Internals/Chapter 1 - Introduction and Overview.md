---
title: "Chapter 1 — Introduction and Overview"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 1
tags: [book-notes, databases, storage-engines, distributed-systems]
status: done
---

# Chapter 1 — Introduction and Overview

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 1: "Introduction and Overview," pages 7–23. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every storage engine is a particular answer to three design questions — how it buffers writes, whether its files are mutable or immutable, and whether it keeps data in key order — and those three answers explain almost every tradeoff in the rest of the book.

## Why this matters
This chapter sets up the vocabulary for the entire book: DBMS architecture, memory vs. disk storage, row vs. column layout, data/index file organization, and the buffering/immutability/ordering framework. Part I (B-Trees, file formats, transactions, LSM trees) and Part II (distributed systems) both repeatedly fall back on these terms, so getting the definitions precise here pays off for all 13 remaining chapters.

## Direct quotes from the source
> [!quote] On why this chapter exists
> "Terminology can sometimes be ambiguous and hard to understand without a complete context. For example, distinctions between column and wide column stores that have little or nothing to do with each other, or how clustered and nonclustered indexes relate to index-organized tables. This chapter aims to disambiguate these terms and find their precise definitions."

> [!quote] On in-memory vs. disk-based systems
> "It is unfair to say that the in-memory database is the equivalent of an on-disk database with a huge page cache. Even though pages are cached in memory, serialization format and data layout incur additional overhead and do not permit the same degree of optimization that in-memory stores can achieve."

> [!quote] On choosing row vs. column layout
> "To decide whether to use a column- or a row-oriented store, you need to understand your access patterns. If the read data is consumed in records ... the row-oriented approach is likely to yield better results. If scans span many rows, or compute aggregate over a subset of columns, it is worth considering a column-oriented approach."

> [!quote] On the book's recurring framework
> "Storage structures have three common variables: they use buffering (or avoid using it), use immutable (or mutable) files, and store values in order (or out of order). Most of the distinctions and optimizations in storage structures discussed in this book are related to one of these three concepts."

## The chapter in full (so you never need to go back to the source)

### DBMS architecture
There is no single blueprint for a database management system, but most systems converge on a similar layered architecture (Figure 1-1):

- **Transport subsystem** — accepts client requests (usually queries in some query language) and also handles node-to-node communication inside a cluster. Split into **client communication** and **cluster communication**.
- **Query processor** — the transport layer hands the query to a **query parser**, which parses, interprets, and validates it; access control checks happen here too, since they can only be done fully once the query is interpreted.
- **Query optimizer** — eliminates impossible/redundant parts of the query and picks the most efficient **execution plan** (a sequence of operations), using internal statistics (index cardinality, approximate intersection size) and data placement (which cluster nodes hold the data, and the transfer cost). The same query can have multiple valid execution plans of differing efficiency; the optimizer's job is to pick the best one.
- **Execution engine** — carries out the execution plan, collecting results of local and remote operations. Remote execution may involve writing/reading data on other cluster nodes, and replication.
- **Storage engine** — executes local queries, and is itself composed of:
  - **Transaction manager** — schedules transactions so they can't leave the database logically inconsistent.
  - **Lock manager** — locks database objects for running transactions so concurrent operations don't violate physical data integrity.
  - **Access methods (storage structures)** — manage how data is organized on disk: heap files, B-Trees, LSM Trees, etc.
  - **Buffer manager** — caches data pages in memory.
  - **Recovery manager** — maintains the operation log and restores system state after a failure.
  - Transaction manager + lock manager together are responsible for **concurrency control**: guaranteeing logical and physical data integrity while keeping concurrent operations as efficient as possible.

### Memory- versus disk-based DBMS
**In-memory (main memory) DBMS** store data primarily in RAM and use disk only for recovery/logging. **Disk-based DBMS** hold most data on disk and use memory mainly as a cache or temporary store. Both types touch disk to some degree, but main-memory databases keep almost everything in RAM.

Memory access is several orders of magnitude faster than disk access, which makes memory attractive as primary storage, and cheaper RAM makes this more economical over time. But RAM is still far more expensive per gigabyte than SSD/HDD, and — critically — **RAM is volatile**: crashes, software errors, and power loss can destroy its contents. That volatility, not raw performance, is the actual limiting factor on in-memory databases' growth, since disks remain cheaper and operationally simpler to keep durable (uninterrupted power supplies and battery-backed RAM are possible but add operational cost). The book flags **Non-Volatile Memory (NVM)** as a maturing technology (as of 2019) that could reduce or remove the read/write latency asymmetry and allow byte-addressable persistent access — see "What the source doesn't tell you" below for how this actually played out.

Besides storage medium, memory- and disk-based systems differ in which **data structures** they can use. In memory, pointer-chasing is cheap and random access is fast, so you have a large pool of candidate data structures and optimizations unavailable on disk. Disk-based structures, by contrast, tend toward **wide and short trees** (fewer levels, more fanout per node) because disk seeks are the expensive operation to minimize. Handling variable-size data is also harder on disk (needs careful serialization) versus memory (often just a pointer).

An important caveat the book states explicitly: **an in-memory database is not simply "a disk-based database with a huge page cache."** Even with everything cached, the serialization format and on-disk-oriented data layout still impose overhead a true in-memory engine avoids by design.

**Durability in memory-based stores.** Since RAM isn't durable, in-memory engines still maintain an on-disk backup:
1. Every operation's result is first written to a sequential **write-ahead log** before being considered complete (full mechanics in "Recovery," Chapter 5).
2. To avoid replaying the entire log on startup, a **backup copy** is maintained as a sorted on-disk structure, updated asynchronously and in batches (decoupled from the client request path) to reduce I/O operations.
3. Log records are applied to the backup in batches; once a batch is applied, the backup represents a consistent snapshot as of that point, and the log entries up to there can be discarded. This process is **checkpointing** — it shortens recovery time by keeping the on-disk backup close to current without blocking clients on every write.

Some datasets are a natural fit for memory-resident storage because they're bounded by a real-world ceiling (student records for a school, customer records for a company, store inventory) — each record is small (a few KB) and the total count is capped, so "fits entirely in RAM" is a realistic design assumption rather than wishful thinking.

### Column- versus row-oriented DBMS
A table is made of rows and columns; a **field** is one row/column intersection (a single typed value); a **row** is the set of fields that logically belong to one record (usually identified by a key). Tables can be partitioned **horizontally** (row-wise: values of the same row stored together) or **vertically** (column-wise: values of the same column stored together) — see Figure 1-2.

**Row-oriented layout.** Classic relational engines (MySQL, PostgreSQL, most traditional RDBMSs) store entire rows contiguously. This is efficient when an application reads/writes whole records together (e.g., a user's name + birth date + phone number read/written as a unit on registration). Because disk I/O happens in blocks, and a row-oriented block holds all columns for those rows, fetching a full record is cheap — but a query that only wants one column across many rows (e.g., "just the phone numbers") still pages in every other column's data along the way, which is wasteful. This efficiency for whole-record access is an instance of **spatial locality**: accessing one memory/disk location makes nearby locations likely to be accessed soon after.

**Column-oriented layout.** Engines like the historical pioneers MonetDB and C-Store (the open-source predecessor to Vertica), and modern formats/engines such as Apache Parquet, Apache ORC, RCFile, Apache Kudu, and ClickHouse, instead store each column's values contiguously (e.g., all `Symbol` values together, all `Date` values together, all `Price` values together for a stock-quotes table). This favors **analytical** workloads that scan one or a few columns across many rows and compute aggregates (trends, averages), since a single-column scan reads only the relevant data rather than dragging every field along. To reconstruct a full row for joins/filtering/multi-row aggregates, the engine needs metadata linking column values back to their row — either an explicit key per value (simple but duplicates data) or an **implicit/virtual ID** using the value's position/offset to map it back (saves space, used by many column stores).

**Distinctions and optimizations beyond storage order.** Columnar layout isn't just "transpose the table" — it unlocks further gains:
- **Cache and CPU efficiency** — reading many values of the same column in one pass improves cache utilization, and modern CPUs can apply **vectorized instructions** (SIMD — Single Instruction, Multiple Data) to process multiple same-typed values with one instruction.
- **Compression** — storing same-typed values together (numbers with numbers, strings with strings) compresses better, and lets the engine pick a compression algorithm suited to each column's data type.

**The actual decision rule** the book gives: if your workload mostly reads/writes whole records via point queries and range scans, go row-oriented; if your workload scans many rows but only a subset of columns to compute aggregates, go column-oriented. Access pattern, not data shape, drives the choice.

**Wide column stores** (BigTable, HBase) are a *different* taxonomy entirely from columnar analytical databases, and the book is explicit that conflating the two is a common terminology mistake. A wide column store represents data as a multidimensional sorted map: rows are indexed by a **row key**, related columns are grouped into **column families** (physically stored separately on disk), and within a family each column is identified by a **column key** (family name + qualifier), with column families additionally storing **multiple timestamped versions** of each value. The canonical example from the original Bigtable paper is the **Webtable**: pages keyed by reversed URL, with `contents` and `anchor` column families holding page content and incoming-link text respectively, each versioned by crawl timestamp (Figures 1-3 and 1-4 show the conceptual nested-map view versus the physical per-family-separate-files layout). This layout is optimized for retrieving data by a key or key sequence — closer in spirit to a row store (row-wise storage *within* each column family) than to an analytical column store.

### Data files and index files
A DBMS doesn't just drop records into flat OS files; it uses purpose-built file organization for three reasons: **storage efficiency** (minimize per-record overhead), **access efficiency** (locate records in as few steps as possible), and **update efficiency** (minimize on-disk changes per update). Records are looked up via a **search key**; **indexes** are auxiliary structures that locate records without scanning the whole table, built over a subset of identifying fields. Data and index files are typically kept separate, with index files smaller than data files; both are partitioned into **pages**, sized to one or more disk blocks.

Updates/deletes are rarely in-place: new/updated records are key/value pairs, and deletions are usually **tombstones** (deletion metadata: key + timestamp) rather than immediate erasure. **Garbage collection** later reclaims space by rewriting live records to a new location and discarding shadowed ones.

**Data files (primary files)** come in three flavors:
- **Heap-organized tables (heap files)** — records in no particular order, usually just write order; cheap to append (no reorganization needed) but need a separate index to make them searchable at all.
- **Hash-organized tables (hashed files)** — records placed into buckets by the hash of their key; within a bucket, append order or key order (for faster lookup).
- **Index-organized tables (IOTs)** — records stored in the index itself, in key order, so range scans are just a sequential scan of the index. Storing the record inside the index saves at least one disk seek versus a separate data file, because once you've found the key in the index you already have the record.

**Index files** map keys to record locations (file offsets/row locators, or bucket IDs for hash files) in the data file — except for IOTs, where the "data entry" in the index *is* the full record. The index over the primary (data) file is the **primary index**, generally built over the primary key (and implicitly created by the engine if the table doesn't declare one — e.g., MySQL InnoDB auto-adds an auto-increment column). Every other index is a **secondary index**; it can point directly at the data record (an offset) or indirect through the primary key. Primary index files hold one entry per key; secondary indexes may hold several entries per key, and multiple secondary indexes can all point to the same underlying record via different fields.

**Clustered vs. nonclustered**, independent of primary/secondary: an index is **clustered** if the data's physical order follows the search-key order (data lives in the same file, in key order); it's **nonclustered** (or unclustered) if the data lives in a separate file whose order doesn't follow key order (Figure 1-5). By definition, IOTs are always clustered (data *is* the index, in index order); primary indexes are usually clustered; secondary indexes are nonclustered by definition, since they exist precisely to provide access via a non-primary key.

**Primary index as indirection.** There's a genuine, unresolved tradeoff on whether secondary indexes should reference data **directly** (by file offset) or **indirectly** (through the primary key index) — Figure 1-6 contrasts the two. Direct offsets save a disk seek per lookup but mean every secondary index must be updated whenever the record moves (e.g., during a maintenance/compaction pass); indirection through the primary key avoids touching every secondary index on a move (only the primary index changes), at the cost of a second lookup on every read. This only matters once a workload has multiple secondary indexes and isn't pure read traffic — "update just a couple of indexes" is viable for read-heavy workloads but breaks down for write-heavy ones. MySQL InnoDB uses the indirection approach: a query against a secondary index first finds the primary key there, then does a second lookup in the primary index. A hybrid is also possible — store both an offset and a primary key, use the offset optimistically, and fall back to the primary-key lookup only if the offset turns out to be stale.

### Buffering, immutability, and ordering
The chapter closes by naming the three axes the rest of the book keeps returning to, independent of which concrete data structure (B-Tree, LSM Tree, or otherwise) a storage engine is built on:

1. **Buffering** — whether the engine collects data in memory before writing to disk, beyond the unavoidable minimum (every on-disk write happens in blocks, so some buffering always exists). The interesting question is *avoidable*, deliberate buffering — e.g., adding in-memory buffers to B-Tree nodes to amortize I/O cost ("Lazy B-Trees," Chapter 6), or the very different way two-component LSM Trees combine buffering with immutability.
2. **Mutability vs. immutability** — whether the structure reads a part of a file, updates it, and writes the result back to the *same* location, versus being **append-only** (updates always go to the end of the file, never overwriting in place). **Copy-on-write** is one immutability strategy: write the modified page to a *new* location rather than its original one. The common shorthand "LSM = immutable, B-Tree = in-place" is only a rough generalization — Bw-Trees, for instance, are B-Tree-inspired yet immutable.
3. **Ordering** — whether records are stored on disk in key order (so keys that sort near each other live in nearby disk segments) or out of order (typically insertion order). Ordering mostly determines whether you can efficiently **range-scan**, not just point-look-up. Storing out of order (e.g., Bitcask, WiscKey — both covered in Chapter 7 — write records directly to append-only files in arrival order) opens up write-time optimizations unavailable to an order-preserving structure.

### Summary (the book's own)
The chapter covers DBMS architecture and its primary components; contrasts memory- and disk-based stores (concluding disk-based structures matter for *both*, just for different purposes); contrasts column- and row-oriented systems and the access-pattern factors that should drive the choice; introduces data and index files as the starting point for "how is data actually stored"; and introduces buffering/immutability/ordering as the three recurring concepts used to characterize every storage engine discussed later in the book.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Transport subsystem | Accepts client queries and handles inter-node cluster communication |
| Query optimizer | Picks the cheapest execution plan among several logically equivalent ones |
| Storage engine | The local-query-executing layer: transaction mgr, lock mgr, access methods, buffer mgr, recovery mgr |
| In-memory DBMS | Primary store is RAM; disk used only for log/backup/recovery |
| Disk-based DBMS | Primary store is disk; memory used as cache |
| Checkpointing | Periodically applying log batches to the on-disk backup so old log entries can be discarded |
| Row-oriented store | Stores whole records contiguously; good for point queries / whole-record access |
| Column-oriented store | Stores each column contiguously; good for scans/aggregates over few columns, many rows |
| Wide column store | Multidimensional sorted map (row key → column family → column key → timestamped values); not the same taxonomy as column stores |
| Heap file | Records in write order, no inherent order, needs an index to be searchable |
| Hashed file | Records bucketed by key hash |
| Index-organized table (IOT) | Data stored inside the index itself, in key order; always clustered |
| Primary index | Index over the primary (data) file, usually over the primary key |
| Secondary index | Any non-primary index; nonclustered by definition; may hold multiple entries per key |
| Clustered index | Data's physical order follows the index key order |
| Nonclustered index | Data lives separately, not in key order |
| Tombstone | A deletion marker (key + timestamp) instead of an immediate physical delete |
| Buffering | Deliberately batching writes in memory before flushing to disk |
| Immutability | Append-only / copy-on-write; never overwrite a file location in place |
| Ordering | Whether on-disk records preserve key order (enables efficient range scans) |

## Explain it simply (the Feynman test)
Think of a library. A **row-oriented database** is like a library that keeps every book about one topic in its own labeled box: title, author, year, summary — all stuck together on one shelf. If you want "everything about one book," you grab one box and you're done. But if the librarian asks "what are all the publication years across every box?", you have to open *every single box* just to pull out one card from each.

A **column-oriented database** flips this: instead of boxes per book, there's one giant drawer just for titles, one just for authors, one just for years. Now "give me every publication year" is one drawer, no digging through boxes. But if you want "everything about one book," you now have to open three different drawers and find the matching slip in each — more work for that case.

An **index** is the library's card catalog: instead of walking every aisle to find a book ("full scan"), you look it up by title or author in the catalog, and it tells you exactly which shelf and slot to go to.

**Buffering** is the librarian not re-shelving a book the instant it's returned — they keep a cart of returned books by the desk and wheel the whole cart to the shelves once it's full, saving trips. **Immutability** is a library that never erases or overwrites a card in the catalog — instead, when a book moves, it writes a brand-new card and marks the old one "no longer valid," rather than scribbling out the old one. **Ordering** is whether the shelves are arranged alphabetically (so you can grab "everything from M to P" in one sweep) or just wherever a book happened to be shelved when it arrived (fine for finding one specific book, bad for grabbing a whole range at once).

## First-principles breakdown

**Claim: "Choose column-oriented storage for analytics, row-oriented for transactions."**

1. **State it plainly.** Physically grouping same-typed values together is better for scans over a few fields and many rows; physically grouping same-record values together is better for fetching/writing one whole record at a time.
2. **Ground truths this depends on.** (a) Disk/SSD I/O happens in fixed-size blocks, so whatever physically sits next to the data you want is "free" to fetch and whatever doesn't is wasted bandwidth — this is a *hardware* fact, not a database-design choice. (b) CPUs gain real throughput from applying one instruction to many values of the same type back-to-back (SIMD), which only works if those values are contiguous in memory. (c) General-purpose compression works better on a stream of same-typed values than on a heterogeneous stream — entropy coding exploits the narrower pattern space of a single type.
3. **What's empirical vs. assumed.** The row/column tradeoff is a well-established, mechanism-level consequence of block I/O and SIMD, not merely a widely repeated convention — it would hold on any hardware with block-granularity storage and type-homogeneous vectorized execution, which describes essentially all current server hardware. The book's claim is solid; what's *not* fully substantiated in this chapter is the sharp OLTP/OLAP split it's wrapped in.
4. **Rebuild independent of the book's framing.** The real variable isn't "is this an OLTP or OLAP system," it's "does a typical query touch most fields of few rows, or few fields of many rows." A system can have both query shapes simultaneously (this is precisely why HTAP and hybrid row+column engines exist, e.g., Postgres with a columnar extension, or SQL Server's columnstore indexes layered next to row storage).
5. **Boundary condition the chapter doesn't flag.** The "wide and short trees on disk because seeks are expensive" argument (under "Memory vs. disk-based DBMS") is specifically a **spinning-disk-era** argument about seek latency. On NVMe SSDs, random I/O cost is much closer to sequential I/O cost than it was for HDDs, which weakens (without eliminating — block granularity and OS-level page-cache behavior still matter) the historical incentive toward wide, shallow trees. The chapter doesn't distinguish "optimized for HDD seek cost" from "optimized for disk I/O in general," and that distinction matters more now than it did when disk meant spinning platters almost by default.

## Visual representation

![DBMS Architecture](../Database%20Internals/Images/Ch1-Figure-1-1-DBMS-Architecture.png)
*Figure 1-1 (book's original). Architecture of a database management system.*

```mermaid
flowchart TD
    subgraph Transport
        CC[Cluster Communication]
        CL[Client Communication]
    end
    subgraph QueryProcessor[Query Processor]
        QP[Query Parser]
        QO[Query Optimizer]
    end
    subgraph ExecutionEngine[Execution Engine]
        RE[Remote Execution]
        LE[Local Execution]
    end
    subgraph StorageEngine[Storage Engine]
        TM[Transaction Manager]
        LM[Lock Manager]
        AM[Access Methods]
        BM[Buffer Manager]
        RM[Recovery Manager]
    end
    CL <--> QP
    QP --> QO
    QO <--> RE
    QO <--> LE
    RE <--> TM
    LE <--> TM
    TM --> LM
    TM --> AM
    AM --> BM
    AM --> RM
    RE <--> CC
```

![Row vs Column Layout](../Database%20Internals/Images/Ch1-Figure-1-2-Row-vs-Column-Layout.png)
*Figure 1-2 (book's original). Data layout in column- and row-oriented stores.*

```mermaid
flowchart LR
    subgraph RowStore[Row-oriented: one block per row]
        R1["ID 10 | John | 01 Aug 1981 | +1 111 222 333"]
        R2["ID 20 | Sam | 14 Sep 1988 | +1 555 888 999"]
    end
    subgraph ColStore[Column-oriented: one block per column]
        C1["ID: 10, 20, 30"]
        C2["Name: John, Sam, Keith"]
        C3["Birth Date: ..."]
    end
```

![Webtable conceptual structure](../Database%20Internals/Images/Ch1-Figure-1-3-Webtable-Conceptual.png)
*Figure 1-3 (book's original). Conceptual structure of a Webtable (BigTable's canonical example).*

![Webtable physical structure](../Database%20Internals/Images/Ch1-Figure-1-4-Webtable-Physical.png)
*Figure 1-4 (book's original). Physical structure of a Webtable — column families stored separately, keys grouped within each.*

![Clustered vs nonclustered index](../Database%20Internals/Images/Ch1-Figure-1-5-Clustered-vs-Nonclustered-Index.png)
*Figure 1-5 (book's original). (a) Index-organized table — data lives in the index. (b) Separate index and data files.*

![Direct reference vs primary-index indirection](../Database%20Internals/Images/Ch1-Figure-1-6-Direct-vs-Indirection.png)
*Figure 1-6 (book's original). (a) Secondary indexes reference data directly. (b) Secondary indexes go through the primary index as indirection.*

```mermaid
flowchart TD
    A[New secondary index lookup] --> B{Does the engine\nreference data directly\nor via the primary key?}
    B -- Direct offset --> C[One seek, but every\nsecondary index must be\nupdated when the record moves]
    B -- Primary-key indirection --> D[Extra lookup per read,\nbut only the primary index\nchanges when the record moves]
    C --> E[Good for read-heavy,\nfew-index workloads]
    D --> F[Good for write-heavy,\nmany-secondary-index workloads\ne.g. MySQL InnoDB]
```

## Worked example — built directly in your vault
This chapter is conceptual rather than a worked procedure, so nothing was built as a runnable artifact. Chapters 2–7 (B-Trees, file formats, transactions, LSM Trees) are where the book shifts to algorithms and binary layouts that *do* warrant runnable snippets in `Examples/`.

## Real-world implementation guide
A concrete way to use this chapter's framework the next time you pick or design a data store:
1. Write down your top 2–3 query shapes in plain English (e.g., "fetch one user's full profile by ID," "sum revenue by day across a quarter").
2. For each, ask: does it touch most fields of few rows, or few fields of many rows? That answer alone tells you row- vs. column-leaning.
3. Check whether your actual engine choice has a **clustered** primary index on the field you filter/range-scan by most often — if range scans on that field are common and the index is nonclustered, that's a likely performance gap.
4. If you're evaluating a "NoSQL wide column store" (Cassandra, HBase, Bigtable-likes), explicitly confirm it matches the *column family / row key* model from this chapter rather than assuming it behaves like an analytical columnar database — they solve different problems despite the similar name.
5. If you're choosing between a direct-offset and indirection-based secondary index design (relevant if you're building a storage engine, not just using one), model your actual write/update rate per secondary index before picking — the chapter's tradeoff is concrete and measurable, not a style preference.

Checklist for this week:
- [ ] List your 2–3 dominant query shapes for one real system you maintain.
- [ ] Identify whether its primary index is clustered or nonclustered, and whether that matches your most common range query.
- [ ] Note which "wide column stores" you've been casually calling "column stores" (or vice versa) and correct the terminology in your own notes/docs.

## What the source doesn't tell you — community perspective (2025–2026)
- **Optane's discontinuation undercut the chapter's NVM optimism.** The chapter (2019) flags Non-Volatile Memory as a maturing technology that would reduce the read/write latency asymmetry and enable byte-addressable persistent storage. Intel officially wound down its Optane (3D XPoint) memory and SSD business in mid-2022, taking a large inventory write-off, after Micron had already exited 3D XPoint in 2021 — removing the most mature commercial NVM product from the market. Subsequent academic work (e.g., a 2025 ACM Transactions on Storage paper, "NVM in Data Storage: A Post-Optane Future") studies Optane largely as a *retrospective* case study, and industry attention has shifted toward **CXL (Compute Express Link)** as the mechanism for tiered/pooled memory instead of a single NVM technology. The underlying problem the chapter describes (DRAM capacity limits, persistence cost) is still real; the specific technology path it gestured at didn't survive commercially. [NVM in Data Storage: A Post-Optane Future](https://dl.acm.org/doi/full/10.1145/3731454), [Intel pulls the plug on Optane](https://www.techtarget.com/searchstorage/news/252523339/Intel-pulls-the-plug-on-Optane)
- **The HDD-era "wide and short trees" framing is dated for SSD-primary deployments.** As flagged in the first-principles breakdown above, this chapter's implicit disk model (seeks are expensive, so minimize tree depth) reflects HDD behavior more than NVMe SSD behavior, where random and sequential I/O costs are much closer together. This doesn't invalidate B-Trees, but the *reason* given for shallow/wide nodes is weaker on modern SSD-backed engines than the text implies.
- **General reception is strongly positive and treats this as a deeper companion to *Designing Data-Intensive Applications*.** Independent reviewers and summary-blog series (e.g., a chapter-by-chapter walkthrough on noahtigner.com) consistently describe the book as covering storage engines, B-Trees, and consensus in more depth than DDIA, at the cost of being more narrowly scoped to the storage/distributed-systems layer rather than the whole data-systems stack. No substantive published criticism of this specific chapter's taxonomy (OLTP/OLAP/HTAP, row/column, clustered/nonclustered) turned up — the content is treated as a settled, accurate primer rather than a contested framing. [Database Internals Ch. 1 — Storage Engines Intro & Overview (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-1/), [Book Review: Database Internals (Hippocampus's Garden)](https://hippocampus-garden.com/book_review_petrov/)

## Deeper commentary — how this applies to your setup specifically
I don't yet have specifics about which systems or projects you're applying this to — if you tell me (e.g., "we run Postgres for OLTP and ClickHouse for analytics," or "I'm building a storage engine from scratch"), I can make the "Real-world implementation guide" above concrete to your actual stack rather than generic. One open question worth deciding now: as you go through this book, do you want each chapter's "worked example" section to build toward a small toy storage engine in your vault's `Examples/` folder (so B-Trees, file formats, and transactions accumulate into one running codebase), or do you prefer independent, chapter-scoped snippets? That choice matters starting Chapter 2.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Classify your current/most-used database by storage medium (memory vs. disk) and layout (row vs. column vs. wide-column) using this chapter's precise definitions, not casual marketing terms.
- [ ] Check whether your primary index is clustered — this determines whether your common range queries get a sequential scan or scattered reads.
- [ ] Note any place in your own systems where you've been calling a wide column store a "column store" (or vice versa) and fix the terminology going forward.

## Questions / things to decide for your own vault
- Should the per-chapter "Worked example" sections build one cumulative toy storage engine across chapters, or stay independent? (see "Deeper commentary" above)
- Do you want the Study Plan (Step 9) built once all 14 chapters + both Part conclusions are done, with a goal/timeline/pace conversation at that point?

## Practice
- Exercises: [[Chapter 1 - Exercises]] · Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]] · Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch1` — see [[Database Internals - Flashcards]]

## Video
- [Episode 417: Alex Petrov on Database Storage Engines — Software Engineering Radio](https://www.youtube.com/watch?v=wrESIVwc-y4) — the author himself, in depth, on storage engine design; a natural audio/video companion to this exact chapter and to Part I generally.

## Sources (external, beyond the original material)
- [NVM in Data Storage: A Post-Optane Future (ACM Transactions on Storage, 2025)](https://dl.acm.org/doi/full/10.1145/3731454)
- [Intel pulls the plug on Optane (TechTarget)](https://www.techtarget.com/searchstorage/news/252523339/Intel-pulls-the-plug-on-Optane)
- [Database Internals Ch. 1 — Storage Engines Intro & Overview (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-1/)
- [Book Review: Database Internals (Hippocampus's Garden)](https://hippocampus-garden.com/book_review_petrov/)
- [Episode 417: Alex Petrov on Database Storage Engines (YouTube)](https://www.youtube.com/watch?v=wrESIVwc-y4)

## Footnotes
[^1]: Arulraj, J. and A. Pavlo. 2017. "How to Build a Non-Volatile Memory Database Management System." In *Proceedings of the 2017 ACM International Conference on Management of Data*: 1753-1758. Cited by the book for the discussion of NVM technology under "Memory- Versus Disk-Based DBMS."
[^2]: Garcia-Molina, H. and K. Salem. 1992. "Main Memory Database Systems: An Overview." *IEEE Transactions on Knowledge and Data Engineering* 4, no. 6 (December): 509-516. Cited by the book for disk-based structures' wide-and-short-tree tendency.
[^3]: Denning, Peter J. 1968. "The working set model for program behavior." *Communications of the ACM* 11, no. 5 (May): 323-333. Cited by the book for the spatial-locality argument behind row-oriented storage.
[^4]: Abadi, Daniel, Peter Boncz, Stavros Harizopoulos, Stratos Idreaos, and Samuel Madden. 2013. *The Design and Implementation of Modern Column-Oriented Database Systems*. Hanover, MA: Now Publishers Inc. Cited by the book for virtual/implicit row-ID schemes in column stores.
[^5]: Roy, Arjun G., Mohammad K. Hossain, Arijit Chatterjee, and William Perrizo. 2012. "Column-oriented Database Systems: A Comparison Study." Cited by the book for the list of modern columnar file formats and engines.
[^6]: Drepper, Ulrich. 2007. *What Every Programmer Should Know About Memory*. Boston: Red Hat, Inc. Cited by the book for the SIMD/vectorized-instruction point.
[^7]: Chang, Fay, Jeffrey Dean, Sanjay Ghemawat, Wilson C. Hsieh, Deborah A. Wallach, Mike Burrows, Tushar Chandra, Andrew Fikes, and Robert E. Gruber. 2006. "Bigtable: A Distributed Storage System for Structured Data." Source of the Webtable example and the wide-column-store model.
[^8]: Garcia-Molina, Hector, Jeffrey D. Ullman, and Jennifer Widom. 2008. *Database Systems: The Complete Book* (2nd Ed.). Boston: Pearson. Cited by the book for secondary-index cardinality and the indirection discussion.
[^9]: Tariq, Ovais. 2011. "Understanding InnoDB clustered indexes." *Ovais Tariq* (blog), January 20, 2011. Cited by the book for MySQL InnoDB's primary-key-indirection behavior.
[^10]: Hellerstein, Joseph M., Michael Stonebraker, and James Hamilton. 2007. "Architecture of a Database System." *Foundations and Trends in Databases* 1, no. 2 (February): 141-259. One of the book's primary sources for the overall DBMS architecture diagram (Figure 1-1).
[^11]: Weikum, Gerhard, and Gottfried Vossen. 2001. *Transactional Information Systems: Theory, Algorithms, and the Practice of Concurrency Control and Recovery*. San Francisco: Morgan Kaufmann Publishers Inc. Also cited for the architecture overview.
[^12]: Elmasri, Ramez and Shamkant Navathe. 2011. *Fundamentals of Database Systems* (6th Ed.). Boston: Pearson. Also cited for the architecture overview.

## Claude's pick — what I'd flag as most important
- The buffering/immutability/ordering triad is the single most reusable idea in this chapter — it's the lens the rest of the book uses to classify every storage structure, so it's worth memorizing now rather than re-deriving it later.
- The direct-offset-vs-indirection tradeoff (Figure 1-6) is a concrete, measurable engineering decision, not a style preference — it's a good example of "first-principles reasoning about hidden costs" to keep in mind for the rest of Part I.
- The wide-column-store vs. column-store distinction is a genuinely common real-world terminology trap (BigTable/HBase/Cassandra vs. ClickHouse/Parquet) — worth internalizing precisely, since it changes what performance characteristics you should expect.

## Related
- Previous: *(first chapter)*
- Next: [[Chapter 2 - B-Tree Basics]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
