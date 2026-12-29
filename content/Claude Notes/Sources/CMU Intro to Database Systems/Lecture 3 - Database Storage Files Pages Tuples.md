---
title: "Lecture 3 — Database Storage: Files, Pages, Tuples"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 3
tags: [book-notes, databases, storage-engines, course-notes, cmu-db]
status: done
---

# Lecture 3 — Database Storage: Files, Pages, Tuples

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 3: "Database Storage: Files, Pages, Tuples." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=PRLXdIMJhOg&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=3), published 4 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:17:02. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A disk-oriented DBMS is, at bottom, just files broken into fixed-size pages containing byte-array tuples addressed by (page, slot) — and nearly every layout decision in this lecture (slotted pages, record IDs, padding, overflow pages) exists purely to let the system move, resize, and relocate those tuples cheaply without ever having to update every other part of the system that points at them.

## Why this matters
Lecture 2 was the last lecture about the *logical*, application-facing view of a database (SQL, relational algebra). Starting here, the course builds the system bottom-up: storage manager → buffer pool (Lecture 4) → access methods → execution engine → optimizer. This lecture is the foundation layer — how bytes are actually laid out on disk — and everything built on top (indexes, the buffer pool's page-replacement bookkeeping, concurrency control's record-level locking, crash recovery's physical/logical logging) assumes the page and tuple layout defined here. It is also the conceptual basis needed for Project 1 (page/buffer pool implementation), which is assigned the following week.

## Direct quotes from the source
> [!quote] On the disk-oriented architecture assumption
> "the software system the database system is going to assume that the primary storage location of a database will be on nonvolatile disk... and then it's a classic von Neumann architecture where you can't operate on anything that... exists in disk... you have to bring pages from disk... into memory into volatile storage" (5:21–5:56)

> [!quote] On why random vs. sequential I/O matters more than big-O
> "when you assume you're talking about quicksort algorithms in intro classes... you just assume... the time it takes to read any object or entity takes the same amount of time. But in reality on real hardware the latencies between random access and sequential access... can be quite significant." (12:56–13:13)

> [!quote] On why the slot array (indirection) exists
> "having this indirectional layer makes a big difference for us because we can change things, change locations in the page and not worry about updating indexes and other things." (49:15–49:27)

> [!quote] On why fixed-point decimals are expensive but necessary
> "this is super important in things like certainly banking... time computing interest you don't want rounding errors... especially if you're like sending a rocket to the moon or something... it's not [taken] lightly... they don't [casually] implement these things [but they] guarantee the correctness under all possible circumstances" (1:05:00–1:05:24)

> [!quote] On the economic logic of overflow / external storage
> "database systems usually run on more expensive hardware. So you don't want to store like massive files. Um, [with] external value storage... it looks like it's in the database even though it's not. Then you can put it on cheaper storage." (1:14:09–1:14:28)

## The chapter in full (so you never need to go back to the source)

### 1. Course framing and the disk-oriented assumption (0:00–10:20)
Lecture 2 covered SQL at the logical/application level; from here on the course builds the actual system layer by layer, bottom-up: **disk manager → buffer manager → access methods/execution engine → query planner/optimizer**. Each layer exposes a well-defined API to the layer above it. Today starts at the very bottom: storage.

The course commits to a **disk-oriented (disk-based) architecture**: the DBMS assumes the primary, authoritative copy of the database lives on **nonvolatile storage** (SSD, spinning disk, network storage like S3 — collectively just called "disk" for this course) and must be explicitly staged into **volatile memory** (DRAM, called "memory") before it can be read or written, following classic von Neumann machine assumptions. The system is responsible for writing changes back to disk at some later, safe point. This single assumption underlies everything the course builds this semester.

The storage hierarchy: CPU registers/caches (fastest, smallest, most expensive) → DRAM ("memory," byte-addressable, volatile) → SSD/HDD/network storage ("disk," block-addressable — typically 4KB blocks — nonvolatile). The course draws a hard line between **volatile + byte-addressable** (above the line) and **nonvolatile + block-addressable** (below it) and treats everything below the line uniformly as "disk," and ignores CPU-cache-level concerns (left to the advanced course, 15-721).

### 2. Access latency and the sequential-vs-random distinction (10:20–15:10)
Using Jim Gray's classic "latency numbers every programmer should know" table (nanoseconds, later popularized by Jeff Dean): reading DRAM ≈ 100ns; reading an SSD ≈ 16,000–50,000ns (two orders of magnitude slower). Gray's trick for intuition: rescale nanoseconds to seconds — an L1 cache read becomes ~1 second (like reading a page of a book across the room), while a tape-drive read becomes ~31 years (like flying to Pluto and back to read one page). This motivates minimizing disk round-trips above all else.

Equally important is **sequential vs. random I/O**. Unlike in-memory algorithms (e.g., quicksort) where every access is assumed equal-cost, real disks/SSDs have a large latency gap between random access (jumping to scattered offsets) and sequential access (reading a contiguous run in one pass) — ballpark 80–100 microseconds random vs. 10–100 nanoseconds-per-byte-equivalent sequential on a fast SSD. This is why systems bias designs toward sequential writes: MySQL's InnoDB, for example, writes dirty pages first to a sequential **double-write buffer**, then flushes them to their real (random) locations in the background, so the query thread isn't blocked waiting on random I/O.

### 3. DBMS storage system design goal (15:10–21:51)
The target: let the system manage a database **larger than available memory**, creating the illusion of unlimited memory by shuttling pages between disk and memory, while minimizing stalls. The storage system is a high-level pipeline: **disk manager** (reads/writes files on disk; database = one or more files; a **page directory**, usually stored in a file's header, tracks where every page lives) feeding a **buffer pool** in memory (a set of **frames** holding pages currently resident in memory). The execution engine requests a page by number; the system loads the directory, finds the offset, fetches the page, hands back a pinned pointer, and the buffer pool guarantees that page isn't evicted while the engine holds it. The buffer pool later writes dirty pages back to disk safely. This lecture covers "how pages are represented" (problem 1); Lecture 4 covers "how pages move between disk and memory" (problem 2, the buffer pool manager).

### 4. File and page management fundamentals (21:51–29:08)
Database files are ordinary OS files (no special kernel support) — the DBMS itself interprets their contents. File formats are historically **proprietary** per engine (a Postgres data file means nothing to MySQL); newer **open/portable formats** (e.g., Parquet) are the exception, covered later with column stores. Most systems run atop an off-the-shelf filesystem (ext4, NTFS, etc.) rather than a custom one; 1980s-era systems (and today's high-end enterprise systems like Oracle ASM) sometimes build a custom filesystem directly on raw block storage for roughly a 15% performance gain, at major engineering cost — rare outside Oracle/Teradata-class systems.

The **storage/disk manager** is the component responsible for reading/writing pages, tracking free space, and (per most high-end systems) doing its own I/O scheduling rather than trusting the OS to do it well. Files are divided into **fixed-length pages** (some systems, e.g. IBM DB2, allow a different page size *per table*, but all pages for a given table/file share one size). The storage manager does **not** maintain multiple physical copies of a page itself — redundancy happens either below it (RAID, storage-appliance replication, S3 replicas) or above it (distributed replication across nodes); the storage manager's job is strictly "write this page to this one location."

Pages hold everything: tuples, metadata/catalog info, page directories, indexes, records — all internally divided into pages. Most systems don't mix page types (a page holds data for one table/index, not several). Some systems (famously the more "paranoid" Oracle) require pages to be fully **self-contained** — embedding enough metadata (e.g., which table it belongs to) to support crash recovery even in isolation. Every page gets a unique **page ID**, maintained by the DBMS to address/locate it — it may be a raw file offset or a logical ID resolved via the page directory.

### 5. Three notions of "page" and page-size trade-offs (29:08–33:53)
Three distinct page concepts, layered:
1. **Hardware page** — typically 4KB; the smallest unit the storage device can *atomically* guarantee writing. Writing 8KB (two hardware pages) is never guaranteed atomic as a whole — only one hardware page's write is guaranteed atomic.
2. **OS page** — 4KB by default on Linux (with optional "huge pages" of 2MB–1GB); the OS's own logical-to-hardware page mapping, tracked in its own page directory.
3. **Database page** — the DBMS's own page size, independent of the two below it. The DBMS must be mindful of the mapping down to hardware pages: writing more than one hardware page's worth of data per database-page write means extra bookkeeping (e.g. WAL) to guarantee safety if a crash interrupts a multi-hardware-page write.

Real-world database page sizes vary: SQLite can go down to 512 bytes (embedded use); Oracle, DB2, RocksDB, and WiredTiger (MongoDB's storage engine) default to 4KB; SQL Server and Postgres use 8KB; MySQL (InnoDB) can go up to 16KB. The right size depends on workload: **read-heavy** workloads favor **larger** pages (more useful contiguous data per I/O, especially for sequential scans); **write-heavy** workloads (frequent updates/inserts/deletes) favor **smaller** pages, because nonvolatile storage is block-addressable — updating a single byte in a page still requires rewriting the *entire* page, so large pages waste more write bandwidth per small update. The course defaults to 4KB pages for now, revisiting larger pages when covering column stores (Lecture 6).

### 6. Page organization approaches (33:53–40:12)
Four ways to organize a collection of pages, of which the course focuses on the first for this and the next lecture:
- **Heap file** — an unordered collection of pages; tuples can live anywhere there's free space. Exposes a minimal API: create/get/iterate pages, track free space. Needs extra metadata (the page directory) to find pages and free space, since not every tuple exactly fills a page (e.g. 8KB Postgres pages rarely hold an exact multiple of tuple sizes).
- **Sequential/sorted file organization (ISAM)** — an older (1970s) design, rarely used today.
- **Hashing-based organization** — similar to a heap file but hash-addressed.
- **Tree file organization** — pages stored/traversed as a tree structure, fetched on demand as the tree is walked; covered later with indexes.

**Finding a page, mechanically**: for a single-file database, given a page number, the system does simple arithmetic — `offset = file_start + page_number × page_size` — to jump directly to the right bytes. Across multiple files, a **page directory** (itself stored as pages — "a database within the database") first maps a page number to the right file, then the same arithmetic applies within that file. The page directory can be scoped per database, per table, or per index depending on the system. Keeping the page directory synchronized with the real on-disk pages matters for fast recovery after a crash — it doesn't strictly need to be perfectly synchronized on disk (it can be partially reconstructed from page metadata), but that trades off slower recovery for looser synchronization overhead at runtime. The directory also tracks free space per page/file and which pages are completely empty (for fast allocation).

### 7. Page internal structure: the header (40:12–42:23)
Every page begins with a **header** holding metadata about the page's own contents: page size, a **checksum** (to detect on-disk corruption on read), the software version that wrote it (so layout changes across versions can be detected), transaction-visibility information (deferred to the concurrency-control unit after the midterm), compression/encoding metadata, and — in paranoid/self-contained designs like Oracle — the table schema itself. Some systems also embed **summary/sketch information** (e.g., "this page contains zero tuples named 'Andy'") to let a scan skip a page entirely without reading its full tuple contents — covered in more depth later with read-optimized/analytical systems.

### 8. Tuple storage inside a page — the naive approach and its failure (42:23–45:48)
This lecture assumes **tuple-oriented storage** (the whole tuple stored contiguously, row-oriented) and that **each tuple fits inside a single page** (large values handled separately via overflow pages, §12). The two alternatives — log-structured storage (storing deltas/versions rather than whole tuples) and index-organized storage (storing tuples as values inside a tree) — are covered the following week.

Naive approach: fix tuple length, append new tuples one after another, track a tuple count in the header, and compute offsets by simple arithmetic. This **breaks down on delete**: removing a tuple leaves a gap, so new inserts either require an expensive linear scan for the first free slot, or (worse) compaction — which shifts other tuples' physical addresses, forcing updates to every index or external reference pointing at them. It also fails outright for **variable-length tuples**, since freed space from a deleted tuple may not exactly fit a new one.

### 9. The solution: slotted pages and record IDs (45:48–52:19)
**Slotted pages** (the standard technique underlying essentially every row-oriented/NSM system, though exact metadata details vary by vendor): the page header sits at the top; a **slot array** — a growing, fixed-width array of (offset, length) entries, one per tuple — grows downward from just after the header; actual tuple data is appended growing *upward* from the bottom of the page. The two regions grow toward each other; the page is full once they meet in the middle. This does not guarantee 100% occupancy (variable-length tuples may leave small gaps), but works well in practice.

The key payoff is **indirection**: to delete tuple 3 and compact the page, the system can move tuple 4's bytes and simply update tuple 4's *slot array entry* to its new offset — no other part of the system (indexes, external pointers) needs to change, because they all reference the tuple by its *slot number*, not its raw byte offset. This confines the "blast radius" of any in-page reorganization to that single page. Because moving bytes within an already-in-memory page is cheap relative to disk I/single, this reorganization is essentially free once the page is resident. Some systems compact aggressively on every update (SQL Server); others (Postgres) don't compact this way at all.

**Record IDs (a.k.a. tuple ID, row ID)**: the logical identifier for a tuple's physical location — typically `(file ID, page ID, slot number)`. Examples: Ingres's tuple ID is 4 bytes; Postgres's `ctid` is 6 bytes (page ID + slot number); most systems *derive* this at read time rather than storing it. SQLite is the outlier — it actually stores a `rowid` as a monotonically increasing integer and uses it as the de facto primary key regardless of what the user declares, specifically to guarantee a unique identifier even without an explicit key. Crucially, record IDs are **not safe for applications to persist or rely on** — compaction, the slot array, and physical reorganization can change a record's ID over time even though the relational model (which is unordered) guarantees nothing about physical stability.

### 10. Tuple layout: header and attribute storage (52:32–59:22)
A tuple is a byte array with its own **header** — distinct from the page header — holding a **null bitmap** (one bit per column, flagging nulls) and transaction-visibility metadata (deferred to later in the course). Unlike the page header, the tuple header does **not** repeat schema information; the DBMS's catalog stores the schema once per table, and every page/tuple for that table is interpreted against it — this is exactly why systems don't mix page types within a file.

Attributes are stored in **declared column order** by default. This creates a **word-alignment problem**: most hardware/compilers expect multi-byte values to start on aligned boundaries (e.g. 64-bit words); a table mixing differently-sized columns (e.g. a 32-bit int, then a 64-bit timestamp, then a 16-bit char, then a fixed-size string) can leave a later column straddling a word boundary, which some architectures handle poorly or slowly. The standard fix is **padding** — inserting unused bytes after a column so the next one starts aligned, at the cost of wasted space. An alternative (reordering columns physically while preserving the user's logical `CREATE TABLE` order) is described in the research literature but, per Pavlo, isn't used by any system he knows of — attribute access is just reinterpret-cast arithmetic (offset lookup + pointer-cast, resolved at compile time, no runtime computation) and reordering adds complexity without enough benefit to be adopted in practice.

Basic types are represented in their natural hardware form: ints as native 32/64-bit integers, floats/reals per the **IEEE 754** standard, timestamps typically as microseconds/milliseconds since the Unix epoch (some systems track time zone, some don't), and strings/blobs/varbinary either stored inline (length-prefixed) or as a pointer to an overflow page if too large. SQLite is unusual in storing *everything* as strings and interpreting types at runtime specifically to be endianness-agnostic; most systems instead track endianness explicitly to handle moving a database file to different hardware. Collation/sorting order for text is a real correctness concern (different languages sort differently) but is deferred to later lectures on sorting.

### 11. Floating point vs. fixed-point decimal: why exactness costs extra work (59:22–1:06:57)
Native floating-point types (C/C++ `float`/`double`, per IEEE 754) are fast — hardware has dedicated instructions — but **cannot exactly represent many decimal fractions** (e.g. 0.1 + 0.2 ≠ exactly 0.3 at higher precision, a classic floating-point artifact). This is unacceptable for domains needing exact decimal correctness — banking/interest calculations, scientific instrumentation, anything where rounding drift compounds or where being wrong is catastrophic ("sending a rocket to the moon").

The fix is **fixed-point / arbitrary-precision decimal types** (e.g. Postgres's `NUMERIC`), which the DBMS implements itself rather than relying on hardware: the value is stored as a byte array alongside explicit metadata (scale, precision, sign, special values like infinity/NaN), and arithmetic (even simple addition) is implemented in software with explicit branching for every case (positive/negative/infinity/NaN), which is measurably more expensive than a single hardware add instruction — a deliberate, accepted cost for guaranteed correctness.

### 12. Handling NULLs (1:06:57–1:09:41)
Three approaches:
1. **Null bitmap in the tuple header** (most common) — one bit per attribute regardless of whether that column is nullable; sized once per tuple, not checked conditionally, for simplicity.
2. **Special sentinel values** (rarer) — reserve one value in a column's domain (e.g. `INT32_MIN`) to mean null, sacrificing one otherwise-usable value but avoiding the header bitmap entirely. More common in column stores and some in-memory databases that want to shrink per-tuple metadata.
3. **Per-attribute null flag, stored as its own byte** — explicitly called out as a **bad idea**: because of alignment, a conceptual 1-bit flag actually costs a full extra byte (or more) per attribute, bloating every tuple. Pavlo says he knows of only one system that tried this, and it was removed a few years later. Row stores should use approach 1; column stores typically use approach 2 (per the CMU database group's own published research on correct null handling in column stores).

### 13. Overflow pages and external value storage (1:09:41–1:16:25)
Given the assumption that a tuple must fit in a single page, oversized attributes need special handling. **Overflow pages**: a separate page stores the oversized value; the original tuple keeps only a record-ID-style pointer (page + offset) plus the value's size. Triggers vary by vendor: Postgres sends anything over roughly 2KB to overflow even with 8KB pages (TOAST, see community-perspective section below); MySQL, SQL Server, and (per the lecture) Oracle trigger around half the page size. Optimizations on top of overflow: compressing the overflow page (Snappy/gzip, covered later), and **German strings** — storing a short prefix of the value inline alongside the pointer, so prefix-matching queries (e.g. "starts with Andy") can often be answered without following the pointer and paying the extra page fetch at all — a direct application of "avoid reading data you don't need" from §2.

**External value storage** (Oracle BFILEs, SQL Server FILESTREAM): for truly large blobs (e.g. a 20GB video) the system stores only a URI/pointer to data that lives entirely outside the database's own transactional/durability guarantees, on cheaper storage — because database-grade storage hardware is itself more expensive, and you don't want to pay that premium for bulk blob data. A ~20-year-old study (Jim Gray et al.) found roughly a 128KB break-even point for whether to store a value inside vs. outside the database; Pavlo notes this threshold is likely outdated today, but the underlying cost trade-off (database storage is pricier; large blobs belong on cheap storage if the data system allows it) still holds.

### 14. Wrap-up (1:16:25–1:17:02)
Recap: a DBMS is a collection of pages on disk, addressed via page directories, organized into files, holding tuples laid out via slotted pages — and the layered architecture means each layer can be swapped or evolved (e.g., changing from slotted pages to something else) without breaking the layers above it, at the cost of some abstraction overhead. Next lecture (4) covers the buffer pool manager — how pages move between disk and memory — because Project 1 needs it; alternative storage/tuple layouts (log-structured, index-organized, column stores) return later in the semester.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Disk-oriented architecture | DBMS assumes authoritative data lives on nonvolatile disk; must stage pages into volatile memory to operate on them |
| Storage hierarchy | CPU cache/registers → DRAM (memory, byte-addressable, volatile) → SSD/HDD/network (disk, block-addressable, nonvolatile) |
| Sequential vs. random I/O | Contiguous reads/writes are far cheaper than scattered ones — a dominant design driver for storage engines |
| Storage/disk manager | Component responsible for reading/writing pages and tracking free space on disk |
| Page directory | Metadata (itself stored as pages) mapping page IDs/numbers to their physical file+offset location |
| Hardware page | Smallest unit (typically 4KB) a storage device can atomically guarantee writing |
| OS page | OS's own logical page (4KB default on Linux; "huge pages" 2MB–1GB) |
| Database page | DBMS's own page size, independent of hardware/OS pages; varies 512B–16KB across real systems |
| Heap file | Unordered collection of pages; tuples live wherever there's free space |
| Page header | Per-page metadata: checksum, size, version, visibility info, compression/encoding, sometimes schema |
| Slotted page | Page layout where a growing slot array (offset+length per tuple) and tuple data grow toward each other from opposite ends |
| Record ID (RID) | Logical tuple identifier, typically (page ID, slot number); not safe to persist/rely on in application code |
| Null bitmap | Per-tuple header bitmap marking which columns are null; standard approach in row stores |
| Padding/alignment | Inserting unused bytes so multi-byte attributes start on aligned word boundaries |
| IEEE 754 | Hardware standard for floating-point number representation; fast but not exact for all decimals |
| Fixed-point decimal (e.g. Postgres NUMERIC) | DBMS-implemented exact decimal type; slower than hardware floats but guarantees correctness |
| Overflow page | Separate page holding an oversized attribute value; original tuple keeps a pointer + size |
| German strings | Storing a short prefix of an overflowed value inline to avoid following the pointer for prefix matches |
| External value storage | Storing very large blobs outside the DBMS's own transactional storage (e.g. Oracle BFILE) on cheaper media |

## Explain it simply (the Feynman test)
Imagine your database is a giant filing cabinet (disk) sitting in a warehouse far from your desk (memory). You can't work directly on papers while they're in the cabinet — you first have to walk over, pull out a whole drawer (a *page*, not just one paper), carry it to your desk, read/edit what you need, and eventually walk it back. Walking to the warehouse is slow, so you want to grab as few drawers as possible, and grab them in one trip when they're next to each other (sequential access) rather than running back and forth across the whole warehouse for scattered drawers (random access).

Inside each drawer (page), instead of taping papers (tuples) end to end — which falls apart the moment you remove one from the middle — you keep a small **index card at the front of the drawer** (the slot array) that just says "paper #3 is sitting at this exact spot in the drawer." Papers themselves get piled in from the back of the drawer forward. If you throw paper #3 away and want to tidy up, you can slide paper #4 over and just update its index card entry — nobody outside the drawer who has paper #4's "drawer + card number" address needs to know anything moved, because they never looked at the raw position directly.

If a paper is too big to fit in one drawer (overflow), you leave a small note in its usual spot saying "see drawer 47, slot 2" and file the whole thing there instead — and if it's a truly enormous document (a boxed blueprint), you don't even keep it in the warehouse: you leave a sticky note with an address to a cheaper storage unit down the street, so your expensive warehouse space isn't wasted on things you rarely need in full.

## First-principles breakdown

**Central claim**: "Every page layout decision in this lecture (slotted pages, record IDs, null bitmaps, overflow pointers) exists to minimize the *blast radius* of a change, given how expensive it is to touch disk."

1. **Plain restatement**: because moving data to/from disk is orders of magnitude slower than moving it in memory, and because many independent parts of the system (indexes, other tuples, other pages) might reference a given tuple, the system needs any single update to touch as little else as possible.
2. **Ground truths this depends on**: (a) physical media access costs are not uniform — random disk I/O is dramatically more expensive than memory manipulation (§2's latency table is the direct evidence); (b) once a page *is* in memory, rearranging bytes within it is nearly free relative to any disk round-trip; (c) tuples are referenced from multiple places (indexes, overflow pointers, application code holding a RID), so a naive design that changes a tuple's *physical* address on every delete/insert would force a cascade of updates everywhere that address is cited.
3. **Empirical vs. asserted**: the "indirection avoids cascading updates" claim is a direct logical consequence of (a)-(c), not merely Pavlo's design preference — it's testable: without the slot array, compacting a page after a delete necessarily invalidates every external pointer to any tuple that moved, which is a real, inescapable cost, not a hypothetical one. The claim that this is specifically *because* disk is slow (vs. "indirection is just generally nice software design") is evidenced by the lecture's own repeated appeal to the sequential/random I/O cost gap as the reason to batch and defer disk writes.
4. **Rebuilt plainly**: any time a system design adds a layer of indirection (slot array, record ID, page directory, overflow pointer), look for a prior design that *didn't* have it and ask what it cost to update when something moved — the indirection is almost always a direct response to that cost, traded against the extra hop needed to resolve the indirection on every read.
5. **Boundary conditions this reveals**: indirection isn't free — every slot-array or record-ID lookup is one more pointer-chase, and systems that compact/relocate on every update (SQL Server) pay that compaction cost more often than ones that don't (Postgres). The "right" amount of indirection is workload-dependent: a system doing mostly append-only sequential writes doesn't need the same compaction machinery as one doing constant random updates — this is the same tension the lecture raises for choosing 4KB vs. 16KB pages (§5) and for when to trigger overflow pages (§13), where there's no universally correct constant, only a trade-off tuned to the dominant access pattern.

## Visual representation

### File → page → tuple hierarchy
```mermaid
flowchart TD
    DB[(Database = one or more files on disk)] --> PD[Page Directory\n— maps page ID to file+offset]
    DB --> P1[Page 1]
    DB --> P2[Page 2]
    DB --> P3[Page N]
    P1 --> H1[Page Header\nchecksum, size, version, visibility info]
    P1 --> SA1[Slot Array\noffset+length per tuple, grows downward]
    P1 --> TD1[Tuple Data\ngrows upward from bottom of page]
    TD1 --> T1[Tuple 1: header + attributes]
    TD1 --> T2[Tuple 2: header + attributes]
    T1 --> TH1[Tuple Header\nnull bitmap, visibility info]
    T1 --> ATT1[Attributes\nin declared column order, padded for alignment]
```

### Slotted page: insert → delete → compact
```mermaid
flowchart LR
    A["Empty page\nheader only"] --> B["Insert tuples 1-3\nslot array grows down,\ntuple data grows up"]
    B --> C["Delete tuple 2\ngap left in tuple data;\nslot 2 now unused"]
    C --> D["Compact: move tuple 3's bytes,\nupdate ONLY slot 3's offset\n— no index/RID elsewhere changes"]
```

## Worked example — built directly in your vault
Built `Examples/Lecture3-slotted-page-layout.md`: a small, annotated pseudocode/struct-layout walkthrough of (1) a page header + slot array + tuple-data region for a 4KB page, (2) the offset arithmetic used to locate a tuple from a record ID `(page_id, slot_num)`, and (3) a step-by-step insert/delete/compact trace matching the lecture's own §9 example, so you can see exactly which bytes change on each operation and confirm the "blast radius stays inside one page" claim concretely rather than just conceptually.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB day to day — you never hand-roll page layout, but this lecture explains *why* several things you already observe in production behave the way they do, and gives you a lens for diagnosing storage-layer symptoms instead of treating them as black boxes:

1. **Oracle**: when you see `ROWID` pseudo-columns or stale `ROWID`-based caching bugs after a table reorganization, that's exactly the lecture's warning about record IDs not being stable across physical reorganization (§9) — never persist or cache a `ROWID`/`ctid`-equivalent across transactions in application code.
2. **Oracle**: large `CLOB`/`BLOB` columns use Oracle's own overflow-page-like out-of-row storage (`DISABLE STORAGE IN ROW` / LOB segments) — the same §13 trade-off (inline vs. pointer-to-overflow vs. fully external `BFILE`) applies directly; when a table with large LOB columns feels slow on simple scans, check whether those columns are forcing extra I/O for rows that don't even touch the LOB.
3. **MongoDB (WiredTiger)**: WiredTiger defaults to 4KB-ish pages (actually B-tree-based, but the same page-size/workload trade-off from §5 applies) — document growth that triggers internal page splits is directly analogous to the lecture's "update that no longer fits forces relocation" problem; this is one real reason MongoDB recommends against unbounded array growth inside a single document.
4. **Any JPA/Hibernate entity with a big `@Lob` text/JSON column**: Postgres's TOAST (community-perspective section below) means a seemingly simple `SELECT id, status FROM orders` can still pay a hidden I/O cost if the planner or ORM-generated query touches a TOASTed column unnecessarily — the lecture's "every fetch should bring in only useful data" principle (§2, §5) is the direct diagnostic lens for "why is this narrow query slow."
5. **Numeric precision**: anywhere you use Oracle `NUMBER`/Postgres `NUMERIC` instead of `DOUBLE`/`FLOAT` for money fields, you are directly relying on §11's fixed-point-decimal trade-off — slower arithmetic, guaranteed correctness. Flag any code path that casts a `NUMERIC` money column to a native float/double for calculation as a correctness risk, not just a style nit.

Checklist for this week:
- [ ] Find one table in a project you own with a large text/JSON/BLOB column and check (via `EXPLAIN`/execution plan or vendor docs) whether it's stored inline or triggers out-of-row/overflow storage.
- [ ] Grep your codebase for any place a database-generated row identifier (`ROWID`, `ctid`, Mongo `_id` aside — that one *is* meant to be stable) is cached or compared across requests, and confirm it isn't assumed physically stable.
- [ ] Check one hot table's configured page/block size (Oracle tablespace block size, Postgres `BLCKSZ`, MongoDB WiredTiger `internal_page_max`) against whether that table's workload is read-heavy or write-heavy, per §5's trade-off.

## What the source doesn't tell you — community perspective (2024–2026)
- **Postgres's actual overflow mechanism (TOAST) is more elaborate than a generic "overflow page."** TOAST (The Oversized-Attribute Storage Technique) compresses and/or slices oversized values into ~2KB chunks stored as rows in a *separate companion heap table* with its own B-tree index, leaving only an 18-byte pointer in the main tuple — rather than simply chaining raw overflow pages the way the lecture's generic description implies. The practical cost: updating even one byte of a large TOASTed JSONB/text column rewrites the entire value's chunks and generates proportionally large WAL, and heavy TOAST churn without tuned autovacuum causes heap/TOAST-table bloat. *(Sources: [boringsql.com — TOAST: Where PostgreSQL hides big values](https://boringsql.com/posts/postgresql-toast/); [jusdb.com — pg_toast and PostgreSQL TOAST](https://www.jusdb.com/blog/postgresql-toast-storage-mechanism-guide))*
- **Slotted pages have known, acknowledged weaknesses that the lecture doesn't dwell on**: fragmentation from deletes leaving unusable gaps, "useless" disk I/O (block-addressable storage forces reading/writing a whole page even to touch one tuple), and random I/O amplification when many scattered tuples need updating in one transaction. These are exactly why log-structured storage (next lecture topic) and index-organized storage exist as alternatives for write-heavy workloads. *(Source: [CMU 15-445/645 Spring 2024 Lecture Notes — Database Storage Part II](https://15445.courses.cs.cmu.edu/spring2024/notes/04-storage2.pdf))*
- **A 2026 third-party benchmark (RegattaDB vs. Postgres) argues the slotted-page-plus-overflow design pays a measurable, compounding cost under sustained heavy updates**: in a 1.2-billion-update workload, Postgres's heap file grew ~6.3× sparser than right after initial insertion (because TOAST/overflow chunks and dead row versions accumulate faster than autovacuum reclaims them), and a full-table scan after that update phase took roughly 25× longer than an equivalent log-structured row-store design. This is a vendor benchmark (treat the magnitude skeptically) but the underlying mechanism it describes — slotted-page/overflow designs trading write simplicity for long-run scan/bloat cost under heavy updates — is a real, independently-documented trade-off, not marketing fiction. *(Source: [regatta.dev — What 1.2 Billion Updates Do to PostgreSQL](https://regatta.dev/blog/1-2-billion-updates-postgresql))*
- **The lecture's row-oriented (NSM/slotted-page) model is explicitly only half the story**: CMU's own published research (the PAX paper, which predates this lecture but is the department's own foundational work on the topic) shows that even *within* a row-oriented page, reorganizing attributes to group by column ("Partition Attributes Across") cuts CPU cache-stall time by over 75% and speeds range queries 17–25% — without changing on-disk/I/O behavior at all. This is the conceptual bridge to the column-store lecture (6) that this lecture explicitly defers. *(Source: [CMU — "Weaving Relations for Cache Performance" / Data Page Layouts paper](http://www.cs.cmu.edu/~natassa/aapubs/journal/data-page-layouts.pdf))*

## Deeper commentary — how this applies to your setup specifically
Given your background running Spring/JPA against Oracle and MongoDB in production: the single most transferable idea here is treating "where does this value physically live, and does my query actually need it" as a first-class question, not an ORM implementation detail. Hibernate's lazy-loading of `@Lob` fields is a direct application-layer analog of the lecture's overflow-page design — the ORM is choosing, on your behalf, whether to pay the "overflow page fetch" cost eagerly or defer it, and misconfigured lazy-loading (e.g., N+1 LOB fetches in a loop) is the exact failure mode the lecture's "avoid reading data you don't need" principle (§2, §13) warns about, just surfaced through an ORM instead of raw SQL. Similarly, the record-ID stability warning (§9) maps directly onto a real Oracle gotcha you've likely hit: `ROWID` changing after a table move/reorg (`ALTER TABLE ... MOVE`) silently breaking any code that cached it — the lecture gives you the systems-level "why" behind a rule you may have only known as "don't do that" folklore.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production table you own.
- [ ] Before Lecture 4 (buffer pool manager), make sure you can explain, from memory, the full path "page number requested → page directory → file offset → page in buffer pool frame" without looking at the diagram.
- [ ] Read `Examples/Lecture3-slotted-page-layout.md` and trace the insert/delete/compact example by hand before relying on it as reference.

## Questions / things to decide for your own vault
- Whether to build a small runnable (not just pseudocode) slotted-page simulator in a language of your choice as a companion to `Examples/Lecture3-slotted-page-layout.md`, once Lecture 4's buffer pool is also covered — the two would compose naturally into one toy single-node storage engine.
- Whether cross-links to *Database Internals* (already in your vault, `Claude Notes/Sources/Database Internals/`) should be added retroactively to that source's relevant chapters, since it covers overlapping ground (page layouts, B-trees) — flagged here per the skill's cross-source-linking step, worth doing once that source's notes are confirmed to exist in comparable depth.

## Practice
- Exercises: [[Lecture 3 - Exercises]] · Answers: [[Lecture 3 - Exercises - Answers]]
- Quiz: [[Lecture 3 - Quiz]] · Answers: [[Lecture 3 - Quiz - Answers]]
- First-principles assignments: [[Lecture 3 - First-Principles Assignments]] · Answers: [[Lecture 3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture3` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [CMU 15-445/645 Spring 2024 Lecture Notes — Database Storage Part II](https://15445.courses.cs.cmu.edu/spring2024/notes/04-storage2.pdf) — slotted-page weaknesses, log-structured/index-organized alternatives
- [boringsql.com — TOAST: Where PostgreSQL hides big values](https://boringsql.com/posts/postgresql-toast/) — Postgres's real overflow mechanism in detail
- [jusdb.com — pg_toast and PostgreSQL TOAST storage strategies](https://www.jusdb.com/blog/postgresql-toast-storage-mechanism-guide)
- [regatta.dev — What 1.2 Billion Updates Do to PostgreSQL](https://regatta.dev/blog/1-2-billion-updates-postgresql) — benchmark on slotted-page/overflow bloat under heavy updates
- [CMU — Data Page Layouts for Relational Databases (PAX paper)](http://www.cs.cmu.edu/~natassa/aapubs/journal/data-page-layouts.pdf) — column-grouping within row pages, the bridge to column stores

## Footnotes
[^1]: Gray, Jim; Dean, Jeff. "Latency numbers every programmer should know" — the nanosecond-to-second rescaling trick cited by Pavlo at ~11:43–12:16 to make storage-hierarchy latency gaps intuitive.
[^2]: CMU Database Group. "Weaving Relations for Cache Performance" (PAX paper) — referenced in the community-perspective section as the department's own prior work bridging row-oriented page layout to column-oriented cache performance, directly previewing Lecture 6 (Column-Store Databases).
[^3]: The CMU database group's own published research on correct null handling in column stores, referenced by Pavlo at ~1:09:27 without a specific citation given in the transcript; covered in depth in the 15-721 Advanced Database Systems course.

## Claude's pick — what I'd flag as most important
- The slotted-page indirection mechanism (§9) is the single idea in this lecture with the longest half-life — it's the same "add a layer of indirection to avoid cascading updates" pattern you'll see again in the buffer pool (Lecture 4), B+Tree leaf-node management (Lecture 8), and MVCC version chains (Lecture 20).
- The sequential-vs-random I/O cost gap (§2) is worth internalizing as a standing mental check for *any* storage-adjacent design decision this semester, not just this lecture's content — it's the "why" behind nearly every subsequent optimization the course covers.
- The overflow-page/TOAST trade-off (§13, and the community-perspective section) is the most directly actionable item for your day job: it reframes "why is this query on a table with big JSON columns slow" from a mystery into a specific, checkable hypothesis.

## Related
- Previous: [[Lecture 2 - Modern SQL]]
- Next: [[Lecture 4 - Memory Management and Buffer Pools]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
