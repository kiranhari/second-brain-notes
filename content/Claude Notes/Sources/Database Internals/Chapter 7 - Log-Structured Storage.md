---
title: "Chapter 7 — Log-Structured Storage"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 7
tags: [book-notes, databases, storage-engines, lsm-trees]
status: done
---

# Chapter 7 — Log-Structured Storage

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 7: "Log-Structured Storage," pages 129–163. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> LSM Trees invert the B-Tree's whole bet — never locate-and-overwrite, always append and reconcile later — trading read simplicity for write simplicity, and the entire rest of the chapter (SSTables, Bloom filters, compaction strategies, Bitcask, WiscKey, log stacking) is about buying back as much of that lost read performance as possible without giving up the write-side win.

## Why this matters
Part I closes exactly where it should: [[Chapter 6 - B-Tree Variants|Chapter 6]] already showed B-Trees bending toward immutability (copy-on-write, FD-Trees, Bw-Trees); this chapter completes the picture with the structure built around immutability from the ground up — the **LSM Tree** — plus the surrounding ecosystem (Bloom filters, compaction, Bitcask/WiscKey, SSD-aware log stacking) that makes it a practical, production-grade alternative to everything Chapters 2–6 built.

## Direct quotes from the source
> [!quote] On the chapter's opening framing (Pat Helland, quoted by the book)
> "Accountants don't use erasers or they end up in jail." Immutable storage structures do not allow modifications to existing files: tables are written once and are never modified again.

> [!quote] On the fundamental read/write tradeoff
> "In-place update storage structures are optimized for read performance... This comes at the expense of write performance... append-only storage is optimized for write performance... This is done at the expense of reads, which have to retrieve multiple data record versions and reconcile them."

> [!quote] On the RUM Conjecture
> "RUM Conjecture states that reducing two of these overheads inevitably leads to change for the worse in the third one, and that optimizations can be done only at the expense of one of the three parameters."

## The chapter in full (so you never need to go back to the source)

### Mutable vs. immutable, restated
Mutable structures (B-Trees) hold only the latest value per key, located and overwritten in place. Immutable structures may hold multiple versions of the same key across different files; the most recent one is resolved at read time. This is directly the buffering/immutability/ordering framework from [[Chapter 1 - Introduction and Overview|Chapter 1]], now fully specialized to the immutable branch. In-place structures pay their cost on **writes** (must locate the record first); immutable structures pay their cost on **reads** (must reconcile potentially several versions).

### LSM Trees — structure
An **LSM Tree** ("Log-Structured Merge Tree," O'Neil & Cheng, 1996 — named for its lineage from log-structured filesystems) combines buffering with append-only storage to make writes sequential. It has a small, mutable, memory-resident component (the **memtable**) and one or more larger, immutable, disk-resident components ("tables," the book's chosen shorthand — not to be confused with a DBMS-level "table"). The memtable buffers reads/writes in a sorted in-memory structure (a sorted tree, skiplist, or similar); a separate **WAL** gives it durability, exactly as in [[Chapter 5 - Transaction Processing and Recovery|Chapter 5]]. Once the memtable crosses a size threshold, it's flushed to disk as an immutable table — disk-resident components are **read-only**, so maintenance there reduces to merging and deleting whole files, never in-place edits.

**Two-component vs. multicomponent LSM Trees.** A two-component design has exactly one disk component, itself structured as a 100%-occupied, read-only B-Tree; a memtable flush finds the corresponding on-disk subtree and writes a merged replacement (Figures 7-1, 7-2). This is elegant but the book notes no known production implementations exist, since merges happen on *every* flush — high write amplification for little gain. **Multicomponent** LSM Trees (what the rest of the chapter actually covers) instead flush the *entire* memtable as one new disk table each time, accepting that the number of disk tables keeps growing, and controlling that growth via a separate, periodic **compaction** process rather than merging on every flush (Figure 7-3).

**Component lifecycle** (Figure 7-4): **current memtable** (serves all reads+writes) → **flushing memtable** (still serves reads, no longer accepts writes) → **on-disk flush target** (not yet readable — incomplete) → **flushed table** (readable, replaces the flushing memtable) → **compacting tables** (currently being merged) → **compacted tables** (the merge's output). The memtable switch (old → flushing, new → current) must be atomic; the flushing memtable must stay available for reads until its disk counterpart is ready; only once fully flushed can the corresponding WAL segment be safely trimmed.

**Updates and deletes.** Because writes never locate existing records, a naive "just remove the key from the memtable" delete would *resurrect* an older, still-present value from an already-flushed table — the worked example in the chapter shows exactly this failure mode. Deletes must instead be recorded explicitly as **tombstones** (a.k.a. dormant certificates), which reconciliation uses to filter out shadowed values at read time. **Predicate (range) deletes** — e.g., Cassandra's **range tombstones** — extend this to a key range rather than a single key, with careful attention needed for how overlapping ranges and table boundaries interact during reconciliation.

### LSM Tree lookups
A lookup typically spans several components (memtable + multiple disk tables), requiring a **merge** of their contents.

**Merge-iteration** uses a classic multiway merge-sort: each source (memtable, each disk table) exposes a cursor/iterator; a **priority queue** (min-heap) holds the current head of each iterator; the minimum across all heads is popped and emitted, and that iterator is refilled from its next element (unless exhausted) — repeating until every iterator is empty. Memory overhead is O(N) in the number of iterators; maintaining the sorted queue is O(log N) per step. When multiple iterators' heads share the same key, that's a genuine multi-version collision requiring reconciliation, not a bug — by construction, each single iterator holds at most one record per key, so duplicates in the queue must have come from *different* sources.

**Reconciliation** resolves same-key collisions by precedence, typically using per-record timestamps: the highest-timestamp record wins; everything it shadows is dropped (never returned to a client, never rewritten by compaction). Since inserts and updates are literally indistinguishable in this model (neither locates or compares against a prior value — a write is just "append a new, higher-timestamp record"), the only real operation is an **upsert**.

### Maintenance: compaction
Unlike B-Tree maintenance (defragment pages, reclaim shadowed cells), LSM maintenance exists because the number of *tables* keeps growing: **compaction** merges several tables' full contents (via the same merge+reconciliation machinery as reads) into one new table, discarding the inputs once the output is ready. Because inputs are sorted and merge-sort is sequential, compaction's memory footprint is bounded (just the iterator heads), and both reads and writes during compaction are sequential. Compacting tables remain readable throughout — this requires enough free disk space to hold the new output alongside the still-live inputs. Multiple compactions can run concurrently as long as they touch disjoint table sets; a single compaction can both merge multiple tables into one *and* partition one table into several.

**Tombstones survive compaction** until the engine can prove no other table still holds an older, now-shadowed copy of that key — dropping a tombstone too early would silently resurrect stale data. RocksDB keeps a tombstone until it reaches the **bottommost level**; Cassandra, being eventually consistent across nodes, keeps tombstones until a configured **GC grace period** elapses, giving other replicas time to actually observe the delete before it can vanish locally.

**Leveled compaction** (e.g., RocksDB's default): tables are grouped into numbered **levels**, each with a target size; level 0 (created straight from memtable flushes) may have **overlapping** key ranges between its own tables; level 1 and above do not — compaction has to partition level-0 tables by key range to merge them into non-overlapping level-1+ tables (Figure 7-6). Compaction at higher-indexed levels merges tables from two consecutive, range-overlapping levels into a new table at the higher (more deeply "bottommost") level, once a level's table count/size crosses its threshold. Level sizes grow **exponentially**, so the freshest data stays near level 0 and ages toward the bottommost level over time. Confining tables at a given level to non-overlapping ranges means a read only has to inspect the (usually one) table per level whose range could contain the key.

**Size-tiered compaction** groups tables by *size* instead of level index: small tables compact with small tables, promoting the merged result to the tier matching its new size, recursively. A specific, named failure mode is **table starvation**: if a compacted result stays small (e.g., many records were actually tombstone-shadowed and dropped), it may never accumulate enough size-tier peers to trigger further compaction, silently leaving its tombstones unprocessed and inflating read cost — fixed by *forcing* compaction on a level even when it lacks the usual minimum table count.

Other strategies exist for specific workload shapes — e.g., Cassandra's **time window compaction strategy**, built for time-series/TTL data: since whole files holding only already-expired data can simply be dropped wholesale (no merge/rewrite needed), compaction here leans on write timestamps rather than key ranges.

### Read, write, and space amplification; the RUM Conjecture
Any immutable design faces three costs simultaneously: **read amplification** (reading several tables to answer one query), **write amplification** (compaction repeatedly rewriting data as it migrates across levels/tiers), and **space amplification** (redundant, not-yet-reconciled copies occupying disk). The book explicitly warns against naively comparing "B-Tree write amplification" to "LSM write amplification" as if they were the same phenomenon measured the same way: B-Tree write amplification comes from *repeated writeback of the same page* on subsequent updates; LSM write amplification comes from *migrating data between files* during compaction — different mechanisms, not directly comparable magnitudes.

The **RUM Conjecture** (Athanassoulis et al., 2016) generalizes this into a named tradeoff triangle: **Read**, **Update**, and **Memory** overhead. Improving two of the three provably costs you the third — there is no free lunch across all three simultaneously. B-Trees are explicitly read-optimized (at the cost of write cost from in-place relocation, and space cost from reserved headroom); LSM Trees in their default configuration are write-optimized (no need to locate records, no reserved headroom) at the cost of read amplification from multi-table lookups — mitigated, not eliminated, by the techniques below. The book is candid that RUM is a useful rule-of-thumb first approximation, not a complete model (it ignores latency, access patterns, implementation complexity, and distributed-systems concerns like replication overhead).

### Implementation details

**Sorted String Tables (SSTables).** The typical disk-table implementation: sorted key order, split into an **index file** (keys + data-file offsets, via a B-Tree or even a hashtable — a hashtable index doesn't block range scans, since it's only used to locate the *first* key in a range, after which the sorted data file is read sequentially) and a **data file** (concatenated key-value cells, largely reusing Chapter 3's cell format, but written once, sequentially, and never modified afterward). Because compaction's inputs and output are both already sorted, and merge-iteration preserves order, compaction output can be written in one single sequential pass without ever consulting the index component mid-merge.

**SSTable-Attached Secondary Indexes (SASI, Apache Cassandra).** Secondary (non-primary-key) indexes are coupled to the SSTable lifecycle directly — one index structure per SSTable, created alongside the primary index whenever a memtable flushes, with a parallel in-memory structure indexing the still-unflushed memtable contents. A read merges/reconciles across these index copies the same way ordinary LSM lookups do.

**Bloom filters.** The real lever against read amplification: since you don't know in advance whether a given disk table even contains the searched key, naively you'd check every table. A **Bloom filter** (Burton Howard Bloom, 1970) is a space-efficient *probabilistic* set-membership structure: it can produce **false positives** ("might be present," when it isn't) but **never false negatives** ("definitely absent" is always correct) — so a table whose filter returns negative can be **skipped entirely**, and only filters returning positive get an actual table check. Mechanically: a large bit array plus several independent hash functions; inserting a key sets the bits at each hash function's output position; checking a key tests whether *all* those positions are set — if any is unset, the key is provably absent; if all are set, it's present with some false-positive probability (shown worked through with a 16-bit array and 3 hash functions in Figure 7-7, including a worked false positive for `key3` and a true negative for `key4`). False-positive rate is tunable via bit-array size (bigger = fewer collisions) and hash-function count (more checks = more precision, more CPU) — and since LSM tables are immutable, the exact set size is known upfront, making filter sizing an exact calculation rather than a guess. (The book also situates Bloom filters within the broader family of probabilistic structures — HyperLogLog for cardinality estimation, Count-Min Sketch for frequency estimation — all trading exactness for dramatically lower space.)

**Skiplists.** A common memtable implementation: a probabilistically-balanced, linked-list-like structure (Pugh, 1990) offering search-tree-like complexity without any rotation/relocation on insert — node height is chosen randomly at insertion, producing exponentially fewer nodes at each higher "level," and lookups descend level by level, moving forward while the next node's key is still ≤ the target, dropping a level whenever it isn't (Figure 7-8 walks a concrete 4-step lookup for key 7). Skiplists are less cache-friendly than in-memory B-Trees (small, randomly-allocated nodes) but their concurrency story is attractive: a `fully_linked` flag plus compare-and-swap can mark a node's multi-level pointer updates as atomically complete, and reference counting/hazard pointers protect concurrently-accessed nodes from premature freeing — deadlock-free by construction, since traversal always proceeds from higher levels down. Both Cassandra (secondary index memtables) and WiredTiger use skiplists in-memory.

**Disk access.** Mostly reuses Chapter 5's page-cache machinery (eviction, pinning), with two LSM-specific differences: disk-resident contents are immutable, so **no latches are needed for concurrent access** at all (only reference counting, to avoid evicting/removing a page or file still in active use); and LSM records aren't necessarily page-aligned — pointers can use raw offsets instead of page IDs, and a single record can legitimately straddle a page boundary, requiring multiple pages to be loaded to read it (Figure 7-9).

**Compression.** As in Chapter 4, but simpler here: since tables are written once, sequentially, there's no "update in place" case to worry about. Compressed pages are smaller than uncompressed ones and thus not naturally block-aligned, so an **indirection layer** (an offset+size mapping from logical/uncompressed page position to actual compressed-page location on disk) is needed to address them (Figure 7-10) — built once, during the single write pass, rather than maintained across updates.

### Unordered LSM storage
Not every log-structured design keeps data in key order — giving that up removes the sorting cost on the write path entirely.

**Bitcask** (one of Riak's storage engines) stores records directly in append-only logfiles with **no memtable at all**, and no separate index/data-file split. A **keydir** (an in-memory hashmap) tracks, per key, only the *latest* live record's location; older, shadowed copies remain physically on disk until compaction reclaims them, but are simply unreferenced from keydir (Figure 7-11). Because keydir holds at most one entry per key, a point read never needs to merge/reconcile multiple sources — it's a single hashmap lookup followed by one file read. The cost: keydir must hold **every** key in memory, and must be fully **rebuilt from the logfiles on startup** (no persisted index) — and because nothing is ordered, **range scans are not supported at all**, only point queries.

**WiscKey** solves exactly Bitcask's two weaknesses by decoupling **key sorting** from **value garbage collection**: keys live in an ordinary sorted LSM Tree (so range scans work, and keydir-style full in-memory key retention and startup rebuild aren't needed), while the actual values live in unordered, append-only **vLog** (value log) files, with the LSM Tree's values being pointers into vLog (Figure 7-12). Since keys are typically much smaller than their associated values, compacting (just) the key tree is cheap — this shines specifically for workloads with a low update/delete rate, where there's little garbage to reclaim in the first place. The cost: because vLog itself is unordered, a **range scan** now requires random I/O to fetch each value (mitigated, not eliminated, by exploiting SSD-internal parallelism to prefetch several vLog blocks concurrently — though the *block-transfer* cost per fetched record stays high, since a whole page must be read to get one record). vLog garbage collection also needs **head/tail pointers** tracking which vLog segments still hold live data, and — unlike an ordinary LSM table, which can resolve its own liveness purely from its own sorted contents during compaction — WiscKey's vLog GC must consult the *key* tree to determine vLog liveness, adding cross-structure complexity ordinary LSM compaction doesn't have.

### Concurrency in LSM Trees
The core challenges are switching the **table view** (the live collection of memtable(s) + disk tables, which changes on every flush and compaction) and keeping the WAL in sync with it. On **flush**, in order: the new memtable must become the one serving writes; the old (flushing) memtable must stay available for reads; it must be written to disk; discarding the flushed memtable and publishing its disk-resident replacement must happen **atomically**; and only then can the corresponding WAL segment be safely truncated. Cassandra's concrete mechanism: **operation order barriers** — every write accepted before a flush begins is waited on before the flush proceeds, so the flush (the "consumer") always knows exactly which in-flight writes (the "producers") it must wait for. Three named synchronization points recur: **memtable switch** (new memtable becomes primary for writes, old stays readable), **flush finalization** (replaces old memtable with the new disk table in the table view), and **WAL truncation** (discards the now-redundant log segment). Getting any of these out of order risks real data loss (writing into an already-flushed memtable section) or incomplete reads (dropping the old memtable's read-availability too early). Compaction's concurrency story is comparatively simpler: old tables stay readable until the compacted replacement is fully written, and the same table set must never participate in two concurrent compactions simultaneously. As in B-Trees (Chapter 5), WAL truncation must stay strictly coordinated with what's actually durably flushed — truncating before a flush completes risks losing that segment's data entirely on a subsequent crash, since recovery can no longer replay it.

### Log stacking
Many modern filesystems, and SSD firmware itself, are *also* internally log-structured — meaning a database's own log-structured design (LSM Tree or otherwise) typically sits on top of *other* log-structured layers, and stacking them carelessly can reintroduce the exact problems (write amplification, fragmentation) each individual layer was trying to solve.

**The SSD Flash Translation Layer (FTL), revisited.** SSDs log-structure internally because (a) small random writes need batching into physical pages, and (b) flash can only be **written into previously-erased pages**, and only **erased in whole blocks** (64–512 pages) — you can't erase a single page. The FTL maps logical→physical page addresses, tracks page state (live/discarded/empty), and runs garbage collection: when free pages run low, it must relocate any still-live pages out of a block before erasing that block (Figures 7-13, 7-14). The FTL also owns **wear leveling** — spreading program/erase cycles evenly across cells, since flash cells tolerate only a bounded number of such cycles before failing.

**Filesystem logging** adds a second layer on top, with its own independent bookkeeping — and because layers typically don't expose their internal log-structuring details to each other, redundant work and fragmentation can result. Misaligned segment sizes between layers (e.g., a higher-level log segment that doesn't cleanly map onto the lower layer's own segment boundaries) can cause discarding one logical segment to fragment or force relocation of *parts* of neighboring segments at the layer below (Figure 7-15). Even purely sequential-seeming workloads can defeat this if a database issues **multiple interleaved write streams** (e.g., WAL writes concurrent with data-file writes) — hardware sees these as overlapping, unaligned-size writes, not one clean sequential stream, which can still fragment storage despite each individual stream being logically sequential (Figure 7-16). Mitigations the book names: isolating the log on a separate device (to reason about each workload's access pattern independently), keeping partitions aligned to the underlying hardware, and keeping writes aligned to the actual page size.

**LLAMA and mindful stacking.** The Bw-Tree (Chapter 6) sits atop **LLAMA**, a latch-free, log-structured, *access-method-aware* storage subsystem — the "access-method-aware" part is the chapter's real point: by understanding Bw-Tree semantics specifically (not just generic bytes), LLAMA's garbage collector can do more than just physically relocate delta/base nodes contiguously — it can **logically consolidate** them during GC: merging several chained deltas into a single fresh base node (shrinking total space *and* future read cost in one step), and even cancelling out operations that logically negate each other (e.g., an insert immediately followed by a delete collapses to just the delete). A GC layer *without* this awareness could only rewrite deltas contiguously, still leaving readers to replay the whole chain; LLAMA's awareness does meaningfully more by actually understanding what the bytes mean. The chapter's broader point: **well-designed, deliberately coordinated stacking** (an API that lets a lower layer understand a higher layer's semantics) can outperform either a single, tightly-coupled monolith or careless, opaque stacking.

**Open-Channel SSDs.** The alternative to coordinating stacked layers is removing layers altogether: Open-Channel SSDs expose hardware internals (data placement, wear leveling, scheduling) directly to software, skipping both the filesystem *and* the FTL. **LOCS** (an LSM-based KV store built directly for Open-Channel SSDs) and **LightNVM** (in the Linux kernel) are the book's named examples — directly analogous to `O_DIRECT` bypassing the kernel page cache (Chapter 5): more control, at the cost of much more implementation responsibility. **Software Defined Flash (SDF)** goes further still, co-designing hardware and software with an asymmetric read/write interface (write-unit size matching erase-unit/block size specifically, to minimize write amplification) and exposing each hardware channel as a separate block device for application-level parallelism — ideal for log-structured storage specifically, since there's then only *one* software layer doing garbage collection and page relocation, not several uncoordinated ones.

### Summary (the book's own)
Log-structured storage shows up everywhere — FTLs, filesystems, database engines — because batching small random writes in memory before an append-only flush reduces write amplification broadly, with periodic garbage collection reclaiming space from superseded segments. LSM Trees apply this idea specifically to build index structures: memory-buffered writes, append-only disk flushes, compaction to clean up shadowed records. The chapter's closing caution: because so many layers independently use log-structuring, stacking them thoughtlessly reintroduces the very problems log-structuring exists to solve — either coordinate the layers deliberately (LLAMA), or skip some of them entirely (Open-Channel SSDs).

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Memtable | Mutable, in-memory, sorted buffer for reads/writes; flushed to disk at a threshold |
| Table (disk-resident) | Immutable, sorted, on-disk component; this chapter's shorthand, not a DBMS table |
| Two-component LSM Tree | One disk component (a read-only B-Tree); merges on every flush; rare in practice |
| Multicomponent LSM Tree | Many disk tables; growth controlled by periodic compaction, not per-flush merging |
| Tombstone / range tombstone | Explicit delete marker for a key / a key range, needed to prevent resurrection |
| Merge-iteration | Multiway merge-sort over sorted iterators, via a priority queue (min-heap) |
| Reconciliation | Resolving same-key collisions across sources, typically by timestamp precedence |
| Upsert | Insert-or-update; indistinguishable operations in an LSM Tree |
| Compaction | Periodic merge of several disk tables into one, reclaiming shadowed-record space |
| Leveled compaction | Tables grouped by numbered level; non-overlapping ranges above level 0 |
| Size-tiered compaction | Tables grouped by size; risks table starvation |
| Table starvation | A compacted result stays too small to reach its next compaction tier, stranding tombstones |
| Read / write / space amplification | Cost of multi-table reads / repeated compaction rewrites / redundant copies |
| RUM Conjecture | Read, Update, Memory overheads trade off; improving 2 costs the 3rd |
| SSTable | Sorted String Table: index file + data file, written once, sequentially |
| Bloom filter | Probabilistic set-membership filter; no false negatives, tunable false positives |
| Skiplist | Probabilistically-balanced linked structure; common memtable implementation |
| Bitcask | Unordered log-structured KV store; in-memory keydir; point queries only |
| Keydir | Bitcask's in-memory hashmap of key → latest record location |
| WiscKey | Sorted key LSM Tree + unordered vLog value files; decouples sort from GC |
| vLog | WiscKey's unordered, append-only value-storage files |
| Flash Translation Layer (FTL) | SSD firmware: logical↔physical page mapping, garbage collection, wear leveling |
| Log stacking | Multiple independent log-structured layers (FTL, filesystem, DB) on top of each other |
| LLAMA | Latch-free, log-structured, access-method-aware storage subsystem underlying Bw-Trees |
| Open-Channel SSD / LightNVM / SDF | Exposing SSD internals directly to software, bypassing FTL/filesystem layers |

## Explain it simply (the Feynman test)
Picture a busy restaurant kitchen that, instead of erasing and rewriting the day's order board every time an order changes, just pins a new note on top: "Table 5: actually, no onions." The board gets a growing stack of notes, newest on top. To know Table 5's *real* current order, you read from the top of the stack down until you have the full picture (or realize the earliest note already covers everything still relevant) — that's **reconciliation**.

Eventually, the stack of notes gets unwieldy, so periodically someone takes a stack for one table, reads through all of it, writes one single clean, up-to-date note summarizing the result, and throws away the old stack — that's **compaction**.

A **Bloom filter** is like a bouncer with a slightly fuzzy memory who can say "I'm sure that person was never on the list" with total confidence, but can only say "I think that person might be on the list — go check the actual list to be sure" rather than a definite yes. That's exactly the asymmetry: never a false "definitely not," only an occasional false "maybe."

**Log stacking**, badly done, is like three different people — the courier, the warehouse, and the shop — each independently keeping their *own* separate sticky-note system for "what's been delivered and can be thrown away," never telling each other what they've each already sorted out, so each one ends up redoing work the others already did, or discarding something another layer still needed.

## First-principles breakdown

**Claim: "LSM Trees trade read performance for write performance, and Bloom filters, leveled compaction, etc. exist to buy back as much of that read performance as possible, not to eliminate the trade."**

1. **State it plainly.** The fundamental decision (never locate-and-overwrite; always append, reconcile later) permanently removes write-time lookups, at the structural cost of needing to check multiple places on read — every optimization in this chapter reduces *how many* places you check, or how expensive checking each one is, but doesn't undo the original trade.
2. **Ground truths.** Writing without locating anything first is strictly cheaper per write than writing after a lookup (fewer operations, period). Reading from N potential sources instead of one necessarily costs more than reading from one, *unless* you can cheaply rule out most of those N sources in advance — which is exactly what a Bloom filter does (cheap, in-memory, no-false-negative elimination) and what leveled compaction's non-overlapping key ranges do (structural elimination via range metadata) at the compaction layer.
3. **What's empirical vs. assumed.** That "most point lookups actually only need to check 1-2 tables after Bloom-filter/range elimination" is an empirical, workload-dependent claim — it's overwhelmingly true for typical skewed-key-access workloads (recent data concentrated near level 0), but it's not a guarantee for every possible access pattern (e.g., uniformly-random reads across an arbitrarily old dataset would still touch many levels).
4. **Rebuild.** The honest description isn't "LSM Trees got rid of the read cost," it's "LSM Trees pay a write-time cost of zero-lookup appends, and then spend a separate, smaller read-time and background-maintenance-time budget (Bloom filters, range metadata, compaction scheduling) specifically to keep the *actual, typical* read cost close to what a single-table lookup would cost" — the optimizations are damage control on an accepted tradeoff, not a repeal of it.
5. **Boundary condition.** The chapter's own RUM Conjecture discussion states this formally: all three of read/update/memory overhead can't be minimized simultaneously. Any specific LSM tuning decision (more Bloom filter bits, more aggressive leveled compaction) is choosing *where* on that triangle to sit, not escaping the triangle — which directly explains why "just add a Bloom filter" or "just tune compaction" has diminishing returns past a point: you're trading space or write cost to buy back read cost, not getting all three for free.

## Visual representation

![Two-component LSM before flush](../Database%20Internals/Images/Ch7-Figure-7-1-Two-Component-LSM-Before-Flush.png)
*Figure 7-1 (book's original). In-memory and disk-resident trees before a merge; flushing segments shown in gray.*

![Two-component LSM after flush](../Database%20Internals/Images/Ch7-Figure-7-2-Two-Component-LSM-After-Flush.png)
*Figure 7-2 (book's original). Merged contents written to a new disk location; discarded segments shown dashed.*

![Multicomponent LSM lifecycle](../Database%20Internals/Images/Ch7-Figure-7-3-Multicomponent-LSM-Lifecycle.png)
*Figure 7-3 (book's original). Memtable → disk-resident tables → merged/compacted larger tables.*

```mermaid
flowchart LR
    W[Write] --> M[Current memtable]
    M -->|threshold reached| F[Flushing memtable]
    F -->|flush complete| T0["Disk table (level 0)"]
    T0 -->|compaction| T1["Disk table (level 1+)"]
    T1 -->|compaction| T1
```

![LSM component structure](../Database%20Internals/Images/Ch7-Figure-7-4-LSM-Component-Structure.png)
*Figure 7-4 (book's original). Current/flushing memtable, flush target, flushed/compacting/compacted tables, and their transitions.*

![LSM merge mechanics](../Database%20Internals/Images/Ch7-Figure-7-5-LSM-Merge-Mechanics.png)
*Figure 7-5 (book's original). Head elements from each source placed into a priority queue; smallest emitted, source refilled.*

![Compaction process](../Database%20Internals/Images/Ch7-Figure-7-6-Compaction-Process.png)
*Figure 7-6 (book's original). Leveled compaction: overlapping level-0 tables merge into non-overlapping, exponentially larger levels.*

```mermaid
flowchart TD
    A[Level 0: overlapping ranges,\ncreated by memtable flush] -->|compaction, partition by range| B["Level 1: non-overlapping ranges"]
    B -->|size/count threshold crossed| C["Level 2: non-overlapping,\nexponentially larger"]
    C -->|size/count threshold crossed| D["... bottommost level"]
```

![Bloom filter](../Database%20Internals/Images/Ch7-Figure-7-7-Bloom-Filter.png)
*Figure 7-7 (book's original). 16-bit array, 3 hash functions; key3 yields a false positive, key4 a true negative.*

![Skiplist](../Database%20Internals/Images/Ch7-Figure-7-8-Skiplist.png)
*Figure 7-8 (book's original). A skiplist's hierarchical levels, used to look up key 7 in 4 steps.*

![Unaligned data records](../Database%20Internals/Images/Ch7-Figure-7-9-Unaligned-Data-Records.png)
*Figure 7-9 (book's original). LSM records not page-aligned; some records span multiple disk pages.*

![Reading compressed blocks](../Database%20Internals/Images/Ch7-Figure-7-10-Compressed-Blocks.png)
*Figure 7-10 (book's original). Indirection mapping from uncompressed page position to actual compressed-page offset/size.*

![Bitcask keydir](../Database%20Internals/Images/Ch7-Figure-7-11-Bitcask-Keydir.png)
*Figure 7-11 (book's original). Keydir pointers to the latest live record per key; shadowed records shown in light gray.*

![WiscKey components](../Database%20Internals/Images/Ch7-Figure-7-12-WiscKey-Components.png)
*Figure 7-12 (book's original). A sorted key LSM Tree pointing into unordered vLog value files.*

![SSD pages grouped into blocks](../Database%20Internals/Images/Ch7-Figure-7-13-SSD-Pages-Blocks.png)
*Figure 7-13 (book's original). SSD pages grouped into erasable blocks.*

![Page relocation during garbage collection](../Database%20Internals/Images/Ch7-Figure-7-14-Page-Relocation-GC.png)
*Figure 7-14 (book's original). Live pages relocated out of a block before that block is erased.*

![Misaligned log writes](../Database%20Internals/Images/Ch7-Figure-7-15-Misaligned-Log-Writes.png)
*Figure 7-15 (book's original). Discarding a higher-level log segment fragments neighboring lower-level segments.*

![Unaligned multistream writes](../Database%20Internals/Images/Ch7-Figure-7-16-Unaligned-Multistream-Writes.png)
*Figure 7-16 (book's original). Interleaved write streams (e.g., WAL + data) produce unaligned, fragmenting hardware-level writes.*

## Worked example — built directly in your vault
This chapter's merge-iteration algorithm (priority-queue-based multiway merge with reconciliation) is a strong, self-contained candidate for a runnable artifact if the cumulative toy-engine idea (open since Chapter 1) proceeds — it's a clean, testable piece of logic independent of the B-Tree track. Held pending that decision.

## Real-world implementation guide
1. If you operate any LSM-based store (RocksDB, Cassandra, HBase, LevelDB, ScyllaDB), check which compaction strategy it's configured with (leveled vs. size-tiered vs. time-window) and whether that matches your actual workload shape (point lookups on recent data → leveled; bulk/TTL time-series → time-window).
2. If you're seeing degraded read latency on an LSM-backed store, check Bloom filter configuration (bits-per-key) before assuming it's a compaction problem — an undersized filter directly inflates read amplification.
3. If your workload is heavily range-scan-dependent, be cautious about unordered designs (Bitcask-style) or value-separated designs (WiscKey-style) — both explicitly trade range-scan performance for other wins, exactly as this chapter describes.
4. If you're deploying on SSDs and seeing unexpectedly poor write performance despite "sequential-looking" application writes, check whether your WAL and data files are on the same device/stream — Figure 7-16's interleaved-stream fragmentation is a real, checkable phenomenon, not just a theoretical concern.

Checklist for this week:
- [ ] Check which compaction strategy your primary LSM-backed store uses, and whether it matches your dominant query pattern.
- [ ] Look up your store's Bloom filter configuration (if using RocksDB specifically, check Ribbon vs. Bloom — see "What the source doesn't tell you" below).
- [ ] If you separate your WAL onto its own device, confirm whether that's still your store's actual default/recommended configuration.

## What the source doesn't tell you — community perspective (2025–2026)
- **RocksDB has moved beyond plain Bloom filters to Ribbon filters for many persistent use cases, directly improving on this chapter's Bloom filter discussion.** RocksDB's own engineering blog explains that its traditional Bloom filter implementation uses roughly 50% more space than theoretically necessary for a given false-positive rate; after evaluating alternatives (Xor filters: 3-4x more CPU for only 15-20% space savings; GOV filters: ~30% space savings but ~10x more CPU), RocksDB adopted **Ribbon filters** as the practical sweet spot, now recommended (`NewRibbonFilterPolicy`) over the classic Bloom filter (`NewBloomFilterPolicy`) for large, persistent, compressed databases — with Bloom filters still preferred for short-lived, flush-only (not yet compacted) filters. This is a concrete update to a specific, named technique in this chapter, from the team that maintains one of its most prominent real-world implementations. [Ribbon Filter (RocksDB blog)](https://rocksdb.org/blog/2021/12/29/ribbon-filter.html)
- **Open-Channel SSDs, the chapter's named "skip the FTL" approach (LOCS, LightNVM), were superseded by the standardized Zoned Namespace (ZNS) interface.** ZNS, introduced via the NVMe standard, retains Open-Channel's core benefit (exposing erase-block-aligned "zones" that software can write to directly, enforcing sequential writes within a zone — a natural fit for LSM Tree SSTable writes) while addressing Open-Channel's practical adoption problems. Research and production integration activity remains genuinely active in 2025: RocksDB has a zone-aware storage backend (**ZenFS**) reporting both higher throughput and markedly lower tail latency on ZNS devices; newer research systems (ZoomDB, SplitZNS, Hi-ZNS) continue refining LSM-on-ZNS designs. A recurring, candidly-acknowledged theme in this research community: the burden of ZNS-specific logic still sits in software layers that are expensive to evolve, and without a more stable adaptation layer, ZNS risks the same under-adoption fate Open-Channel SSDs had — a genuine, unresolved tension the book's more optimistic framing of "skip the FTL" doesn't fully anticipate. [SplitZNS: Towards an Efficient LSM-Tree on Zoned Namespace SSDs](https://dl.acm.org/doi/full/10.1145/3608476), [ZNS SSD Evolution: From Open-Channel to Zoned Namespaces](https://www.kad8.com/hardware/zns-ssd-evolution-from-open-channel-to-zoned-namespaces/)

## Deeper commentary — how this applies to your setup specifically
Same open item as prior chapters. One concrete, decidable question this chapter raises directly: if you run any Cassandra, RocksDB-backed (e.g., many embedded/edge stores), or similar LSM-based system, do you actually know which compaction strategy and Bloom filter configuration it's running with right now? That's a direct, checkable follow-up once you tell me which systems are in scope.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why a naive memtable-only delete would resurrect old data, and why tombstones fix this.
- [ ] Be able to state the RUM Conjecture and name which of the three (Read/Update/Memory) a B-Tree and a default-configuration LSM Tree each optimize for.
- [ ] Check one real LSM-backed system you use for its compaction strategy and Bloom filter configuration.

## Questions / things to decide for your own vault
- Still open from Chapters 1–6: if a cumulative toy storage engine proceeds, should this chapter's merge-iteration + reconciliation logic be built as a standalone LSM-style component alongside (not necessarily merged with) the B-Tree track?
- Given Part I is now complete (Chapters 1-7), would a short "B-Trees vs. LSM Trees, side by side" comparison note (pulling together the RUM Conjecture framing, the NVMe-era B-Tree/LSM re-evaluation from Chapter 2's community research, and this chapter's amplification triangle) be a useful standalone artifact before moving into Part II?

## Practice
- Exercises: [[Chapter 7 - Exercises]] · Answers: [[Chapter 7 - Exercises - Answers]]
- Quiz: [[Chapter 7 - Quiz]] · Answers: [[Chapter 7 - Quiz - Answers]]
- First-principles assignments: [[Chapter 7 - First-Principles Assignments]] · Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch7` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Ribbon Filter (RocksDB blog)](https://rocksdb.org/blog/2021/12/29/ribbon-filter.html)
- [SplitZNS: Towards an Efficient LSM-Tree on Zoned Namespace SSDs](https://dl.acm.org/doi/full/10.1145/3608476)
- [ZNS SSD Evolution: From Open-Channel to Zoned Namespaces](https://www.kad8.com/hardware/zns-ssd-evolution-from-open-channel-to-zoned-namespaces/)

## Footnotes
[^1]: Helland, Pat. 2015. "Immutability Changes Everything." *Queue* 13, no. 9 (November). Source of the chapter's opening accountants-and-erasers framing.
[^2]: Graefe, Goetz. 2004. "Write-Optimized B-Trees." *VLDB '04*, 672-683. Cited for the read/write optimization contrast between B-Trees and append-only storage.
[^3]: O'Neil, Patrick, Edward Cheng, Dieter Gawlick, and Elizabeth O'Neil. 1996. "The log-structured merge-tree (LSM-tree)." *Acta Informatica* 33, no. 4: 351-385. The original LSM Tree paper.
[^4]: Rosenblum, Mendel, and John K. Ousterhout. 1992. "The Design and Implementation of a Log Structured File System." *ACM Transactions on Computer Systems* 10, no. 1 (February): 26-52. The log-structured filesystem lineage LSM Trees are named after.
[^5]: Athanassoulis, Manos, et al. 2016. "Designing Access Methods: The RUM Conjecture." The source of the RUM Conjecture.
[^6]: Bloom, Burton H. 1970. "Space/time trade-offs in hash coding with allowable errors." *Communications of the ACM* 13, no. 7 (July): 422-426. The original Bloom filter paper.
[^7]: Pugh, William. 1990. "Skip lists: a probabilistic alternative to balanced trees." Source of the skiplist data structure used in memtable implementations.
[^8]: Herlihy, Maurice, Yossi Lev, Victor Luchangco, and Nir Shavit. 2010. "A Provably Correct Scalable Concurrent Skip List." Cited for the `fully_linked`-flag/CAS concurrent skiplist scheme.
[^9]: Sheehy, Justin, and David Smith. 2010. "Bitcask, A Log-Structured Hash Table for Fast Key/Value Data." The original Bitcask paper.
[^10]: Lu, Lanyue, et al. 2017. "WiscKey: Separating Keys from Values in SSD-Conscious Storage." *ACM Transactions on Storage* 13, 1, Article 5. The original WiscKey paper.
[^11]: Yang, Jingpei, Ned Plasson, Greg Gillis, Nisha Talagala, and Swaminathan Sundararaman. 2014. "Don't stack your Log on my Log." *INFLOW*. Source of the log-stacking, misaligned-segment, and multistream-write discussion (Figures 7-15, 7-16).
[^12]: Ouyang, Jian, et al. 2014. "SDF: software-defined flash for web-scale internet storage systems." Source of the Software Defined Flash design.
[^13]: Levandoski, Justin, David Lomet, and Sudipta Sengupta. 2013. "LLAMA: a cache/storage subsystem for modern hardware." The original LLAMA paper underlying Bw-Trees (Chapter 6).

## Claude's pick — what I'd flag as most important
- The RUM Conjecture is the single most useful mental model in this chapter — it reframes every subsequent optimization (Bloom filters, compaction strategy, value separation) as "which corner of this triangle am I choosing to sit closer to," rather than a list of independent tricks.
- Bloom filters' no-false-negative/some-false-positive asymmetry is a genuinely elegant, widely-reusable idea worth internalizing precisely — it shows up constantly in systems beyond databases (caches, network protocols, distributed systems membership checks).
- The Bitcask-vs-WiscKey contrast is a clean, concrete illustration of "giving up ordering buys write simplicity, but costs you range scans" — a specific, checkable instance of the RUM tradeoff that's worth being able to explain with a real example rather than just in the abstract.

## Related
- Previous: [[Chapter 6 - B-Tree Variants]]
- Next: [[Part I Conclusion]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
