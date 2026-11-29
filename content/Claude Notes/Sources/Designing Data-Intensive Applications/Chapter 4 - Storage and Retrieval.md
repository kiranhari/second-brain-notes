---
title: "Chapter 4: Storage and Retrieval"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, storage-engines, lsm-trees, b-trees, columnar-storage, vector-search, beginner-friendly]
status: done
---

# Chapter 4: Storage and Retrieval

> [!cite] Source reference
> *Designing Data-Intensive Applications*, 2nd Edition, Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 4: "Storage and Retrieval." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> A database is, underneath, just a way of trading write speed for read speed (or vice versa): log-structured engines (LSM-trees) optimize for fast writes, B-trees optimize for fast, predictable reads, and column-oriented storage reorganizes analytics data entirely around which columns a query actually touches.

## Prerequisite concepts (read this first if you are new to this topic)

- **Disk I/O.** Reading or writing data to a physical disk (HDD or SSD) is far slower than reading/writing RAM, and the two access patterns, sequential (reading/writing one chunk after another in order) versus random (jumping to scattered locations), have very different speeds, sequential is much faster on almost all hardware.
- **Index.** A separate data structure, derived from the primary data, that makes a particular kind of query fast at the cost of extra writes and disk space whenever data changes (introduced briefly in Chapter 3; this chapter explains how indexes are actually built).
- **Hash map / hash table.** A data structure mapping keys to values using a hash function for near-instant lookup, but with no inherent ordering between keys (so it can't efficiently answer "give me everything between X and Y").
- **O(n) / O(log n).** Shorthand for how an algorithm's cost grows as its input size `n` grows. O(n) means cost grows proportionally to the data size (doubling the data doubles the work); O(log n) means cost grows much more slowly (doubling the data adds only a small constant amount of work).

## Why this chapter matters

Chapter 3 covered data models, the shape data takes from the application's point of view. This chapter covers the same data from the database's own point of view: how it's actually stored as bytes and found again on request. Every performance tuning decision you'll ever make with a real database (which index to add, whether to pick Postgres or Cassandra, why a write-heavy workload needs a different engine than a read-heavy one) depends on the vocabulary this chapter builds: LSM-trees, B-trees, compaction, column-oriented storage, and vector indexes.

## Direct quotes from the source

> [!quote] On why application developers should care about storage internals
> "You're probably not going to implement your own storage engine from scratch, but you do need to select a storage engine that is appropriate for your application... In order to configure a storage engine to perform well on your kind of workload, you need to have a rough idea of what the storage engine is doing under the hood."

> [!quote] On the fundamental index trade-off
> "Well-chosen indexes speed up read queries, but every index consumes additional disk space and slows down writes, sometimes substantially. For this reason, databases don't usually index everything by default."

> [!quote] On Bloom filters and false positives
> "If the Bloom filter says that a key is not present, we can safely skip that SSTable, since we can be sure that it doesn't contain the key. If the Bloom filter says the key is present, we have to consult the sparse index... If it was a false positive, we have done a bit of unnecessary work, but otherwise no harm is done."

> [!quote] On the general LSM-tree vs. B-tree rule of thumb
> "As a rule of thumb, LSM-trees are better suited for write-heavy applications, whereas B-trees are faster for reads. However, benchmarks are often sensitive to details of the workload. You need to test systems with your particular workload to make a valid comparison."

> [!quote] On why column-oriented storage helps analytics
> "Although fact tables are often over one hundred columns wide, a typical data warehouse query accesses only four or five of them at one time... The idea behind column-oriented (or columnar) storage is simple: instead of storing all the values from one row together, store all the values from each column together instead."

> [!quote] On vector embeddings
> "We don't try to understand what the individual numbers mean; they're simply a way for the model to point to a location in an abstract multidimensional space."

## The chapter in full (so you never need to go back to the source)

### The simplest possible database, and why it needs an index

A two-line bash key-value store (`db_set` appends `"key,value"` to a file; `db_get` greps for the last matching line) demonstrates the core trade-off immediately: `db_set` is fast because appending to a file is one of the cheapest possible disk operations, but `db_get` is O(n), it must scan the *entire* file, so doubling the data doubles every lookup's cost. Many real databases internally use exactly this kind of append-only **log** (here meaning "an append-only sequence of records on disk," not an application/text log). To make reads fast without losing the append-only write's speed, you need an **index**: a derived structure organized to make a specific query pattern fast. Indexes are optional and non-default specifically because every index adds write overhead (it must be updated on every write) and disk space, the choice of which indexes to add is left to the application developer/DBA, who knows the actual query patterns.

### Log-structured storage: from hash map to LSM-tree

**Step 1, in-memory hash map (Figure 4-1).** Keep a hash map from key to byte offset in the append-only log; writes update the map, reads seek directly to the offset. Much faster, but: old overwritten entries are never freed (disk fills up); the hash map isn't persisted, so restart requires rescanning the whole log; the hash table must fit in memory (on-disk hash maps are hard to make fast, due to random I/O, expensive growth, and collision handling); and range queries (e.g., "all keys from 10000 to 19999") are not efficient at all, you'd have to look up each key individually.

**Step 2, the SSTable (Sorted String Table, Figure 4-2).** Keep data sorted by key instead, with each key appearing only once. This enables a **sparse index**: store only *some* keys (e.g., the first key of every few-kilobyte block) rather than every key, since sorting guarantees that an unindexed key (e.g., `handiwork`) must fall between two indexed neighbors (`handbag` and `handsome`), so you seek to the nearby block and scan a small, fast-to-read chunk. Each block can also be compressed, saving disk space and I/O bandwidth at some CPU cost.

**Step 3, making writes work with a sorted structure, the LSM-tree algorithm.** You can't simply append to a sorted file (that would un-sort it), so:
1. New writes go into an in-memory sorted structure (red-black tree, skip list, trie), called the **memtable**.
2. Once the memtable exceeds a size threshold, write it to disk as a new, immutable SSTable **segment** (the most recent one); writes continue into a fresh memtable while the old one is flushed.
3. Reads check the memtable first, then progressively older on-disk segments, until the key is found or the oldest segment is exhausted.
4. A background **compaction** process periodically merges segments (mergesort-style: read inputs side by side, keep the lowest key, prefer the newest value if a key appears in multiple files), discarding overwritten/deleted values, producing a new, smaller, still-sorted segment.
5. A separate, unsorted **write-ahead log** of every raw write is kept purely to rebuild the memtable after a crash (discarded once that memtable is safely flushed to an SSTable).

Deleting a key appends a special **tombstone** record, which tells the compaction process to discard any earlier values for that key (the tombstone itself is dropped once it reaches the oldest segment). This whole family (RocksDB, Cassandra, ScyllaDB, HBase, all inspired by Google's Bigtable paper, which coined "SSTable"/"memtable") is called **LSM storage**, after the 1996 **Log-Structured Merge-tree (LSM-tree)** paper. Segment files, being written once and then immutable, are also well suited to object storage directly (SlateDB, Delta Lake take this approach), and crash recovery is simpler: an unfinished SSTable can just be deleted and rebuilt, since nothing was ever modified in place.

**Bloom filters (Figure 4-4)** speed up the otherwise-slow case of looking up a key that was last written long ago, or that doesn't exist at all, both of which would otherwise require checking many old segments. A Bloom filter is a compact bitmap: hash each key in an SSTable to a handful of bit positions and set them to 1; to check a query key, hash it the same way and check those same bit positions. If *any* checked bit is 0, the key is **definitely absent** (safe to skip that SSTable entirely); if all checked bits are 1, the key is **probably present** (a **false positive** is possible, by coincidence, other keys may have set the same bits, requiring an unnecessary but harmless real lookup). Rule of thumb: about 10 bits of Bloom filter space per key gets you a 1% false-positive rate, and each extra 5 bits per key cuts that rate roughly tenfold.

**Compaction strategies**: **size-tiered** (merge several similar-sized SSTables into one bigger one; handles very high write throughput well, since most data is rewritten only a few times, but merges can temporarily need a lot of extra disk space) versus **leveled** (fixed-size SSTables organized into increasing levels L0, L1, L2..., each key-range-partitioned and larger than the one before; more incremental, less temporary disk space, and generally faster reads since fewer SSTables need checking). Rule of thumb: size-tiered suits write-heavy/few-reads workloads; leveled suits read-dominated workloads (and also helps when a small number of keys are written frequently while most are written rarely).

**Embedded storage engines** (RocksDB, SQLite, LMDB, DuckDB, KùzuDB) run as a library *inside* your application process rather than as a separate networked service, common in mobile apps for local data, and viable backend-side when data is small enough for one machine with limited concurrent transactions (e.g., one embedded instance per tenant in a fully-isolated multitenant system).

### B-trees

B-trees (1970, called "ubiquitous" within a decade) remain the standard index in nearly all relational databases and many non-relational ones. Like SSTables, they keep data sorted by key for efficient lookups and range queries, but the design philosophy is opposite: instead of variable-size, immutable, append-only segments, a B-tree breaks storage into **fixed-size pages** (traditionally 4 KiB, 8 KiB in modern Postgres, 16 KiB in MySQL by default) that get **overwritten in place**.

Each page has a page number, functioning like an on-disk pointer; pages reference child pages to build a tree (Figure 4-5). One page is the **root**, where every lookup starts; each page holds keys and child-page references, each child covering a continuous key range; eventually you reach a **leaf page** holding the actual values (or references to them). The number of child references per page is the **branching factor** (typically several hundred in practice); this keeps the tree very shallow, depth O(log n), so most databases fit a B-tree only three or four levels deep (a 4-level tree with 4 KiB pages and a branching factor of 500 can store up to 250 TB).

**Updates and page splits (Figure 4-6).** Updating a value overwrites its leaf page in place. Inserting a new key that doesn't fit in its target page triggers a **page split**: the page divides into two half-full pages, and the parent page is updated to reference both (splits can cascade all the way to the root, which then grows a new root above itself). Deletion, needing page *merges*, is more complex still.

**Making B-trees crash-safe.** Overwriting a page assumes the page's location never moves and nothing else referencing it breaks, but a multi-page operation like a split is dangerous: a crash partway through can leave a corrupted tree (an orphaned page) or a **torn page** (partially written, if hardware can't atomically write a whole page). The standard fix is a **write-ahead log (WAL)**: every modification is appended to this log *before* being applied to the actual tree pages, so a crash can be recovered by replaying the WAL (the filesystem-level equivalent is called journaling). B-trees typically buffer modified pages in memory before flushing to disk for performance, relying on the WAL plus `fsync` for durability guarantees.

**Notable B-tree variants**: copy-on-write (LMDB) writes a modified page to a *new* location and updates parent pages to point there, instead of a WAL, useful for concurrency control too; abbreviated keys in interior pages (store just enough to act as a boundary, not the full key) raise branching factor and reduce tree depth; laying out leaf pages sequentially on disk to speed up ordered scans (hard to maintain as the tree grows); and sibling pointers on leaf pages, letting you scan in order without climbing back up to the parent.

### Comparing B-trees and LSM-trees

No universal winner, rule of thumb only, and it's not strictly either/or (hybrid designs exist, e.g. multiple B-trees merged LSM-style):

- **Reads**: B-tree lookups read one page per tree level (few levels, so fast and predictable). LSM reads may need to check several SSTables at different compaction stages, mitigated by Bloom filters. **Range queries** are simple and fast on B-trees (sorted structure, direct traversal); on LSM storage they're more expensive, since Bloom filters don't help ranges (you'd need to hash every possible key in the range, impractical), and you must scan+merge across multiple segments in parallel.
- **Write throughput and latency spikes**: a full memtable that can't flush fast enough (compaction can't keep up) can force an LSM engine to apply backpressure, suspending reads/writes until the memtable drains.
- **Sequential vs. random writes**: B-tree writes scatter randomly across disk (pages being overwritten could be anywhere); LSM writes are large, sequential segment writes (new memtable flushes, or compaction output). Disks (especially spinning HDDs, but SSDs too, to a lesser but real degree) have meaningfully higher sequential than random write throughput, so LSM engines generally sustain higher write throughput on the same hardware. On SSDs specifically, this gap exists because flash can be *written* a page (4 KiB) at a time but only *erased* a whole block (512 KiB) at a time; random writes leave blocks with a mix of valid/invalid pages, forcing the controller's **garbage collection (GC)** to relocate valid pages before erasing, consuming extra write bandwidth and wearing the drive faster than sequential writes would.
- **Write amplification**: one application write becomes multiple physical disk writes in both designs (LSM: log, then memtable flush, then every compaction pass; B-tree: WAL plus the full page, even if only a few bytes changed). For typical workloads LSM-trees tend to have *lower* write amplification (no full-page rewrites, plus SSTable compression), another reason they suit write-heavy workloads; lower write amplification also means less SSD wear.
- **Disk space**: B-trees can fragment (deleted keys leave unused pages mid-file that can't easily be returned to the OS, requiring a background compaction process like PostgreSQL's `vacuum`). LSM-trees fragment less (compaction rewrites files anyway, and SSTables compress better), though overwritten/deleted data still occupies space until a compaction pass removes it (more of a concern with size-tiered compaction than leveled). A genuine trade-off for compliance-driven deletion: LSM tombstones may take a long time to propagate through all compaction levels, meaning "deleted" data can linger on disk longer than in some B-tree designs; conversely, LSM's immutable segments make point-in-time *snapshots* cheap (just note which segment files existed at that moment), something much harder to do efficiently with in-place-overwritten B-tree pages.

### Multicolumn and secondary indexes, and what's stored where

A **primary key** index (like the structures above) uniquely identifies one row/document/vertex. A **secondary index** lets you search by other columns, and is built the same way, except values aren't unique, handled either by making each index entry a list of matching row IDs (a postings list) or by appending a row ID to make each entry unique.

Where the *data itself* lives, relative to the index, has three variants: a **clustered index** stores the actual row/document/vertex directly inside the index structure (e.g., InnoDB's primary key); a **non-clustered index** stores just a reference, either back to the primary key (InnoDB's secondary indexes) or directly to a disk location in a **heap file** (Postgres's approach, an unordered store of the actual rows); and a **covering index** (index with included columns) is the middle ground, duplicating a few extra columns directly in the index so some queries can be answered from the index alone, at the cost of more disk space and slower writes. Updating a heap-stored record in place works cleanly only if the new value isn't larger than the old one; a larger value may need relocating, requiring every index pointing to it to be updated (or a forwarding pointer left behind).

### Keeping everything in memory

Disk's two real advantages are durability (survives power loss) and lower cost per gigabyte than RAM, but as RAM gets cheaper, many real datasets fit comfortably in memory outright, giving rise to **in-memory databases**. Some (Memcached) are pure caches, acceptable to lose on restart; others aim for genuine durability via special hardware (battery-backed RAM), an append-only change log written to disk, periodic snapshots, or cross-machine replication, recoverable from disk or a replica on restart. The counterintuitive point the book stresses: the performance advantage of in-memory databases is **not** mainly about avoiding disk reads (a disk-based engine with enough RAM gets most reads served from the OS's own filesystem cache anyway); the real win is avoiding the overhead of encoding in-memory structures into a disk-writable format at all. A second benefit: in-memory engines can offer data models difficult to implement efficiently with disk-based indexes at all (e.g., Redis's priority queues and sets).

### Data storage for analytics

Despite data warehouses and OLTP databases often sharing a SQL interface on the surface, their internals diverge sharply because their query patterns differ so much (most vendors now specialize in one or the other, though a few HTAP products, SQL Server, SAP HANA, SingleStore, support both, typically via two separate internal engines behind one SQL front end). **Cloud data warehouses** (BigQuery, Redshift, Snowflake) build on scalable cloud infrastructure (object storage, serverless compute), decoupling storage from compute, so capacity for each can be adjusted independently, and integrate more readily with other cloud services (log ingestion, stream processing). Open source warehouses (Hive, Trino, Spark) have architecturally "unbundled" over time into separate, composable layers: a **query engine** (Trino, DataFusion, Presto — parses/optimizes/executes SQL, sometimes via a third-party execution framework like Spark/Flink), a **storage format** (Parquet, ORC, Lance, Nimble — how rows become bytes in a file on object storage/a distributed filesystem), a **table format** (Iceberg, Delta — defines which immutable storage-format files constitute one logical table, adding insert/delete support, time travel, GC, even transactions on top of otherwise-immutable files), and a **data catalog** (Snowflake Polaris, Databricks Unity Catalog — defines which tables exist in a database, increasingly its own standalone, REST-queryable governance service).

### Column-oriented storage

Fact tables are often 100+ columns wide, yet a typical analytical query touches only 4-5 of them (Example 4-1: a query joining `fact_sales` to two dimension tables only needs `date_key`, `product_sk`, and `quantity` from the fact table). Row-oriented storage (the OLTP/document default, Figure 4-1's CSV layout) forces you to load *every* column of every matching row even if a query only needs a few, wasting disk I/O and memory. **Column-oriented storage** inverts this: store all values of one column contiguously (Figure 4-7), so a query loads and parses only the columns it actually references. (This isn't exclusive to relational data: Parquet applies the same idea, via "shredding"/"striping" techniques from Google's Dremel paper, to nested document-shaped data too.) In practice, columnar engines break tables into blocks of thousands-to-millions of rows (often aligned to a timestamp range, since many queries filter by date), storing each block's columns separately, so a query only loads the column-blocks overlapping its actual date filter. Column storage is now near-universal in analytics: cloud warehouses (Snowflake), embedded engines (DuckDB), product-analytics systems (Pinot, Druid), storage formats (Parquet, ORC, Lance, Nimble), in-memory formats (Apache Arrow, Pandas/NumPy), and even some time-series databases (InfluxDB IOx, TimescaleDB). Be careful not to confuse this with the unrelated **wide-column (column-family)** model (Bigtable, Accumulo, HBase), which is actually row-oriented internally, just with no fixed, uniform column set per row, a naming collision, not a shared mechanism.

**Column compression.** Columns compress unusually well since consecutive values often repeat. **Bitmap encoding** (Figure 4-8) is particularly effective in warehouses: for a column with `n` distinct values, build `n` separate bitmaps (one bit per row, 1 if that row has this value), then **run-length encode** the (often very sparse) bitmaps, counting consecutive runs of 0s/1s instead of storing every bit (roaring bitmaps adaptively switch representation for maximum compactness). This makes common warehouse filter patterns extremely cheap: `WHERE product_sk IN (31, 68, 69)` is just a bitwise OR of three bitmaps; `WHERE product_sk = 30 AND store_sk = 3` is a bitwise AND of two bitmaps (valid precisely because every column's bitmap shares the same row ordering, so the k-th bit always means the same row across every column).

**Sort order.** Unlike a row store, a column store's row order doesn't have to be insertion order, you can impose a sort (as with SSTables) as an indexing mechanism, but crucially, you must sort *whole rows together* (sorting each column's values independently would destroy the ability to reconstruct which values belonged to which original row). The administrator chooses sort columns based on common query patterns (e.g., `date_key` first, so a date-range query scans only recent rows; `product_sk` second, so same-product-same-day sales land together for queries that group/filter by product within a date range). Sorting also directly boosts compression: the *first* sort column gets long, highly-compressible runs of repeated values; later sort columns are progressively more "jumbled," compressing less well, but front-loading the sort order still nets a real overall win.

**Writing to column-oriented storage.** Analytics writes are typically bulk ETL imports, not scattered single-row inserts, good, since inserting one row into the *middle* of a sorted, compressed column store would otherwise require rewriting every compressed column from that point onward. The common pattern is log-structured: new writes land first in a small, row-oriented, in-memory, sorted store; once enough accumulate, they're merged with the on-disk column-encoded files and written out together, in bulk, as new immutable files (again well suited to object storage). Queries transparently combine on-disk columnar data with the small in-memory recent-write buffer, so from the analyst's point of view, just-written data shows up immediately despite the underlying batching (Snowflake, Vertica, Pinot, Druid, and others all do this).

**Query execution: compilation and vectorization.** A complex analytical SQL query compiles down into a multi-stage **query plan** of operators, potentially distributed across machines. A naive row-by-row "interpreter" style execution (checking, for every row, which comparisons/calculations to run) is too slow at analytics scale. Two faster alternatives: **query compilation** (generate actual code, often JIT-compiled via LLVM, specialized to this exact query, similar in spirit to JVM JIT compilation) and **vectorized processing** (keep the query interpreted, but apply a fixed set of predefined operators to a whole *batch* of column values at once, e.g. passing a whole `product_sk` column plus a target ID into an equality operator yields a whole result bitmap in one call; chaining a bitwise AND of two such bitmaps, Figure 4-9, directly mirrors the earlier bitmap-filter trick). Both approaches, despite differing implementations, lean on the same modern-CPU-friendly tricks: sequential over random memory access (fewer cache misses), tight inner loops with minimal branching (keeps the CPU pipeline full), parallelism (multithreading, SIMD instructions), and operating directly on still-compressed data where possible (avoiding decode/copy overhead).

**Materialized views and data cubes.** A **materialized view** is an actual, on-disk, precomputed copy of a query's result (unlike a **virtual view**, a mere named shortcut expanded on the fly at query time); it speeds reads at the cost of needing active maintenance whenever underlying data changes (some databases automate this; specialized systems like Materialize exist purely for this). A **data cube (OLAP cube)** is a specific, warehouse-friendly materialized view: a precomputed grid of aggregates (e.g., SUM of `net_price`) across every combination of dimension values (Figure 4-10 shows a 2-dimensional slice by date and product; real fact tables with 5 dimensions imply a conceptual 5-D "hypercube"), letting common aggregate queries (e.g., "total sales per store yesterday") skip scanning millions of raw rows entirely. The cost: a cube only answers questions along its precomputed dimensions, it can't, for example, filter by price if price was never one of the cube's own dimensions, so warehouses generally retain the full raw data and use cubes only as a targeted performance boost, not a replacement.

### Multidimensional and full-text indexes

B-trees/LSM-trees only efficiently range-query a *single* attribute at a time. A **concatenated index** (e.g., a phone book's (lastname, firstname) ordering) combines several fields into one sortable key, but can only efficiently answer queries aligned with that fixed field order (a phone book sorted by last-then-first name can't efficiently find everyone with a given first name alone). Genuinely **multidimensional** queries, like "find all restaurants inside this rectangular map viewport" (a simultaneous latitude range *and* longitude range), can't be answered efficiently by any single-field or concatenated index; you need structures like **R-trees** or **Bkd-trees** (PostGIS implements R-trees via Postgres's Generalized Search Tree facility) that group nearby points into the same subtree, or alternatively, mapping 2D coordinates onto one dimension via a space-filling curve and then using an ordinary B-tree. The same idea generalizes well beyond geography: a 3D index over (red, green, blue) for color-range product search, or a 2D index over (date, temperature) for weather-observation range queries that would otherwise force scanning one full dimension and filtering the other.

**Full-text search**, at its core, is itself just another multidimensional query: treat every possible word (**term**) as its own dimension, a document has a 1 in a term's dimension if it contains that word, 0 otherwise. The standard structure here is the **inverted index**: a key-value map from term → the list of document IDs containing it (a **postings list**, itself representable as a sparse bitmap when document IDs are sequential integers). Finding documents containing *both* of two terms becomes the same bitwise-AND-of-bitmaps trick used for warehouse filters and vectorized queries. Real engines (Lucene, used by Elasticsearch/Solr) store term→postings-list mappings in SSTable-like sorted files merged via the same log-structured/LSM approach covered earlier in the chapter (Postgres's GIN index type uses postings lists too, including inside JSON documents). Beyond whole words, **n-grams** (all substrings of length n, e.g. trigrams of "hello": `hel`, `ell`, `llo`) let you index and search arbitrary substrings (even regular expressions), at the cost of a much larger index. Lucene also tolerates typos via **edit distance** search (how many single-character insertions/deletions/substitutions separate two words), implemented via a finite state automaton (similar to a trie) transformed into a **Levenshtein automaton** for efficient fuzzy matching.

**Vector embeddings and semantic search.** Going beyond synonym/typo matching to actual *meaning*: **embedding models** (often LLMs or other neural networks; Word2Vec, BERT, GPT are named examples, and modern models are increasingly multimodal, covering text, images, audio in one model) translate a document into a **vector embedding**, an array of floating-point numbers representing a point in a high-dimensional abstract space, constructed so that semantically *similar* inputs land near each other in that space, even if they share no words in common (the chapter's example: "canceling your subscription" and "how to close my account" should land close together). Individual numbers in the vector carry no human-interpretable meaning on their own, only relative position matters. Closeness is measured via **cosine similarity** (angle between two vectors) or **Euclidean distance** (straight-line distance). Because plain R-trees don't scale to the very high dimensionality (often 1,000+) real embedding vectors use, specialized **vector indexes** exist: **flat indexes** (compare the query against every stored vector directly, exact but slow, O(n) per query); **inverted file (IVF) indexes** (cluster the vector space into partitions/"centroids," only compare against a chosen number of nearby partitions, called **probes**, faster but approximate, since a query and a genuinely-close document can land in different partitions); and **HNSW (Hierarchical Navigable Small World) indexes** (Figure 4-11: multiple stacked graph "layers," each layer's nodes connected to their nearby-vector neighbors; a query starts at the sparse top layer, finds its nearest node there, drops to the same node in the next, denser layer below, and repeats until reaching the bottom, fully-connected layer, also approximate, like IVF). Facebook's Faiss library and PostgreSQL's `pgvector` extension both implement IVF and HNSW.

### Chapter summary

OLTP storage engines split into two philosophies: **log-structured** (append-only, periodically compacted; SSTables, LSM-trees, RocksDB, Cassandra, HBase, ScyllaDB, Lucene; generally higher write throughput) and **update-in-place** (B-trees; the dominant choice in relational OLTP databases; generally faster, more predictable reads). Analytical storage instead leans on **column-oriented** layouts, compression, and either JIT query compilation or vectorized execution, to minimize both disk I/O and CPU time for queries scanning huge row counts but few columns. Beyond single-attribute indexes, **multidimensional indexes** (R-trees) answer simultaneous multi-column range queries (e.g., geospatial search), and **full-text**/**vector indexes** extend the same underlying "index = structure data for a specific access pattern" idea to keyword search and ML-driven semantic similarity search, respectively. None of this is meant to make you a storage-engine implementer, the goal is vocabulary: enough to read a real database's own tuning documentation and reason about *why* a given setting or index choice would help or hurt your specific workload.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Log (in this book's sense) | An append-only sequence of records on disk, not necessarily human-readable |
| Memtable | In-memory sorted structure holding the most recent writes, before flushing to disk |
| SSTable | A file of key-value pairs sorted by key, each key appearing once |
| Sparse index | An index storing only some keys (e.g. one per block), relying on sort order to find the rest |
| Compaction | Background merging of segment files, discarding overwritten/deleted values |
| Tombstone | A special deletion record telling compaction to discard a key's earlier values |
| LSM-tree | The append-and-merge storage philosophy behind SSTables, RocksDB, Cassandra, etc. |
| Bloom filter | A compact, probabilistic structure for fast "definitely absent / probably present" checks |
| B-tree | A sorted, fixed-size-page, update-in-place tree structure; the relational-database default |
| Page / branching factor | A B-tree's fixed-size storage unit / how many children one page can reference |
| Write-ahead log (WAL) | An append-only log of pending changes, written before modifying the real data, for crash recovery |
| Write amplification | Ratio of actual bytes written to disk vs. the minimum an append-only log would need |
| Clustered / covering index | Index storing the full row inline / storing a few extra columns alongside the key |
| Heap file | An unordered store of actual row data, referenced by indexes rather than holding data itself |
| In-memory database | A database primarily serving reads/writes from RAM, sometimes still durable via disk logging |
| Column-oriented storage | Storing each column's values contiguously, so a query loads only the columns it needs |
| Bitmap encoding / run-length encoding | Representing a column's distinct values as per-value bitmaps / compressing runs of repeats |
| Query compilation / vectorization | Generating specialized machine code per query / batch-processing column values with fixed operators |
| Materialized view / data cube | An on-disk precomputed query result / a precomputed grid of aggregates across dimension combinations |
| Concatenated index | A multi-field index formed by appending one column's sort key after another's |
| R-tree | A spatial index that groups nearby multidimensional points into the same subtree |
| Inverted index / postings list | A term-to-matching-document-IDs map used for full-text search |
| Vector embedding | A floating-point array representing a document's position in a semantic similarity space |
| IVF / HNSW index | Clustered-partition / multi-layer-graph approximate nearest-neighbor vector search structures |

## Explain it simply (the Feynman test)

Imagine two ways to organize a huge pile of receipts you need to search later. **Method one (B-tree-like)**: you keep them in labeled folders in strict alphabetical order by store name, and whenever a new receipt needs to go between two existing ones, you shuffle the folder's contents to make room. Finding any receipt is fast (you know exactly which folder to open), but filing a new one is slower, since you might have to shuffle things around every time. **Method two (LSM-tree-like)**: you just toss every new receipt onto the top of a growing stack on your desk (instant filing, zero shuffling), and only once in a while do you take a break to sort the whole stack into a new, tidy, alphabetized pile, merging it with your older tidy piles. Filing is always instant; finding something old might mean checking a few piles before you locate it. Neither method is "wrong," one optimizes for "I file things constantly," the other for "I look things up constantly."

**Column-oriented storage**, simply: imagine a class roster where you'd normally write one line per student (name, grade, attendance, locker number, all together). If a teacher only ever wants "the attendance column for every student," flipping through 30 individual student cards is slow. Instead, keep one long list of just names, a separate long list of just grades, a separate long list of just attendance, etc. Now "just attendance" is one list you read straight through, you never have to touch the other columns at all.

**Vector embeddings**, simply: imagine every sentence gets dropped onto a huge map based on its "topic neighborhood," sentences about similar things land near each other, even if they don't share a single actual word. "Cancel my subscription" and "close my account" end up as neighboring dots on this imaginary map, purely because they mean similar things, searching then just means "find the dots nearest to my query's dot."

## First-principles breakdown

**Claim: "LSM-trees suit write-heavy workloads; B-trees suit read-heavy workloads."** Decompose to fundamentals: the underlying physical constraint is that sequential disk writes are cheaper than random disk writes (true, to different degrees, on both HDDs and SSDs, for genuinely different mechanical/flash-erase reasons). An LSM-tree's design commits *entirely* to sequential writes (memtable flushes and compaction both write whole new files in one pass) in exchange for reads sometimes needing to check multiple files; a B-tree's design commits to a shallow, predictable lookup path (few page reads per lookup, always) in exchange for writes being scattered, in-place, random page overwrites. Neither design is "better," each is a direct, deliberate trade of one operation's cost for the other's, so the rule of thumb isn't really about LSM-trees or B-trees as technologies, it's a restatement of the underlying sequential-vs-random-I/O physics each one chooses to optimize around. The boundary condition the book itself flags: real benchmarks are sensitive to workload specifics (key/value sizes, overwrite frequency, read/write ratio), so the rule of thumb is a starting hypothesis to test, not a guarantee, and hybrid designs exist precisely because the trade-off isn't all-or-nothing.

**Claim: "Column-oriented storage helps analytics because queries only touch a few columns."** The underlying mechanism: disk I/O cost for a query is proportional to the *bytes actually read off disk*, not to the number of logical rows examined. A row store physically interleaves every column's bytes together, so reading "just 3 of 100 columns" for a billion rows still means reading (and then discarding) the other 97 columns' bytes for every one of those rows, the physical layout makes partial-row reads impossible at the I/O level. A column store's layout makes the "read only the columns a query needs" possible *at the I/O level itself*, not just logically, you only ever touch the bytes belonging to columns actually referenced. The hidden boundary condition: this advantage assumes queries routinely touch a small, consistent subset of a wide table's columns (true of most real analytics, by the book's own measurement: 4-5 of 100+ columns). If a workload instead routinely needs nearly every column of each row it touches (a classic OLTP access pattern: "give me this whole user record"), column orientation's advantage disappears and its downside (reconstructing a full row means reassembling it from many separate column files) actively works against you instead, which is exactly why OLTP engines stay row-oriented by default.

## Visual representation

![Figure 4-1 from the book: Storing a log of key-value pairs, indexed with an in-memory hash map](Images/Ch4-Figure-4-1-log-structured-hash-map.png)
*Figure 4-1 (the book's own diagram): each append updates an in-memory hash map from key to byte offset.*

```mermaid
flowchart LR
    W[Write key, value] --> Log[(Append-only log file)]
    W --> H[In-memory hash map\nkey -> byte offset]
    R[Read key] --> H
    H -->|seek to offset| Log
```

![Figure 4-2 from the book: An SSTable with a sparse index](Images/Ch4-Figure-4-2-sstable-sparse-index.png)
*Figure 4-2 (the book's own diagram): a sorted file of key-value pairs with a sparse index pointing to the start of each block.*

```mermaid
flowchart TD
    A[Write arrives] --> B[Insert into memtable\nin-memory sorted tree]
    B --> C{Memtable over\nsize threshold?}
    C -->|No| A
    C -->|Yes| D[Flush memtable to disk\nas a new immutable SSTable segment]
    D --> E[Background compaction\nmerges + discards overwritten/deleted keys]
    F[Read arrives] --> G[Check memtable]
    G --> H[Check newest segment, then\nnext-older segments in turn]
```

![Figure 4-5 from the book: Looking up key 251 using a B-tree index](Images/Ch4-Figure-4-5-btree-lookup.png)
*Figure 4-5 (the book's own diagram): from the root page, follow references down through progressively narrower key ranges to a leaf page.*

![Figure 4-7 from the book: Storing relational data by column rather than by row](Images/Ch4-Figure-4-7-columnar-storage.png)
*Figure 4-7 (the book's own diagram): the same fact_sales rows, reorganized so each column's values are stored contiguously.*

![Figure 4-11 from the book: Searching an HNSW index for the vector closest to a query](Images/Ch4-Figure-4-11-hnsw-index.png)
*Figure 4-11 (the book's own diagram): a query descends through sparser to denser graph layers, refining toward the nearest vector at each level.*

```mermaid
flowchart TD
    Start([Choose a storage engine]) --> Q1{Workload is mostly\nwrites, or mostly reads?}
    Q1 -->|Write-heavy| LSM[Log-structured / LSM-tree\ne.g. RocksDB, Cassandra]
    Q1 -->|Read-heavy, predictable| BTree[B-tree\ne.g. PostgreSQL, MySQL InnoDB]
    Q1 -->|Analytical: few columns,\nmany rows scanned| Col[Column-oriented storage\ne.g. Snowflake, DuckDB]
    Q1 -->|Geospatial / multi-field range| Multi[Multidimensional index\ne.g. R-tree]
    Q1 -->|Keyword search| FTS[Inverted index\ne.g. Lucene]
    Q1 -->|Semantic / similarity search| Vec[Vector index\ne.g. HNSW, IVF]
```

## Worked example - built directly in your vault

See [[Examples/Chapter 4 - Bloom Filter|Chapter 4 - Bloom Filter]] for a small, verified Python snippet implementing a toy Bloom filter, demonstrating the false-positive mechanic the chapter describes.

## Real-world implementation guide

Next time you're choosing or tuning a database for a real project:

1. **Characterize your read/write ratio honestly** before picking an engine. Heavy writes, few reads → lean LSM (RocksDB-family). Read-heavy, latency-sensitive → lean B-tree (Postgres/MySQL default indexes are already this).
2. **Add indexes deliberately, not by default.** For each index you're tempted to add, name the specific query it serves, and remember every index you add is a tax on every future write.
3. **If you're building anything resembling analytics** (dashboards, reports, aggregation over many rows), don't force it through your OLTP row-store, consider a genuinely columnar engine (even an embedded one like DuckDB) instead of fighting your OLTP database's row-oriented layout.
4. **If you need "find things similar to X" (not just exact match)**, this is the vector-embedding use case, not a job for a regular B-tree or even a full-text inverted index.

This week's checklist:
- [ ] Write down your main table's actual read:write ratio, even roughly.
- [ ] List every index on your main table and the specific query each one serves, delete (or don't add) any you can't justify.
- [ ] If you run any aggregate/reporting queries against your OLTP database directly, note that down as a candidate to move to a columnar/analytics engine later.

## What the book doesn't tell you - community perspective (2024-2025)

- Independent chapter write-ups (e.g. blog.joannefei.com's DDIA Ch. 4 notes) consistently flag this as one of the most "mechanism-heavy" chapters in the book and recommend pairing it with hands-on exploration, actually running `EXPLAIN` on queries against a real Postgres (B-tree) and a real RocksDB/Cassandra-backed store (LSM), to see the chapter's abstractions show up as real, measurable latency differences.
- Practitioner commentary on LSM-tree tuning (Mark Callaghan's writing, cited directly in the book's own references) stresses that the "LSM is better for writes, B-tree for reads" rule of thumb is a starting hypothesis, not a guarantee, read amplification in a poorly-tuned LSM system under heavy compaction pressure can erase the expected write advantage entirely, reinforcing the chapter's own caution to benchmark your actual workload rather than trust the rule of thumb blindly.
- Community discussion of vector databases (pgvector, Faiss-based systems) since the book's writing has increasingly focused on hybrid search, combining a traditional inverted index (exact keyword match) with a vector index (semantic similarity) in the same query, since real-world retrieval-augmented-generation systems often need both, a nuance the chapter's brief treatment doesn't have room to explore.

## Deeper commentary - how this applies to your setup specifically

For a personal project, you almost never need to think about this chapter's internals directly, Postgres/SQLite's B-tree defaults are right for nearly everything at small scale. Where this chapter earns its keep for you specifically is the moment you add your first genuinely analytical query (a dashboard, a report) against your main OLTP database and notice it's slow, that's the exact symptom this chapter explains (a row store forced into a column-store-shaped job) and the exact moment "maybe I should run this against DuckDB instead" becomes a concrete, justified decision rather than a guess.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Name your project's actual read/write ratio, and check whether your database's default storage engine (B-tree, almost certainly, if you're on Postgres/MySQL/SQLite) actually matches that ratio's needs.
- [ ] Audit your indexes: for each one, name the query it serves, or consider dropping it.
- [ ] If you run aggregate/reporting queries directly against your main database, note that as a future candidate for a dedicated columnar/analytics engine.
- [ ] If you've ever wanted "search for similar items" rather than "search for exact matches," recognize that as the vector-embedding use case from this chapter, not a job for your existing full-text or B-tree index.

## Questions / things to decide for your own vault

- Once Chapter 7 (Sharding) is done, should this chapter's secondary-index discussion get a forward cross-link, since sharding interacts directly with how secondary indexes are distributed (local vs. global secondary indexes)?
- Should the "Where Does This Go" quick-reference note mentioned in earlier chapters now be built, given this chapter adds a genuinely large new classification question (which storage engine family fits a given workload)?

## Glossary (chapter-specific, beginner-oriented)

- **Torn page** - a page partially written to disk when a crash or power failure interrupts the write, corrupting it.
- **Journaling** - the filesystem-level equivalent of a database's write-ahead log.
- **Centroid** - in an IVF vector index, the representative center point of one partition/cluster of vectors.
- **Edit distance** - the minimum number of single-character insertions, deletions, or substitutions needed to turn one word into another.
- **n-gram** - a substring of length n, used to build indexes that can match arbitrary substrings, not just whole words.
- **Hypercube** - the conceptual extension of a 2D data cube to more than two dimensions.

## Practice

- Exercises: [[Chapter 4 - Exercises]] - Answers: [[Chapter 4 - Exercises - Answers]]
- Quiz: [[Chapter 4 - Quiz]] - Answers: [[Chapter 4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4 - First-Principles Assignments]] - Answers: [[Chapter 4 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch4`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"How Databases Actually Store Your Data (B-Trees vs LSM Trees Explained)", a video directly covering this chapter's two core storage engine philosophies. [Watch on YouTube](https://www.youtube.com/watch?v=Q9xD4J3tezw)

## Sources (external, beyond the book)

- [DDIA Chapter 4 Notes: Storage and Retrieval - blog.joannefei.com](https://blog.joannefei.com/ddia-ch4-storage-b-tree-lsm-tree/)
- [How Databases Actually Store Your Data (B-Trees vs LSM Trees Explained) (YouTube)](https://www.youtube.com/watch?v=Q9xD4J3tezw)

## Footnotes

[^9]: Fay Chang, Jeffrey Dean, Sanjay Ghemawat, Wilson C. Hsieh, Deborah A. Wallach, Mike Burrows, Tushar Chandra, Andrew Fikes, and Robert E. Gruber. "Bigtable: A Distributed Storage System for Structured Data." At 7th USENIX Symposium on Operating System Design and Implementation (OSDI), November 2006.
[^10]: Patrick O'Neil, Edward Cheng, Dieter Gawlick, and Elizabeth O'Neil. "The Log-Structured Merge-Tree (LSM-Tree)." Acta Informatica, volume 33, issue 4, pages 351-385, June 1996. doi:10.1007/s002360050048
[^13]: Burton H. Bloom. "Space/Time Trade-offs in Hash Coding with Allowable Errors." Communications of the ACM, volume 13, issue 7, pages 422-426, July 1970. doi:10.1145/362686.362692
[^21]: Rudolf Bayer and Edward M. McCreight. "Organization and Maintenance of Large Ordered Indices." Boeing Scientific Research Laboratories, report no. 20, July 1970. doi:10.1145/1734663.1734671
[^56]: Michael Stonebraker, Daniel J. Abadi, Adam Batkin, Xuedong Chen, Mitch Cherniack, Miguel Ferreira, Edmond Lau, Amerson Lin, Sam Madden, Elizabeth O'Neil, Pat O'Neil, Alex Rasin, Nga Tran, and Stan Zdonik. "C-Store: A Column-Oriented DBMS." At 31st International Conference on Very Large Data Bases (VLDB), September 2005.
[^58]: Sergey Melnik, Andrey Gubarev, Jing Jing Long, Geoffrey Romer, Shiva Shivakumar, Matt Tolton, and Theo Vassilakis. "Dremel: Interactive Analysis of Web-Scale Datasets." At 36th International Conference on Very Large Data Bases (VLDB), September 2010. doi:10.14778/1920841.1920886

*(The book's Chapter 4 contains 104 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick - what I'd flag as most important

- The chapter's deepest, most reusable idea is that every storage structure in this chapter is a deliberate trade of write cost against read cost (or vice versa), there is no free-lunch storage engine, and the "right" choice is entirely a function of your actual workload, not a universal best practice.
- Bloom filters are a small, elegant idea worth understanding on their own merits beyond LSM-trees: a tiny amount of memory buys you the ability to skip almost all unnecessary disk reads, accepting a controlled, tunable rate of false positives in exchange.
- Vector embeddings and HNSW indexes are the newest material here (absent from the book's 1st edition) and the fastest-moving part of this chapter's content, worth deliberately re-checking against current practice periodically, since this specific area is evolving faster than the rest of the chapter's decades-old foundations.

## Related

- Previous: [[Chapter 3 - Data Models and Query Languages]]
- Next: [[Chapter 5 - Encoding and Evolution]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
