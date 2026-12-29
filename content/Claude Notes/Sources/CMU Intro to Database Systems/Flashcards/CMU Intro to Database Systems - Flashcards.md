# CMU Intro to Database Systems — Flashcards

Spaced-repetition deck for the whole course, using the [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) plugin's plain-Markdown card syntax (install it yourself via Settings → Community plugins to get automated FSRS/SM-2 scheduling — this file works as plain Markdown without it).


#flashcards/cmu-db/lecture1

What is a database, as distinguished from a database management system (DBMS)?::A database is a collection of interrelated data modeling some part of the real world (e.g., a student roster); a DBMS is the software that manages, stores, and queries that data.

What is a data model?::A high-level abstraction that specifies what kinds of things can exist in a database and how they relate to each other (the "rules" — e.g., relational, document, key/value, graph).

What are the three core principles of the relational model?::(1) Data is represented as relations (unordered sets of tuples). (2) Relationships are represented via shared values, not physical pointers. (3) Access happens through a high-level declarative interface — you state the desired result, not the steps to get it.

Why did the CODASYL "programmer as navigator" model lose out to the relational model?::It required programmers to write code that explicitly traversed the system's actual underlying data structures, hardcoding an execution order that could silently become wrong or inefficient as the data changed over time.

What is physical data independence?::The ability to change a database's physical storage layout (files, indexes, page structure) without having to change the logical schema or any application code built on top of it.

Why does the lecture recommend synthetic/surrogate primary keys over natural keys like a person's name?::Natural keys chosen from the real world (names, titles) can collide between different real-world entities, breaking the uniqueness guarantee a primary key must provide; surrogate keys (auto-incrementing IDs) are generated and guaranteed unique by the database itself.

Why did the music-store example need a separate `artist_album` junction table instead of a plain `artist_id` column on `album`?::Because a single foreign-key column assumes exactly one artist per album, which breaks for collaborations/mixtapes with multiple artists — a junction table with a composite primary key models the many-to-many relationship correctly.

What does the relational algebra select operator (σ) do, and what SQL clause does it correspond to?::It filters tuples from a relation according to a Boolean predicate (first-order logic over attribute comparisons); it corresponds to SQL's `WHERE` clause.

What does the relational algebra projection operator (π) do, and what SQL clause does it correspond to?::It chooses, reorders, renames, or derives output attributes from a relation's tuples; it corresponds to SQL's `SELECT` column list.

What is the difference between a Cartesian product (×) and a join (⋈) in relational algebra?::A Cartesian product combines every tuple of one relation with every tuple of another, producing all attribute combinations with no filtering; a join is conceptually a Cartesian product immediately filtered by a match predicate between the two relations.

Why does the lecture recommend an explicit join predicate over relying on a "natural join"?::A natural join silently infers matching attributes by name and type, which can produce an unintended match (or miss an intended one) if the schema changes — an explicit predicate states the intended match directly and is less error-prone.

What is the key difference between relational algebra and relational calculus/SQL?::Relational algebra is procedural — the programmer specifies the exact sequence of operations/execution order; relational calculus (and SQL, built on it) is non-procedural/declarative — the programmer specifies only the desired result, leaving execution order to the system's query optimizer.

Why does the lecture argue that writing relational algebra directly (as an execution plan) defeats the purpose of the relational model?::Because relational algebra, taken literally, specifies an exact order of operations — hardcoding this removes the optimizer's freedom to choose the most efficient plan as data distributions change over time, which is exactly the flexibility the declarative relational model was designed to provide.

Why can filtering before joining be dramatically faster than joining before filtering?::Filtering a relation down to a small subset first means the subsequent join only has to process that small number of rows, instead of first materializing a potentially enormous joined result and only then discarding most of it — "always think of extremes" (e.g., a trillion-row table) makes the cost difference concrete.

Can relational algebra's original seven operators express recursive queries (e.g., org-chart traversal)?::No — this is a proven theoretical limitation; SQL closed the gap only with the `WITH RECURSIVE` / recursive common table expression (CTE) construct added in the SQL:1999 standard, which makes SQL provably Turing-complete.


#flashcards/cmu-db/lecture2

What did IBM's original relational query language prototype, built before SQL, call itself, and why was it abandoned? :: **SQUARE** — it used an esoteric vertical syntax with no keyboard support to write it, so it was never actually used.

What word did SEQUEL/SQL originally stand for? :: **S**tructured **E**nglish **QU**ery **L**anguage (renamed to just "SQL" after a trademark dispute when IBM commercialized it).

Does SQL operate on sets or bags by default, and what's the practical consequence? :: **Bags** — unordered collections that allow duplicates by default; use `DISTINCT` to force set semantics (de-duplication costs extra work, so it isn't automatic).

What are SQL's three sub-languages, and give one example statement for each? :: **DML** (SELECT/INSERT/UPDATE/DELETE), **DDL** (CREATE TABLE/INDEX/VIEW), **DCL** (GRANT/REVOKE — access control).

What is the correct SQL logical evaluation order? :: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.

Why can't you reference a SELECT-list alias inside a WHERE clause, but sometimes you can't reference one inside HAVING either? :: Because, per the logical evaluation order, both WHERE and HAVING run *before* SELECT's aliases are created — some systems are strict about this and require you to repeat the full expression.

What cross-vendor bug did MySQL's naive date subtraction produce in the lecture's demo, and why? :: It returned **726** instead of the correct 238, because MySQL cast the dates to an integer by concatenating year/month/day digits rather than computing a true calendar day difference.

What is a LATERAL join, and why does it break SQL's usual declarative model? :: A join that lets one subquery reference a *sibling* subquery's output at the same nesting level — it requires explicit execution-order awareness, unlike the rest of SQL where order shouldn't matter.

What is a CTE, and what's its main readability advantage over a nested subquery? :: A Common Table Expression (`WITH name AS (...) SELECT ...`) — a named, disposable, inline result set declared up front and referenced below, vs. a nested subquery embedded inline in the middle of the main query.

What's the key structural difference between GROUP BY and a window function's PARTITION BY? :: GROUP BY collapses each group into one output row (destroying per-row detail); PARTITION BY computes the same kind of aggregate but keeps every original row in the output.

What research system did Pavlo credit with automatically rewriting nearly any nested/correlated subquery for efficient execution, and what is it commercialized as? :: **Umbra** (Thomas Neumann's TUM research group), commercialized as **CedarDB**.

What is dbt, in Drew Banin's own one-sentence summary? :: "Transform data into [a] data warehouse and do it like a software engineer would write code."

Does dbt have its own query execution engine? :: No — dbt has no execution engine of its own; it pushes all SQL execution down to the customer's data warehouse (Snowflake, BigQuery, Redshift, Databricks, etc.).

What templating language does dbt layer on top of plain SQL, and what does it add? :: **Jinja** — it adds dependency-edge declarations between models (`ref()`), for-loops over tables, and the ability to union tables with divergent schemas.

What five failure modes does Drew Banin name as the "giant mess" that dbt solves? :: No data lineage, no documentation, no deployment process, no QA, and duplicated business logic (e.g., "customer" defined differently across dashboards).

# Flashcards — Lecture 3 — Database Storage: Files, Pages, Tuples

TEMP file — written by an isolated agent processing Lecture 3 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture3`

What does "disk-oriented" / "disk-based" database architecture assume about where the primary copy of the data lives?::That it lives on nonvolatile disk, and must be explicitly staged into volatile memory before it can be read or written. #flashcards/cmu-db/lecture3

What is the smallest unit of data a storage device can guarantee writing atomically called?::The hardware page (typically 4KB). #flashcards/cmu-db/lecture3

Why does sequential I/O matter so much more in database systems than in typical intro-course algorithm analysis?::Real disks/SSDs have a large latency gap between random and sequential access, unlike the uniform-cost-per-access assumption used in algorithms like quicksort. #flashcards/cmu-db/lecture3

What is a heap file?::An unordered collection of pages where tuples can be stored anywhere there is free space. #flashcards/cmu-db/lecture3

What is a page directory?::Metadata (itself stored as pages) that maps page IDs/numbers to their physical file and offset location. #flashcards/cmu-db/lecture3

In a slotted page, what two regions grow toward each other from opposite ends of the page?::The slot array (grows down from the header) and the tuple data region (grows up from the bottom). #flashcards/cmu-db/lecture3

What problem does the slot array's indirection solve when a page is compacted?::It lets the system move a tuple's physical bytes within the page by updating only that tuple's slot entry — no external index or reference needs to change. #flashcards/cmu-db/lecture3

What does a Record ID (RID) typically encode?::A tuple's physical location, typically as (page ID, slot number) — not safe for applications to persist or rely on long-term. #flashcards/cmu-db/lecture3

Which real system is the stated outlier that actually stores its row ID (rather than deriving it at read time) and uses it as the de facto primary key?::SQLite (`rowid`). #flashcards/cmu-db/lecture3

What is the most common way a DBMS tracks which columns in a tuple are NULL?::A null bitmap stored in the tuple's header, with one bit per attribute. #flashcards/cmu-db/lecture3

Why is the "one-byte-per-attribute null flag" approach called out as a bad idea in the lecture?::Because of alignment requirements, a conceptual 1-bit flag actually costs a full extra byte (or more) per attribute, bloating every tuple. #flashcards/cmu-db/lecture3

Why can't native IEEE 754 floating point be used for money in most database systems?::It cannot exactly represent many decimal fractions (e.g. 0.1 + 0.2 ≠ exactly 0.3), causing unacceptable rounding/precision drift for domains needing exact correctness. #flashcards/cmu-db/lecture3

What is an overflow page?::A separate page that stores an oversized attribute value; the original tuple keeps only a pointer (page/offset) plus the value's size. #flashcards/cmu-db/lecture3

What optimization lets a query check a string prefix without following an overflow pointer?::"German strings" — storing a short prefix of the overflowed value inline alongside the pointer. #flashcards/cmu-db/lecture3

What is external value storage (e.g. Oracle BFILE, SQL Server FILESTREAM) used for?::Storing very large blobs (e.g. a 20GB video) outside the database's own transactional storage, on cheaper media, while the DB keeps only a pointer/URI. #flashcards/cmu-db/lecture3

Why do read-heavy workloads generally favor larger database pages while write-heavy workloads favor smaller ones?::Larger pages amortize sequential-scan I/O over more useful data; smaller pages limit the write-amplification cost of rewriting an entire page to change a single byte, since nonvolatile storage is block-addressable. #flashcards/cmu-db/lecture3

What are the three distinct "page" concepts described in the lecture, from lowest to highest level?::Hardware page (storage device's atomic write unit) → OS page (the operating system's logical page) → Database page (the DBMS's own page size, independently configurable). #flashcards/cmu-db/lecture3

#flashcards/cmu-db/lecture4

What does a "frame" mean in buffer pool terminology, and why is a new term needed instead of reusing "page"? ::
A frame is a fixed-size slot in the buffer pool that can hold exactly one page. A new term is needed because "page" already refers to the on-disk unit, and "buffer"/"cache" already refers to the whole pool — frame names just the individual memory slot.

What guarantee does the buffer pool manager make once it hands back a page pointer? ::
The pointer stays valid until the caller explicitly says it's done with the page — enforced via a pin/reference counter that blocks eviction while count > 0.

What is the difference between the page directory and the page table? ::
The page directory maps page ID → disk offset (finds pages on disk). The page table maps page ID → frame location + metadata (finds pages currently in memory).

What is the difference between a "lock" and a "latch" in database terminology? ::
A lock protects logical entities (tuples, pages, indexes) from other transactions and includes deadlock/rollback handling. A latch is a low-level mutex protecting internal data structures (like the page table) from the system's own concurrent threads, with no automatic recovery if misused.

Name the four problems with using mmap for database buffer management. ::
(1) No control over dirty-page writeback timing. (2) Threads stall unconditionally on major page faults. (3) Error handling becomes system-wide (interrupts) instead of localized. (4) It's slower than a purpose-built buffer pool.

What is "sequential flooding" and which two classic replacement policies are vulnerable to it? ::
A full/sequential scan evicts genuinely hot pages because it touches every page exactly once, destroying accumulated recency information. Both LRU and Clock are vulnerable, since both rely purely on recency.

How does the Clock replacement algorithm approximate LRU? ::
It replaces a per-page timestamp with a single reference/access bit per page, swept by a circular "clock hand": if the bit is set, clear it and move on (second chance); if clear, evict. Cheaper metadata, less exact than true LRU.

Why does plain LFU (Least Frequently Used) fail as a standalone replacement policy? ::
It has no time dimension — a page accessed heavily once (e.g., an overnight batch burst) earns a permanently high count with no mechanism to decay that stale popularity, so it's never evicted even though it's no longer useful.

What specific weakness does LRU-K fix, and how? ::
LRU-K fixes LFU's "permanent stale popularity" and LRU's "one-time-scan blindness" by tracking each page's K most recent access timestamps and evicting based on the distance from now to the K-th-most-recent access (using infinity for pages with fewer than K accesses).

What is a "ghost cache" / "ghost list" and what does it prevent? ::
A ghost cache keeps access-history timestamps for recently evicted pages (without their data), preventing the system from having to "re-learn" a page's hotness from scratch if it's brought back into memory.

What is ARC (Adaptive Replacement Cache) and why was it designed the way it was? ::
ARC combines recency (LRU-like) and frequency (LFU-like) tracking with a self-tuning parameter that automatically adjusts how much weight to give each, based on observed workload, plus a ghost list — avoiding the need to manually tune the recency/frequency balance.

Why did PostgreSQL replace its ARC-based buffer manager shortly after shipping it in version 8.0.0? ::
Concerns over an active IBM patent on the ARC algorithm (US 6,996,676) — not a technical or performance failure. Postgres switched to a Clock-sweep algorithm instead.

Why does Postgres recommend ~25% of RAM for shared_buffers while most other systems recommend ~80%? ::
Postgres still relies on the OS page cache in addition to its own buffer pool, so it leaves the majority of RAM for the OS cache rather than claiming most of it directly, unlike direct-I/O-based systems that have only one memory copy of each page.

What problem does direct I/O (O_DIRECT) solve that a database's own buffer pool alone cannot? ::
It eliminates "double buffering" — without it, normal read()/write() calls still pass through the OS page cache even when the database has its own buffer pool, so a page can exist as two separate in-memory copies simultaneously.

What was the core mechanism behind the pre-2018 Linux "fsync-gate" bug? ::
A failed background writeback cleared the kernel's per-file error flag and marked the dirty page clean when it reported the error to the first caller; a subsequent retried fsync() call would then see no error and falsely report success, even though the data was never written and had already been discarded from memory.

What is the correct response to a failed fsync(), according to the lesson learned from fsync-gate? ::
Never retry — treat it as fatal, PANIC/crash, and recover via write-ahead log replay, since a retry can falsely report success on data that was already lost.

Why must asynchronous I/O (AIO) generally be built before direct I/O becomes a net performance win in Postgres? ::
Direct I/O bypasses the OS page cache, forfeiting its free read-ahead and write-buffering benefits; without AIO to let the database replace those benefits with its own asynchronous prefetch/writeback, direct I/O alone would be slower, not faster.

#flashcards/cmu-db/lecture5

What is a mem-table in a log-structured storage system?
?
An in-memory, sorted data structure holding the newest writes (puts/deletes); supports in-place updates since it's volatile.

What is an SS-table (sorted string table)?
?
An immutable, sorted, on-disk file produced by flushing a full mem-table; records are sorted low-to-high by key within the file.

Why are writes fast in a log-structured (LSM-tree) storage system?
?
Because every logical insert/update/delete becomes a sequential append (to the mem-table, and eventually an SS-table), avoiding expensive random in-place writes.

What is the read-path cost trade-off that log-structured storage makes?
?
Writes become fast appends, but reads may need to check the mem-table and then multiple SS-tables (newest first) before finding the current value — the lecture's core read/write trade-off.

What does a tombstone record represent, and why is deleting cheap in an LSM tree?
?
A tombstone marks a key as logically deleted. Deleting is cheap because you just append a delete record for the key — no need to fetch and physically remove existing data first.

What is compaction, and why is it necessary?
?
The background process that merges SS-tables, keeping only the newest version of each key and dropping superseded puts/tombstones; necessary because otherwise stale, redundant records accumulate forever and reads/space keep getting worse.

How does the sort-merge compaction algorithm resolve a key that appears in both a newer and an older SS-table?
?
It keeps only the record from the newer SS-table and discards the older one, advancing both cursors past that key.

What distinguishes leveled compaction from universal compaction?
?
Leveled compaction maintains multiple levels of increasing size with non-overlapping key ranges per level (optimized for reads); universal compaction keeps one tier and merges more surgically, optimized for write-heavy, recency-biased workloads.

Why does leveled compaction guarantee at most one SS-table per level (below Level 0) for a given key?
?
Because compaction into those levels is a merge that explicitly produces non-overlapping key ranges across the level's SS-tables by construction.

Why can Level 0 SS-tables have overlapping key ranges while Level 1+ cannot?
?
Level 0 receives raw mem-table flushes directly with no merge step; Level 1+ SS-tables are the output of a compaction merge that enforces non-overlapping ranges.

What is write amplification in an LSM tree?
?
A single logical write ending up physically re-read and re-written to disk multiple times across successive compaction passes, even if the application never touches that key again.

What was the first major technical change Facebook made when forking Google's LevelDB into RocksDB?
?
Removing mmap() and replacing it with an explicit buffer-pool manager.

According to Joseph Victor's SingleStore talk, why can no column store be as fast as a row store on point queries (and vice versa for scans)?
?
Row-oriented layouts keep a record's attributes physically adjacent (fast single-row fetch); column-oriented layouts scatter a record's attributes across separate per-column structures (fast scans, slow single-row reconstruction) — each is intrinsically good at one and bad at the other.

How does SingleStore make its column store tolerate transactional (point-update) workloads?
?
By making the column-store encoding seekable and adding secondary hash indexes with per-row offsets, plus row-store-style locking, over a hot row-store segment bolted onto the column store.

What problem does index-organized storage solve, and what does it leave unsolved?
?
It solves the double-lookup problem (index → record ID → separate page fetch) by storing the full tuple in the index leaf node itself. It leaves unsolved the in-place-update/fragmentation/append-only-storage problems that motivate log-structured storage.

#flashcards/cmu-db/lecture6

What are the three database workload categories introduced in this lecture?
?
OLTP (write-heavy, simple queries, small per-operation data), OLAP (read-heavy, complex analytical queries over large existing data), and HTAP (hybrid — fast transactions and analytics on the same live data, "holy grail," often hit-or-miss).

What is the N-ary Storage Model (NSM), and what workload is it optimized for?
?
The row store: all of a tuple's attributes are stored contiguously within a page. Optimized for OLTP — fast inserts/updates/deletes and point lookups that need a whole tuple.

Why do row stores perform poorly on analytical queries?
?
Because a tuple's attributes are stored together, any query touching a page brings in all of that tuple's attributes — even ones the query doesn't need — wasting I/O and buffer-pool space.

What is the Decomposition Storage Model (DSM), and what trade-off does it make?
?
The column store: each column's values are stored contiguously across tuples, in separate pages. Trades faster analytical reads (only fetch needed columns) for slower writes (inserting one tuple means writing to as many pages as it has attributes).

Why does the lecture recommend against embedding tuple IDs inside column values to reconstruct rows?
?
It requires maintaining a separate index to map IDs to positions, adding overhead; fixed-length offset arithmetic (same position/offset across all column arrays) is simpler and faster, but requires all values to be fixed-length.

What is PAX (Partition Attributes Across), and why does it matter?
?
A hybrid storage model: horizontally partition a table into row groups, then store data column-by-column (column chunks) within each row group. It matters because ~99% of real "column stores" (Parquet, ORC, Snowflake, Databricks) actually use PAX, not pure DSM.

What are the four required properties of a DBMS-grade compression scheme, per this lecture?
?
Fixed-length output (for offset arithmetic), ability to postpone/avoid decompression when running queries, lossless only (no automatic lossy compression), and an appropriate granularity choice (block, tuple, attribute, or columnar).

What is run-length encoding (RLE), and when does it fail to help?
?
Replaces a run of repeated values with one (value, start-offset, run-length) triplet. It fails (can even enlarge data) when values alternate frequently instead of clustering in sorted runs.

What is bit-packing, and what problem does "patching" (mostly encoding) solve for it?
?
Bit-packing stores only the number of bits a column's values actually need, discarding unused high-order bits. Patching handles rare outliers that don't fit the narrow width by using a sentinel code pointing to a side patch table, instead of widening every value to accommodate the outlier.

Why is bitmap encoding good for low-cardinality columns, and what's its drawback?
?
It maintains one bitmap per distinct value, enabling very fast vectorized bit-shift aggregation (e.g., counting). Its drawback is exploding storage size for high-cardinality columns (e.g., ZIP codes) — mitigated in practice by compressed variants like roaring bitmaps.

What is delta encoding, and how does it compose with RLE?
?
Stores a base value plus the differences between consecutive values, instead of repeating full absolute values. It composes with RLE because repeated deltas (e.g., many consecutive "+1" steps) can then be run-length encoded, multiplying the compression win.

What is dictionary encoding, and why does keeping the dictionary sorted matter?
?
Replaces frequently recurring values (often strings) with small fixed-length integer codes, backed by a two-way dictionary. Keeping the dictionary sorted by original value lets range/prefix predicates be rewritten as code-range comparisons and evaluated as fast integer scans, without decompressing unless the actual values must be returned.

Why is choosing the single best column to sort a table by (for compression) described as NP-hard?
?
Because a sort order that clusters repeated values well for one column can scatter the values of other columns, and there is no efficient way to find the sort order that's simultaneously optimal across every column.

How does InnoDB's per-page "mod log" let it avoid decompressing a page on every write?
?
Blind-overwrite changes (that don't need to read the old value) get appended to the page's mod log without decompressing; the page is only decompressed when the mod log fills up or a read needs to inspect the tuple's actual current contents.

What was the key example illustrating why embedding tuple IDs in columns ("Data Allegro") is a bad idea?
?
Data Allegro hacked a column-store veneer onto Ingres using embedded tuple IDs; Microsoft bought the company for ~$200 million and, within three months, threw the code away to build a real column store (the Parallel Data Warehouse) from scratch.

## Lecture 7 — Database Hash Tables

Why shouldn't a DBMS use `std::unordered_map`/Java `HashMap` for internal structures like the page directory?::Because they're backed by OS memory (`malloc`), not the buffer pool — their contents don't survive a crash and aren't under the DBMS's own memory/eviction control. #flashcards/cmu-db/lecture7

What two properties does a database hash function need, per the lecture, that a cryptographic hash does NOT need to provide?::Speed and a low collision rate — NOT cryptographic security, reversibility, or DoS resistance, since these hashes never leave the DBMS's internals. #flashcards/cmu-db/lecture7

What is the current (as of this lecture) production-default hash function family for data systems, and what preceded it?::xxHash / xxHash3; preceded by MurmurHash (2008). RapidHash is the newest/fastest but had no production adopters yet as of this lecture. #flashcards/cmu-db/lecture7

In linear probe hashing, what happens on insert when the target slot is occupied?::Scan forward one slot at a time (wrapping around) until a free slot is found, then insert there. #flashcards/cmu-db/lecture7

Why does naively clearing a slot on delete break linear probe hashing?::A later lookup for a key that was pushed past the deleted key's slot may stop scanning early at the now-empty slot and wrongly conclude the key doesn't exist. #flashcards/cmu-db/lecture7

What fixes the naive-delete bug in linear probe hashing, and where is it typically tracked?::A ==tombstone== — a marker meaning "logically deleted but keep scanning past this slot" — typically tracked as a bitmap in the page header, not stored inline per slot. #flashcards/cmu-db/lecture7

What is the defining mechanism of cuckoo hashing?::Multiple (2+) independent hash functions give each key multiple candidate slots; on collision, the new key evicts the current occupant, which must then relocate to one of its own alternate candidate slots, possibly chaining further evictions. #flashcards/cmu-db/lecture7

What is cuckoo hashing's worst-case lookup/delete time complexity, and why?::Guaranteed O(1) — a lookup checks at most k fixed candidate slots (k = number of hash functions) and is done, with no scanning required. #flashcards/cmu-db/lecture7

Despite its O(1) worst-case guarantee, why is cuckoo hashing used in "very few systems," per the lecture and independent benchmarks?::Its two-hash-function design causes ~2 effectively-random memory probes (often 2 cache misses) per lookup, versus linear probing's single sequential, cache-friendly scan — making it ~20-30% slower in practice despite the better worst case. #flashcards/cmu-db/lecture7

What happens when a cuckoo hashing insert's eviction chain cycles back to its starting point?::There's no way out except resizing/rehashing the entire table — "no free lunch." #flashcards/cmu-db/lecture7

Static hashing vs. dynamic hashing — what's the core difference?:::Static hashing fixes the number of slots at allocation time (growing requires a full, expensive rebuild); dynamic hashing can grow/shrink incrementally as the key count changes. #flashcards/cmu-db/lecture7

What is chained hashing (the scheme behind Java's `HashMap`)?::A bucket-pointer array where each bucket points to an unbounded chain (linked list / page chain) of entries that hashed to it — collisions only require scanning within that one bucket's chain. #flashcards/cmu-db/lecture7

How does extendible hashing cap chain length, and what structural trick makes resizing cheap?::It caps chains at one bucket by splitting on overflow; a directory of bucket pointers allows multiple directory slots to point at the same physical bucket, so growing the directory (doubling it) is a small, local operation rather than a full rehash. #flashcards/cmu-db/lecture7

In linear hashing, which bucket gets split when a bucket overflows?::Not necessarily the overflowing bucket — a separate ==split pointer== tracks which bucket is next in line to split, independent of where the overflow actually occurred. #flashcards/cmu-db/lecture7

Which real production systems use linear hashing internally, per the lecture?::Postgres (its internal "dynamic hash table"), Berkeley DB, and DynamoDB. #flashcards/cmu-db/lecture7

What is the "German strings" optimization, and which earlier lecture's concept does it directly reuse?::Storing a short inline prefix of a variable-length value alongside its pointer, so a prefix-mismatch can skip following the pointer entirely — reuses the overflow-page pointer idea from Lecture 3. #flashcards/cmu-db/lecture7

Why does the lecture say "we care about constants, not just Big-O" for database hash tables?::Two O(1) hash functions can differ by orders of magnitude in actual per-operation cost (e.g. 1ms vs. 100ms); at database scale (billions of operations), that constant-factor difference compounds into real, economically meaningful cost. #flashcards/cmu-db/lecture7

Who was the guest speaker in Lecture 7's "Database Talk" segment, and what company did they represent?::Karthik Ranganathan, co-founder of YugabyteDB. #flashcards/cmu-db/lecture7

What is YugabyteDB's core architectural approach, per the guest talk?::It reuses Postgres's actual query-processing engine (made stateless) but replaces Postgres's storage engine with its own distributed, replicated, log-structured transactional storage layer. #flashcards/cmu-db/lecture7

Per the YugabyteDB talk, why can a query that's fast on single-node Postgres become "100x worse" after naive distribution, even with identical SQL and row counts?::Fetching the same rows now crosses the network to multiple shards (millisecond-scale per hop) instead of reading them from local disk (microsecond-scale) — the same order-of-magnitude latency gap this course uses for disk-vs-memory, just moved up to network-vs-local-disk. #flashcards/cmu-db/lecture7

# Flashcards — Lecture 8 — B+Trees: The Best Data Structure in the World

TEMP file — written by an isolated agent processing Lecture 8 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture8`

What is the core structural difference between a classic B-tree and a B+Tree?::In a B-tree, values can exist in any node (root/inner/leaf); in a B+Tree, values exist only in leaf nodes. #flashcards/cmu-db/lecture8

Why can a deleted key still appear in a B+Tree's inner nodes after the delete?::Inner-node keys are only guideposts for routing traversal, not proof a value exists — only leaf-node content is authoritative. #flashcards/cmu-db/lecture8

What is the standard balance invariant every non-root B+Tree node must satisfy?::It must stay at least half full; falling below triggers a steal (from a sibling) or a merge. #flashcards/cmu-db/lecture8

What do sibling pointers in a B+Tree's leaf level enable?::A range scan can move sideways across leaves without ever backtracking up to a parent node. #flashcards/cmu-db/lecture8

On a leaf split, which key gets pushed up into the parent as the new discriminator?::The smallest key of the newly created sibling node. #flashcards/cmu-db/lecture8

On a delete that underflows a leaf, what is tried before a merge is attempted?::Stealing (borrowing) a key from one immediate sibling, if that sibling can lend one without itself falling below half full. #flashcards/cmu-db/lecture8

What happens to the tree's height when a merge propagates all the way up and collapses the root?::The root is "pulled down" — its single remaining child becomes the new root, and tree height shrinks by one level. #flashcards/cmu-db/lecture8

Why can't a hash index support range queries or `ORDER BY`?::Hashing scrambles keys into unordered bucket positions, destroying any notion of key order needed for ranges. #flashcards/cmu-db/lecture8

What is a "prefix lookup" on a composite B+Tree index?::A lookup using only the leading column(s) of a multi-column key, which still narrows traversal directly since composite keys are sorted lexicographically by column order. #flashcards/cmu-db/lecture8

What is a "skip scan" (suffix lookup)?::A lookup using only a non-leading column of a composite key; since there's no usable prefix, every leaf must be scanned (though it can be parallelized). #flashcards/cmu-db/lecture8

What does it mean for a table to be "clustered" relative to an index?::The table's physical row storage order matches that index's key order. #flashcards/cmu-db/lecture8

What is the correct way to handle duplicate keys in a B+Tree, per the lecture?::Append a hidden, physically-unique record ID to every key, guaranteeing overall uniqueness without blocking ordinary prefix lookups on the logical key. #flashcards/cmu-db/lecture8

Why is chaining vertical overflow pages under one duplicate key called a mistake?::Because a later split that falls inside the duplicate range forces scanning/redistributing the entire overflow chain, potentially leaving overflow on both resulting halves. #flashcards/cmu-db/lecture8

What is pointer swizzling?::Caching a real in-memory pointer in place of a page number once a child page is pinned, skipping the buffer-pool lookup on later traversals through that path. #flashcards/cmu-db/lecture8

Why does node size trend smaller on very fast (near-memory) storage and larger on slow spinning disks?::Fast storage favors quick per-node latch acquire/release; slow storage favors amortizing an expensive seek over as much data as possible per fetch. #flashcards/cmu-db/lecture8

What is a B-epsilon ("fractal") tree, and why is it rare in practice?::A B+Tree variant with a per-node modification log that buffers writes before propagating them down, borrowing LSM-style deferred writes; it's rare because reconciling buffered log entries at every level during a scan is genuinely hard to implement correctly. #flashcards/cmu-db/lecture8

What does "B" in B+Tree actually stand for, per the lecture?::Boeing — not "balanced" or "binary," the two common guesses; per author Philip Lehman, the original authors worked at Boeing. #flashcards/cmu-db/lecture8

Who invented the B-link tree (the sibling-pointer variant most real systems actually implement), and where?::Philip Lehman and S. Bing Yao, at Carnegie Mellon University, in 1981. #flashcards/cmu-db/lecture8

## Lecture 9 — Vector Indexes, Inverted Indexes, Skip Lists, Bloom Filters

What two operations does a bloom filter's API support, and which operation is explicitly NOT supported?::Insert and lookup. Delete is not supported (without a variant like a counting bloom filter). #flashcards/cmu-db/lecture9

A bloom filter can return a false positive but never a::false negative. #flashcards/cmu-db/lecture9

What data structure lets a bloom filter support deletion, and how?::A counting bloom filter — it replaces each bit with a small counter, decremented on delete instead of being cleared outright. #flashcards/cmu-db/lecture9

What CMU-created filter stores a small fingerprint of the key instead of the raw key, and supports deletion?::The cuckoo filter (created by Dave Andersen and students at CMU). #flashcards/cmu-db/lecture9

What is a "bloom join"?::Probing a bloom filter in front of a hash table before a join probe, so a negative result skips the expensive hash-table probe entirely. #flashcards/cmu-db/lecture9

In a skip list, how is a key's "tower height" (which levels it appears at) decided?::By a coin flip performed at insertion time for that key, independently at each level. #flashcards/cmu-db/lecture9

Skip list insert links the new key ??
bottom-up first (the bottom level, making it immediately findable), then wires upper levels.
Skip list delete, by contrast, unlinks top-down (upper pointers removed first, bottom-level unlink last). #flashcards/cmu-db/lecture9

What decade are skip lists from, and what decade are B+Trees from?::Skip lists: 1990s. B+Trees: 1970s. #flashcards/cmu-db/lecture9

In a trie, what does each level of the tree represent, and what is the lookup time complexity in terms of key length k?::Each level represents one digit/bit of the key; lookup is O(k), independent of the number of keys stored. #flashcards/cmu-db/lecture9

What is a radix tree, and what new risk does its vertical compression introduce?::A radix tree is a vertically (and horizontally) compressed trie; compression means reaching a leaf is only a "maybe" match — it can produce a false positive, requiring a follow-up check against the real record. #flashcards/cmu-db/lecture9

What does "99% of the time" mean according to the lecture, when systems say they use a "trie"?::They are actually using a radix tree (the compressed form), not an uncompressed trie. #flashcards/cmu-db/lecture9

What is a posting list in an inverted index?::The list of record IDs (plus often frequency/metadata) of all rows whose column contains a given indexed term. #flashcards/cmu-db/lecture9

Why can't a B+Tree answer a full-text "contains this word" query efficiently?::Because a B+Tree's key must be the entire column value, not individual words within it — it can't pick apart terms, forcing a sequential scan. #flashcards/cmu-db/lecture9

What data structure does Lucene use for its term dictionary, and why is it immutable?::A Finite State Transducer (FST) — immutable because edge weights encode cumulative offsets into a sorted term dictionary; inserting a term would require recomputing all downstream weights. #flashcards/cmu-db/lecture9

What does PostgreSQL's GIN (Generalized Inverted Index) use as its term dictionary, and what happens to a posting list once it grows large?::GIN uses a B+Tree as the term dictionary; a posting list starts as a flat array but converts into its own B+Tree once it exceeds a size threshold. #flashcards/cmu-db/lecture9

What is the key difference between TF and BM25 ranking?::TF ranks by raw term frequency relative to corpus frequency; BM25 additionally decays a term's weight as its repetition within one document increases, preventing keyword-stuffed documents from always ranking highest. #flashcards/cmu-db/lecture9

What is an "embedding" in the context of vector indexes?::A fixed-length array of floating-point numbers produced by a transformer/embedding model, representing a value's learned semantic meaning. #flashcards/cmu-db/lecture9

Name the two main vector-index data-structure families covered in the lecture.::IVF (Inverted File Index, K-means-cluster-based) and HNSW (Hierarchical Navigable Small World, graph-based). #flashcards/cmu-db/lecture9

What structural idea does HNSW's layered graph borrow directly from skip lists?::Coin-flip-based promotion of a subset of nodes to sparser upper layers, so most traversal happens cheaply at the top before narrowing down at the bottom (densest) layer. #flashcards/cmu-db/lecture9

What is the maintenance problem IVF faces as new data is inserted, and how is it typically handled?::Cluster centroids drift away from the true data distribution, degrading recall; handled by building new partitions for new data and periodically merging/retraining, similar to Lucene's FST merge strategy. #flashcards/cmu-db/lecture9

What does a "covering index" / "index-only scan" avoid, and how is it built?::It avoids ever following a pointer back to the base tuple, because all needed columns (key plus INCLUDE columns) are already stored in the index's leaf nodes. #flashcards/cmu-db/lecture9

What is a partial index, and name one real-world use case for it.::An index built only over rows matching a WHERE-style predicate in CREATE INDEX; common use case is a separate index per time period (e.g., one per month) for time-partitioned event data. #flashcards/cmu-db/lecture9

#flashcards/cmu-db/lecture10

What is the fundamental difference between a latch and a lock in a DBMS?
?
A latch protects *physical* correctness (internal data-structure soundness, e.g. pointers) and is held for microseconds/nanoseconds; a lock protects *logical*/transactional correctness and is held for a transaction's duration.

How many modes does a latch have, and what are they?
?
Two: read mode (multiple concurrent holders allowed, no mutation) and write mode (exactly one holder, full mutation allowed, no other reader/writer).

Who detects and resolves latch deadlocks, versus lock deadlocks?
?
Latch deadlocks have no centralized detector — avoided purely through implementer coding discipline. Lock deadlocks are detected and broken by the DBMS itself (e.g., by aborting one of the deadlocked transactions).

What CPU primitive underlies every latch implementation described in the lecture?
?
Compare-and-swap (CAS) / test-and-set — an atomic instruction that checks a memory value and, only if it matches an expected value, updates it, all indivisibly.

What is a test-and-set spinlock, and what are its two main weaknesses?
?
A latch backed by a single atomic flag; a thread loops calling test-and-set until it succeeds. Weaknesses: wastes CPU cycles under contention (OS can't tell spinning from useful work), and performs badly on NUMA machines (spinning on remote-socket memory crosses the slower inter-socket interconnect).

What is a futex, and why does the lecture still consider it worse than a hand-rolled spinlock for DBMS latches?
?
A futex ("fast user-space mutex") is a two-level mutex: a user-space spin fast path, falling back to an OS-managed sleep/wake queue on contention. It's worse because the fallback still makes a syscall and touches the OS's own separately-latched kernel data structures — more expensive than staying entirely in user space.

What are the four design goals for a DBMS's own latch implementation?
?
(1) small memory footprint, (2) fast uncontended acquisition path, (3) fully decentralized management (no central coordinator/table), (4) avoid operating-system calls at all costs.

What does it mean for a B+Tree node to be "safe" during an insert, under latch crabbing?
?
The node currently has at least one free slot, so even if a key bubbles up from a split below it, the node itself cannot be forced to split.

What does it mean for a B+Tree node to be "safe" during a delete, under latch crabbing?
?
The node is currently more than half full, so even if a key is removed from below it, the node itself cannot underflow into needing a merge.

What is latch crabbing (latch coupling), in one sentence?
?
A protocol where a thread holds the latch on its current node plus the next node it descends into, releasing ancestor latches as soon as the node it just reached is proven "safe" for the operation.

Why is latch crabbing called "crabbing"?
?
Because the thread moves down the tree one latch-hop at a time, like a crab's one-leg-after-another sideways gait, rather than holding the entire root-to-leaf path at once.

What is the Bayer-Schlonik (optimistic) latch-crabbing variant?
?
Descend taking only read latches down to one level above the target leaf, then attempt a write latch only on the leaf; if a split/merge turns out to be needed after all, release everything and restart from the root using the pessimistic (write-latch-all-the-way) protocol.

Why can simple point-operation latch crabbing on a B+Tree never deadlock, while leaf-level range scans can?
?
Point operations only ever move strictly downward (root to leaf), so no cyclic wait is possible. Range scans can move sideways via sibling pointers in either direction, so two threads approaching from opposite directions can each hold what the other needs.

What is the "no-wait" (kill-yourself) policy for latch contention, and why is it chosen over waiting or killing the other thread?
?
On failing to acquire a needed latch, a thread releases everything it holds, undoes its tracked changes (its write set), and restarts from the root — rather than waiting indefinitely (risking starvation, no deadlock detector) or killing the holder (impossible: no centralized holder-tracking, and no safe way to unwind a killed thread's partial changes).

What is a thread's "write set" in the latch-crabbing protocol, and why is it needed?
?
A thread-local record of every leaf-level insert/delete made while holding a write latch; needed so the thread can undo its own changes if it must self-abort and retry under the no-wait policy.

Why does hash table latching never risk deadlock for simple lookups/inserts, regardless of latch granularity?
?
Every thread always scans in the same direction from its hashed starting slot, so no thread ever needs something held by a thread "behind" it in the scan order.

What is Optimistic Lock Coupling (OLC), and how does it differ from the reader-writer latches this lecture builds crabbing on?
?
OLC gives each node a version counter instead of a lock; readers read unsynchronized and re-check the version afterward, retrying if it changed — avoiding reader-side latch overhead entirely, unlike reader-writer latches which readers must still acquire.

# Flashcards — Lecture 11 — Sorting & Aggregation Algorithms ✸ MotherDuck Database Talk

TEMP file — written by an isolated agent processing Lecture 11 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture11`

What is a "run" in the context of external sorting?::A sorted (or to-be-sorted) chunk of key-value pairs produced during one pass of an external sorting algorithm. #flashcards/cmu-db/lecture11

Why does a merge pass in external sort never need to re-read a page it has already consumed from one of the input runs?::Each input run is already sorted, so once a page's contents are consumed nothing later in that run can be smaller — there is nothing to go back for. #flashcards/cmu-db/lecture11

What is the formula for the total number of passes in two-way external merge sort over N pages?::1 + ceil(log2(N)) — one pass to initially sort runs, plus log2(N) passes to repeatedly double run size via merging. #flashcards/cmu-db/lecture11

What does every pass of external merge sort cost in total I/O, regardless of pass number?::2N I/Os — reading all N pages once and writing all N pages once. #flashcards/cmu-db/lecture11

What is the difference between early and late materialization when building sorted runs?::Early materialization carries the full tuple in the run (typical for row stores); late materialization carries only a record ID/pointer, fetching the tuple later (typical for column stores). #flashcards/cmu-db/lecture11

When is Top-N heap sort the right choice instead of a general external sort?::When the query has an ORDER BY with a LIMIT, bounding the output size, so a small priority queue and a single O(n) scan suffice. #flashcards/cmu-db/lecture11

Why can scanning an existing B+Tree index substitute for sorting only when the table is clustered on that index?::Because an unclustered index would require chasing record IDs scattered across arbitrary table pages to fetch tuples in order — pure random I/O that defeats the point of avoiding a sort. #flashcards/cmu-db/lecture11

How does sorting-based aggregation compute a running total like AVG while scanning sorted data?::Track the previous key seen; while the key matches, update a running sum/count; the moment the key changes, flush the completed aggregate (sum/count) and start a fresh accumulator, since sorted order guarantees the old key will never reappear. #flashcards/cmu-db/lecture11

What are the two phases of external hashing aggregation?::Phase 1: scan once, hash each key with h1 to assign it to one of B-1 partitions. Phase 2: bring in each partition one at a time, build an in-memory hash table with a second hash function h2, compute the aggregate, flush, and clear before moving to the next partition. #flashcards/cmu-db/lecture11

Why must external hashing aggregation use a different hash function for partitioning versus the in-partition hash table?::Reusing the same function would just preserve the first function's exact collision groupings instead of spreading keys further apart within a partition. #flashcards/cmu-db/lecture11

Why can each partition in external hashing aggregation be processed in complete isolation during phase 2?::A hash function is deterministic, so a given key always maps to the same partition — guaranteeing no key can be split across two partitions or appear again after its partition is finished. #flashcards/cmu-db/lecture11

Per the lecture, when does sorting-based aggregation beat hashing-based aggregation on modern hardware?::When a sort is already mandatory elsewhere in the same query plan (e.g., an explicit ORDER BY) — piggybacking aggregation onto that existing sort is nearly free, cheaper than building a separate hash table. #flashcards/cmu-db/lecture11

What is "suffix truncation" as a sort-comparison optimization?::Precomputing a short fixed-length prefix of a variable-length key (e.g., a varchar) so most comparisons can be resolved by comparing prefixes, falling back to the full comparison only when prefixes tie. #flashcards/cmu-db/lecture11

What is "code specialization" in the context of sort comparator performance?::Generating or inlining type-specific comparison code ahead of time (via JIT compilation or compile-time code duplication) instead of making an indirect function-pointer call with runtime type dispatch on every comparison. #flashcards/cmu-db/lecture11

What is a "spooling index," per the lecture's SQL Server example?::A temporary B+Tree built over data that was sorted first specifically to serve one query, then discarded immediately after the query finishes. #flashcards/cmu-db/lecture11

What is MotherDuck's core architectural bet, as explained by Boaz Leskes?::That most real queries touch far less data than is stored, and that modern single-machine hardware is powerful enough that a single-node DuckDB instance, scaled up rather than out, can replace a distributed cluster for most workloads — avoiding distributed systems' network/coordination overhead entirely. #flashcards/cmu-db/lecture11

What is "dual execution" in MotherDuck's architecture?::Splitting one query between a local DuckDB client and a cloud-resident DuckDB instance, deciding per-operator which part runs locally (no network cost) versus which must run against cloud data. #flashcards/cmu-db/lecture11

What is a MotherDuck "duckling"?::A lightweight, fully isolated DuckDB instance spun up on demand for a single concurrent end user and torn down the moment that user stops using it, outsourcing multi-tenant resource management to the container orchestration layer. #flashcards/cmu-db/lecture11

# Flashcards — Lecture 12 — Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms

TEMP file — written by an isolated agent processing Lecture 12 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture12`

What cost does this lecture's join algorithm comparison count, and what is explicitly ignored?::Disk I/O (reads and spill writes) only; computation cost (hash/sort comparisons), network cost, and output-production cost are all explicitly ignored. #flashcards/cmu-db/lecture12

What is the I/O cost formula for a naive nested loop join?::M + (m × N) — scan the outer table's M pages once, then rescan all N pages of the inner table for every one of the outer table's m tuples. #flashcards/cmu-db/lecture12

Why is block nested loop join "not asymptotically better" than naive nested loop join, yet much faster in practice?::It rescans the inner table once per block of outer-table pages instead of once per outer-table tuple — same big-O shape, far fewer actual rescans ("constants matter in database world"). #flashcards/cmu-db/lecture12

Which table should always be placed as the outer table in a join, and measured by what?::The smaller table, measured by number of pages (not tuples), since page fetches are the dominant cost. #flashcards/cmu-db/lecture12

What does an index nested loop join do differently from a block nested loop join?::For each outer-table tuple, it probes an existing index on the inner table's join key directly, instead of rescanning/batching pages of the inner table. #flashcards/cmu-db/lecture12

What are the two phases of a sort-merge join?::A sort phase (sort both tables on the join key, via external merge sort if needed) and a merge phase (walk two cursors comparing keys and emitting matches). #flashcards/cmu-db/lecture12

In a sort-merge join's merge phase, when must the inner table's cursor backtrack?::When a repeated outer-table key needs to re-match a run of duplicate values on the inner table that the cursor already advanced past. #flashcards/cmu-db/lecture12

Why does sort-merge join never need backtracking when the inner table's join key is unique (e.g., a primary key)?::There can be at most one matching inner tuple per key, so there's no run of duplicates to ever re-scan. #flashcards/cmu-db/lecture12

What are the two phases of a basic hash join?::A build phase (scan the outer/build table into a hash table) and a probe phase (scan the inner/probe table, hashing each key to look up candidate matches). #flashcards/cmu-db/lecture12

Why must a hash join still compare keys directly after a hash-table lookup finds a candidate slot?::Hash functions aren't guaranteed collision-free, so a matching hash value doesn't guarantee the underlying keys are actually equal. #flashcards/cmu-db/lecture12

What is a Bloom join ("sideways information passing"), and when does it help most?::Passing a Bloom filter built during the hash join's build phase to the probe side so it can cheaply discard non-matching tuples before the real hash-table probe; helps most when the join is highly selective. #flashcards/cmu-db/lecture12

What guarantees a Grace (partitioned) hash join never misses a true match across partitions?::Both tables are partitioned using the same deterministic hash function and the same modulus, so equal join keys always land in the same partition number on both sides. #flashcards/cmu-db/lecture12

What happens when a single partition in a Grace hash join still doesn't fit in memory?::It gets recursively partitioned with a new hash function; this provides no benefit in the degenerate case where every key in that partition is identical. #flashcards/cmu-db/lecture12

What does a hybrid hash join do differently from a plain Grace hash join?::It keeps one unusually hot but memory-fittable partition's hash table resident in memory the whole time, skipping that partition's disk write-and-reread, while other partitions still spill to disk normally. #flashcards/cmu-db/lecture12

What is this lecture's overall default decision rule among the three join algorithm families?::Hash join by default; sort-merge join if the data is already sorted on the join key or an ORDER BY needs that sortedness anyway; index nested loop join if a usable index already exists — "there isn't anything else." #flashcards/cmu-db/lecture12

Why did MySQL not implement hash joins until 2019, per the lecture?::MySQL historically focused on OLTP workloads, where joins matter less than in OLAP systems, so it deprioritized hash join (and still lacks sort-merge join). #flashcards/cmu-db/lecture12

What is the "Grace" in Grace hash join named after?::A 1980s Japanese database-machine research project (specialized hardware for running database workloads) that introduced this partitioned hash-join approach. #flashcards/cmu-db/lecture12

Why does query optimization usually fall back to hash join rather than carefully picking among algorithms via cost estimates?::Because cardinality/selectivity estimates are "always going to be really bad," especially after multiple joins have already distorted intermediate result sizes, so hash join's relative robustness makes it the safer default. #flashcards/cmu-db/lecture12

# Flashcards — Lecture 13 — Query Execution Part 1

TEMP file — written by an isolated agent processing Lecture 13 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture13`

What is a pipeline breaker?::An operator that cannot emit any output until it has consumed all of its input (e.g., a hash join's build side, or a sort). #flashcards/cmu-db/lecture13

In the iterator (Volcano) model, what does an operator's next() call return?::Exactly one tuple per call, or a null/end-of-file sentinel once exhausted. #flashcards/cmu-db/lecture13

What problem does operator fusion solve in the materialization model?::It avoids passing along far more data between operators than is actually needed, by pushing upper-level logic (like filters or LIMIT) down into lower operators. #flashcards/cmu-db/lecture13

What does the vectorized (batch) processing model pass between operators per call?::A fixed-size batch of tuples (e.g., 1024), a middle ground between one tuple and the whole table. #flashcards/cmu-db/lecture13

What is the core difference between pull-based and push-based query execution?::Pull-based starts at the root and recursively calls next() down to the leaves; push-based starts at the leaves and a scheduler pushes results upward based on pipeline dependencies. #flashcards/cmu-db/lecture13

Are "processing model" (iterator/materialization/vectorized) and "processing direction" (pull/push) the same design decision?::No — they are independent axes; a system can combine any processing model with either direction. #flashcards/cmu-db/lecture13

What is a zone map (small materialized aggregate)?::Precomputed per-block statistics (min, max, null count, etc.) used to skip reading a block that provably cannot satisfy a predicate. #flashcards/cmu-db/lecture13

What is a multi-index (bitmap) scan?::Probing several indexes independently, then intersecting (AND) or unioning (OR) the resulting record-ID sets before fetching the matching rows. #flashcards/cmu-db/lecture13

What causes the Halloween problem?::An UPDATE changes a column the active scan is ordered by, physically relocating a row to a position the scan hasn't reached yet, causing the scan to revisit and re-modify the same logical row. #flashcards/cmu-db/lecture13

Why is the Halloween problem named after Halloween?::IBM researchers discovered it while building System R on 31 October 1976 and joked about leaving it for Monday. #flashcards/cmu-db/lecture13

What is a prepared statement's main trade-off, per the lecture?::It caches a query plan to skip re-optimization on repeated calls, but that cached plan may not be optimal for atypical parameter values on later calls. #flashcards/cmu-db/lecture13

What did the lecture's live demo show about Postgres JIT compilation vs. DuckDB on the same query?::Postgres JIT cut the time from ~4s to ~2.7s by compiling the WHERE clause; DuckDB (vectorized, push-based, columnar, no JIT) finished in under 1 second, because architecture-level choices dominated the compilation optimization. #flashcards/cmu-db/lecture13

What two things does constant folding and common subexpression elimination optimize in expression trees?::Constant folding evaluates a function on constant inputs once instead of per tuple; common subexpression elimination computes an identical recurring subtree's result once instead of redundantly. #flashcards/cmu-db/lecture13

# Flashcards — Lecture 14 — Parallel Query Engine Architectures ✸ SpiralDB Database Talk

TEMP file — written by an isolated agent processing Lecture 14 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture14`

In the process-per-worker model, what role does Postgres's postmaster play, and why did pre-1990s systems favor this model over threads?::The postmaster is the front-end dispatcher that forks a worker process per connection; process-per-worker was favored because fork/wait/join were standardized across Unix variants while POSIX threading wasn't yet. #flashcards/cmu-db/lecture14

What is the main fault-isolation trade-off between thread-per-worker and process-per-worker?::A crashing thread takes down the entire shared process, whereas a crashed worker process can simply be replaced by forking a new one. #flashcards/cmu-db/lecture14

How does an embedded database system (e.g., SQLite) get its workers?::It has no workers of its own — whatever thread in the host application calls into the library becomes the worker for that call. #flashcards/cmu-db/lecture14

Why does the lecture argue the DBMS, not the OS, should schedule query workers?::The DBMS alone knows what each query/task needs, where its data lives, and current system load — information the OS scheduler structurally lacks. #flashcards/cmu-db/lecture14

What is the difference between inter-query and intra-query parallelism?::Inter-query parallelism runs different, independent queries on different workers; intra-query parallelism splits one query's own plan across multiple workers. #flashcards/cmu-db/lecture14

What is intra-operator ("horizontal") parallelism?::Running independent instances of the same operator in parallel, each over a disjoint partition of the data — the most common form of parallel execution. #flashcards/cmu-db/lecture14

What is inter-operator ("vertical") parallelism, and where is it most useful?::Different operators in the same plan run concurrently, pipelining tuples between them as produced; most useful in streaming systems with unbounded, continuous input. #flashcards/cmu-db/lecture14

What is the exchange operator, and does it appear in relational algebra?::An implementation-only construct that coordinates parallel workers (gather, distribute, repartition); it has no counterpart in relational algebra at all. #flashcards/cmu-db/lecture14

What does a "gather" exchange operator do, and why does it typically block?::It combines results from N parallel workers into one output stream, usually acting as a barrier so a downstream step doesn't start before every upstream worker has finished, avoiding false negatives. #flashcards/cmu-db/lecture14

What is the difference between "distribute" and "repartition" exchange operators, and why might repartition deliberately reduce parallelism mid-query?::Distribute fans one stream out to many; repartition takes N streams to M streams (N need not equal M) — reducing M saves coordination cost once data volume has shrunk enough that more workers would add overhead without adding speed. #flashcards/cmu-db/lecture14

What's the key risk of RAID 0 (striping) versus its benefit?::Pages are spread round-robin across disks for fully parallel I/O, but losing any one disk loses whatever fraction of data lived on it. #flashcards/cmu-db/lecture14

Why do writes slow down under RAID 1 (mirroring) while reads do not suffer equally?::A write isn't acknowledged until fsync'd to every mirror (serializing on the slowest), while a read only needs one mirror to respond, so reads parallelize freely. #flashcards/cmu-db/lecture14

What three factors trade off against each other in storage redundancy design, per the lecture?::Performance, durability, and storage capacity — improving one typically costs at least one of the others. #flashcards/cmu-db/lecture14

What does Will Manning (SpiralDB) claim about streaming query output from object storage versus pre-materializing to Parquet on local disk, and what SpiralDB/Vortex context does it sit in?::A dynamic query can deliver more bytes/tokens per second into a GPU directly from object storage than from pre-materialized local Parquet, because network bandwidth can now exceed PCIe bus bandwidth; SpiralDB is an object-store-native multimodal column store built on Vortex, an open columnar file format meant to replace Parquet for GPU-throughput workloads. #flashcards/cmu-db/lecture14

What is Will Manning's core thesis about why database architectures keep changing?::"There are no new ideas under the sun" in databases — it's the underlying hardware (cores, bandwidth hierarchies, GPUs) that shifts, pushing designs toward different trade-offs, not genuinely new concepts. #flashcards/cmu-db/lecture14

# Flashcards — Lecture 15 — Database Query Optimizers Part 1

TEMP file — written by an isolated agent processing Lecture 15 in parallel with other lectures. Append this section into the course's consolidated `CMU Intro to Database Systems - Flashcards.md` deck later; do not treat this file itself as the final deck.

Tags: `#flashcards/cmu-db/lecture15`

What is the difference between a logical plan and a physical plan?::A logical plan states what a query wants (e.g., join A and B) without specifying how; a physical plan commits to concrete operators (e.g., hash join, index scan). #flashcards/cmu-db/lecture15

What does a binder do, and what error can it throw?::It resolves string table/column/function names in the AST to internal catalog object IDs; it throws an error if a referenced table or column doesn't exist. #flashcards/cmu-db/lecture15

Why don't rule-based transformations like predicate pushdown need a cost model?::They're guaranteed correct and non-harmful by relational algebra equivalence alone — no data-dependent measurement is required. #flashcards/cmu-db/lecture15

What is the single rule Pavlo calls the most important thing to remember from the whole course?::Never do a cross join / Cartesian product unless the query explicitly asks for one. #flashcards/cmu-db/lecture15

Is the selection (filter) operator commutative with every other relational operator?::Yes, except with outer joins, because NULL semantics break the equivalence. #flashcards/cmu-db/lecture15

Why is finding the optimal join order described as NP-hard?::The number of possible join orderings grows combinatorially with the number of tables in the query. #flashcards/cmu-db/lecture15

What is a "magic constant" in a heuristic/rule-based optimizer, and why is it a weakness?::A hard-coded, data-independent assumption (e.g., "index scan is always N times faster than a sequential scan") that ignores actual data distribution, hardware, and load — it degrades badly once queries have more than ~2 joins. #flashcards/cmu-db/lecture15

What did 1980s Oracle's "semantic optimizer" actually do, and why was that not real optimization?::It chose join order purely by the order tables appeared in the SQL FROM clause, with no cost reasoning at all. #flashcards/cmu-db/lecture15

Why does SQL Server stop its cost-based search after a fixed count of transformation rules applied, rather than after a fixed wall-clock time?::Counting rule applications instead of time guarantees the same query always produces the same plan, regardless of how loaded the machine is during planning. #flashcards/cmu-db/lecture15

What does "SARGable" mean?::"Search-argument-able" — a predicate's shape matches what an available index can serve directly, making it eligible for an index-based access path. #flashcards/cmu-db/lecture15

Does a predicate being SARGable guarantee the optimizer will actually use the matching index?::No — SARGability only establishes eligibility; the cost model still makes the final call and can correctly choose a different physical plan instead. #flashcards/cmu-db/lecture15

Why did Postgres fail to use an available index for `ORDER BY value + 0 LIMIT 20` even though it used the same index for `ORDER BY value LIMIT 20`?::Postgres's planner does literal structural matching on the indexed expression and never simplifies `value + 0` down to `value`, so it never considers the index eligible — a rule-based gap, not a statistics gap. #flashcards/cmu-db/lecture15

What is the difference between bottom-up (forward chaining) and top-down (backward chaining) query plan search?::Bottom-up builds a plan upward from the leaves (base-table scans) toward the final result; top-down starts from the desired final result and searches downward toward the leaves. #flashcards/cmu-db/lecture15

Which real systems use bottom-up search, and which use top-down, per the lecture?::Bottom-up: System R, DB2, MySQL, DuckDB, Postgres. Top-down: Volcano, Cascades, SQL Server. #flashcards/cmu-db/lecture15

What is a left-deep join tree, and who restricted search to it first?::A join tree where every join attaches one more base table to the output of the prior join, never joining two intermediate results together; IBM's System R (1970s) restricted its search to left-deep trees only, for hardware tractability. #flashcards/cmu-db/lecture15

How does System R's bottom-up dynamic-programming algorithm prune the search space at each level?::At each level, it keeps only the single cheapest plan found so far for each distinct relation (or combination of relations), discarding all costlier alternatives immediately. #flashcards/cmu-db/lecture15

What real-world mechanism does PostgreSQL switch to above its join-count threshold (default 12 relations), instead of exhaustive dynamic programming?::The Genetic Query Optimizer (GEQO) — it encodes candidate join orders as chromosomes and evolves a population using the normal cost model as a fitness function, trading guaranteed optimality for tractable planning time. #flashcards/cmu-db/lecture15

Why is a query hint a double-edged sword, per the lecture?::It can fix a provably bad optimizer decision today, but it locks in an assumption about the data's distribution that doesn't adapt — if the data shifts later, the hint can silently become wrong with no automatic signal. #flashcards/cmu-db/lecture15

#flashcards/cmu-db/lecture16

What two optimizer components does Lecture 16 cover, beyond Lecture 15's transformation rules?::The search algorithm (bottom-up vs. top-down) and the cost model (cardinality estimation).

Bottom-up search is used by which systems?:::System R, DB2, Postgres, MySQL, DuckDB.

Top-down search is used by which systems?:::Volcano, Cascades, SQL Server.

In System R's level-by-level dynamic programming, what survives from one level to the next?::Only the single cheapest plan found so far for each distinct set of already-joined relations; everything else is discarded.

What is the Postgres `geqo_threshold`, and what happens once a query crosses it?::Once a query joins 13 or more tables, Postgres abandons dynamic programming and falls back to a genetic algorithm.

What does top-down (Cascades-style) search use to avoid recomputing the same sub-problem across different branches?::A memo table caching already-costed sub-plans.

What is an ==enforcer node== in a Cascades-style optimizer?
?
A marker requiring a candidate sub-plan to already satisfy a required physical property (e.g. sort order) before it's considered, letting the search skip candidates that can't satisfy it.

What is the difference between physical cost and logical cost?::Physical cost is concrete resource consumption (disk I/Os, network, CPU, memory); logical cost is the estimated output tuple count of an operator, independent of which physical algorithm implements it.

What is the ==uniformity assumption== in cardinality estimation?
?
Every value within a histogram bucket is assumed to occur with equal frequency.

What is the ==independence assumption== in cardinality estimation?
?
Multiple predicates' selectivities are assumed uncorrelated, so they're multiplied together to estimate a combined selectivity.

What is the ==containment principle==, and why is it needed?
?
It assumes every join-key value on one side has a matching value on the other side; without it, the join-size formula has no way to estimate unmatched keys.

What is the join-cardinality formula given in the lecture?::N_R × N_S / max(V(A,R), V(A,S)) — the Cartesian-product size divided by the larger side's distinct-value count for the join key.

Why does the Honda/Accord example (make=Honda AND model=Accord) produce an order-of-magnitude underestimate under the independence assumption?::Because model almost fully determines make, so the true joint selectivity is close to the rarer predicate's selectivity alone, not the product of both — multiplying double-counts the determination as if it were two independent facts.

How did SQL Server outperform the other four systems in the 2015 JOB benchmark, per the lecture?::It uses sampling against real data rather than relying purely on histogram-based estimation, sidestepping the uniformity/independence assumptions.

What empirical pattern did the 2015 German JOB benchmark find across Postgres, Oracle, SQL Server, MySQL, and an early HyPer-lineage system as join count increased?::All five systems systematically underestimated cardinality more and more as join count increased — not random scatter, but a consistent directional bias.

Why does cardinality-estimation error compound multiplicatively rather than additively across a chain of joins?::Each join's output-size estimate is computed as a product of upstream estimates/selectivities, not a sum, so a small systematic underestimate at each step multiplies with the next step's, shrinking the compounded estimate far faster than simple addition would.

What downstream physical-plan mistake can an underestimated join cardinality cause?::The optimizer may choose a nested-loop join (good only when data fits comfortably in memory) over a hash join, when the true, larger data volume would have been better served by the hash join.

What is adaptive query processing (AQP)?::Embedding runtime checks into a query plan that detect when actual data diverges from the estimate and switch physical operator strategy (or trigger full re-optimization) mid-execution.

Why are equi-depth histograms generally better than equi-width histograms for skewed data?::Equi-depth buckets hold roughly equal total counts (narrower buckets where values are dense, wider where sparse), so sparse/rare values aren't drowned out the way fixed-width buckets can drown them.

What do N-biased histograms do differently from equi-width/equi-depth histograms?::They track exact counts for the N most frequent ("heavy hitter") values individually, lumping everything else into one approximate catch-all bucket.

## Lecture 17 — Concurrency Control Theory

What are the four ACID properties, and which one does this lecture focus on for the rest of the class?::Atomicity, Consistency, Isolation, Durability — the lecture focuses on Isolation, because it's the one property that genuinely requires a nontrivial algorithm (a protocol) to enforce under concurrency. #flashcards/cmu-db/lecture17

What does "isolation" actually guarantee a transaction, per the lecture's own framing?::A transaction executes as if it were the only transaction running on the database at that time, even though the system is actually interleaving many transactions' operations. #flashcards/cmu-db/lecture17

Pessimistic vs. optimistic concurrency control — what's the core philosophical difference?::Pessimistic assumes conflicts will happen and proactively blocks operations to prevent them; optimistic assumes conflicts are rare, lets transactions run freely, and checks/fixes things only at commit time. #flashcards/cmu-db/lecture17

What makes an interleaved (non-serial) schedule "correct," per the lecture's definition of serializable?::It is equivalent to ==some serial schedule== of the same transactions — i.e., it leaves the database in the same final state as some one-transaction-at-a-time ordering, even though arrival order doesn't have to be preserved. #flashcards/cmu-db/lecture17

When do two operations from different transactions "conflict," per the lecture's formal definition?::They touch the same object, and at least one of them is a write. (Read-read pairs never conflict.) #flashcards/cmu-db/lecture17

Dirty read vs. unrepeatable read vs. lost update — match each to its conflict type.:::Dirty read = write-read conflict (reading another transaction's uncommitted write, which may later roll back); unrepeatable read = read-write conflict (re-reading the same object gives a different value within one transaction); lost update = write-write conflict (one transaction's write silently overwrites another's, losing data). #flashcards/cmu-db/lecture17

What is conflict serializability, and why is it "the practical, universally-implemented standard"?::A schedule is conflict serializable if it is conflict equivalent to some serial schedule — same conflicting operations occur in the same relative order as in that serial schedule. It's practical because, unlike view serializability, it can be checked mechanically from the read/write pattern alone, with no knowledge of application intent. #flashcards/cmu-db/lecture17

Describe the precedence (dependency) graph algorithm for testing conflict serializability.::Build one node per transaction; draw a directed edge Ti → Tj whenever an operation in Ti conflicts with, and occurs earlier than, an operation in Tj. ==No cycle== in the graph means the schedule is conflict serializable (recoverable via topological sort); a cycle means it is not. #flashcards/cmu-db/lecture17

Why is view serializability strictly broader than conflict serializability, yet never actually implemented by real systems?::It's broader because some schedules with a conflict-graph cycle are still semantically fine if you know what the application actually intends (e.g., only the final write to an object matters, not every intermediate conflicting read/write). It's unimplementable because checking it requires understanding application intent — either statically analyzing application code or asking a human — which no mechanical system can do. #flashcards/cmu-db/lecture17

How do the three sets — serial schedules, conflict serializable schedules, and view serializable schedules — nest inside each other?::Serial schedules ⊂ conflict serializable schedules ⊂ view serializable schedules ⊂ the full universe of all possible schedules (most of which are incorrect). #flashcards/cmu-db/lecture17

What is shadow paging, and what is its fundamental performance/recovery tradeoff versus write-ahead logging?::Shadow paging makes copies of pages a transaction touches and atomically flips a pointer to the new copies on commit (discarding copies on abort/crash). It gives very fast crash recovery but slow normal-case runtime (must copy pages before mutating); write-ahead logging is the opposite — slower recovery but fast normal-case runtime — which is why WAL dominates in production. #flashcards/cmu-db/lecture17

What does "write-ahead" in write-ahead logging specifically guarantee, and why does that guarantee make crash recovery correct?::The log record describing a page's modification must reach disk before the modified (dirty) page itself is flushed to disk. This ordering means the system can always replay/undo from the log to reconstruct a consistent state after a crash, since the log is never missing a change that already hit disk. #flashcards/cmu-db/lecture17

In the lecture's bank-transfer "bad interleaving" example, why did $6 of interest silently disappear?::T1 took $100 out of account A but stalled before adding it to B; T2 ran its 6%-interest calculation on both accounts while A was short by $100, computing interest on the wrong (temporarily reduced) base before T1 finished restoring B — a read-write conflict anomaly. #flashcards/cmu-db/lecture17

What real-world pattern does an "escrow transaction" use to let a database handle a fixed, highly-contended shared resource (e.g., concert tickets) under extreme write concurrency?::Pre-partition the shared resource pool across regions/shards (e.g., 50 seats to the East Coast, 50 to the West Coast) up front, so each partition can sell independently without needing cross-region coordination until that partition is exhausted. #flashcards/cmu-db/lecture17

What historical industry reversal does the lecture's NoSQL-to-Spanner retrospective describe?::2010s NoSQL systems (MongoDB, Cassandra) explicitly rejected transactions as not worth the engineering cost; the industry later reversed this once it became clear application developers couldn't safely reason about inconsistent state themselves — exemplified by Google's own Spanner (2012) quietly re-adding full ACID transactions after Bigtable (2006) had driven the "transactions are a bad idea" era. #flashcards/cmu-db/lecture17

#flashcards/cmu-db/lecture18

Why can't real DBMSs verify serializability the way Lecture 17 did (dependency graph on a known schedule)?::Because SQL transactions submit queries one at a time with no advance knowledge of what they'll ask for next — the full read/write set isn't known up front, so correctness must be enforced dynamically via locks rather than by checking a static graph.

What is the key difference between a latch and a lock?::Latches protect the physical/in-memory correctness of a data structure for a short critical section and release immediately; locks protect logical database objects (tables, tuples) and are held for the entire lifetime of a transaction.

What are the two phases of basic Two-Phase Locking (2PL), and what triggers the transition between them?::Growing phase (acquire any locks, any mode, any number of times) and shrinking phase (release only). The shrinking phase begins automatically the instant the transaction releases its *first* lock.

Who is credited with developing Two-Phase Locking, and in what decade?::Jim Gray, in the 1970s (formalized by Eswaran, Gray, Lorie & Traiger, 1976).

What correctness guarantee does basic 2PL provide, and what problem does it NOT solve?::It guarantees conflict-serializability (acyclic precedence graph), but it does not prevent cascading aborts.

What is a cascading abort, and why does basic 2PL permit it?::If a transaction releases a lock mid-execution on data it modified, another transaction can read that uncommitted write; if the first transaction later aborts, every transaction that read its uncommitted data must abort too, in a chain. Basic 2PL permits this because its shrinking phase can begin well before commit.

Why do real systems implement "strong strict" 2PL instead of textbook/basic 2PL?::Because SQL has no explicit UNLOCK command — locking/unlocking is implicit in query execution — so systems instead hold ALL locks (S and X) until commit/abort and release them atomically, which also eliminates cascading aborts entirely.

Strict 2PL vs. Strong Strict (rigorous) 2PL — what's the difference in what's held until commit?::Strict 2PL holds only X-locks until commit (S-locks may release earlier, so cascading aborts are still possible). Strong strict 2PL holds BOTH S and X locks until commit/abort, fully eliminating cascading aborts.

Besides eliminating cascading aborts, what practical benefit does strong strict 2PL give on abort?::Trivial undo — since no other transaction could have read an uncommitted write, abort only ever needs to revert to the last *committed* value, with no dependency chain of undos to replay.

What is a deadlock in the context of 2PL, and why is it unavoidable at the application level?::A cycle of transactions each waiting on a lock the other holds (e.g., T1 holds A wants B, T2 holds B wants A). It's unavoidable because the DBMS can't control what order a client's queries request locks in.

How does deadlock *detection* work, and what is the data structure involved?::The lock manager maintains a waits-for graph (edge Ti→Tj when Ti is blocked waiting on a lock Tj holds); a background process periodically scans it for cycles and aborts a chosen "victim" transaction to break any cycle found.

Name two factors used in deadlock victim selection.::Transaction age (kill the younger, to avoid starving older transactions) and amount of work/locks already accumulated (cheaper to kill the one that's done less work); optionally, the number of dependent transactions that would also roll back.

Deadlock prevention: contrast Wait-Die and Wound-Wait.::Wait-Die ("old waits for young"): if requester is older than the holder, it waits; if younger, it aborts (dies). Wound-Wait ("young waits for old"): if requester is older, it preempts/wounds the holder and takes the lock; if younger, it waits.

Why must a restarted transaction keep its *original* timestamp under Wait-Die/Wound-Wait rather than getting a fresh one?::To guarantee it eventually becomes "old enough" to win a conflict — reusing a fresh timestamp every restart could let it starve forever, and could also break the strict total order that prevents cycles from reappearing.

Why do production systems need lock granularity / hierarchical locking instead of pure tuple-level locks?::Because a transaction touching a billion rows would need a billion lock-manager round trips, each far more expensive than updating the record itself — coarser-grained locks (table, page) trade some parallelism for far fewer lock acquisitions.

What do Intention Shared (IS), Intention Exclusive (IX), and SIX locks mean?::IS: something below this node will be locked in shared mode. IX: something below will be locked in exclusive mode. SIX: this node (and everything below, implicitly) is shared-locked, AND some specific descendant will also be exclusively locked.

What does `SELECT ... FOR UPDATE` do, and why is it preferred over a plain SELECT followed later by an UPDATE?::It immediately acquires an exclusive lock at read time instead of a shared lock that must later be upgraded, avoiding a scenario where the upgrade fails after wastefully doing the read.

What is `SKIP LOCKED` used for, and what tradeoff does it make?::It tells a SELECT to silently skip rows it can't immediately lock rather than block — ideal for work-queue patterns where workers shouldn't wait on rows already claimed, at the cost of being explicitly nondeterministic (same query can return different rows each run).

What is the single highest-leverage real-world mitigation for deadlocks in application code?::Always lock resources (tables/rows) in a consistent order across the entire codebase — if every path locks A before B, a true deadlock between A and B becomes structurally impossible.

??
What was Firebolt's guest-talk thesis about query planning, and what principle does it share with strong-strict 2PL?::"Predictable query plans are more important than finding the perfect plan" — like strong-strict 2PL, it trades some theoretically achievable optimum (more concurrency / a perfect plan) for guaranteed, provable predictability.

Two-phase locking's growing/shrinking rule works because it makes ==acquire-after-release== structurally impossible, which is the one action a conflict-direction reversal between two transactions would require.

#flashcards/cmu-db/lecture19

What is the core philosophical difference between 2PL and timestamp-ordering (T/O) protocols?::2PL is pessimistic — it acquires locks before touching objects, assuming conflicts are common. T/O is optimistic — it lets transactions run freely and only checks for conflicts at commit time, assuming conflicts are rare.

In basic timestamp ordering, what do W-TS(X) and R-TS(X) track?:::W-TS(X) is the timestamp of the last transaction that successfully wrote X; R-TS(X) is the timestamp of the latest (largest) transaction that successfully read X.

What does the ==Thomas Write Rule== allow basic T/O to do instead of aborting a stale write?::Silently ignore the write if no transaction has read the intervening version of the object — the final database state is identical either way, so there's no correctness reason to abort.

Who invented OCC, when, and what was notable about their background?::H.T. Kung invented OCC at CMU in 1981. He was a networking researcher, not a database person.

What are OCC's three phases, in order?::1. Read phase (reads and writes both happen, buffered in a private workspace) 2. Validation phase (timestamp assigned, conflicts checked) 3. Write phase (buffered writes installed, only if validation passed)

In OCC, at which phase is a transaction's timestamp actually assigned, and why does this matter?::At the validation phase, not at transaction start. This lets a transaction that started later but finishes first get a lower (earlier) logical timestamp, enabling more flexible, higher-parallelism schedules than fixing order by arrival time.

What is the key difference between forward validation and backward validation in OCC?::Forward validation checks the committing transaction's write set against the read sets of still-active transactions. Backward validation checks the committing transaction against the write sets of already-committed transactions since it started.

Why does almost every real OCC implementation use backward validation instead of forward validation?::Not because it's theoretically faster (performance is roughly equivalent) — it only needs to consult a compact, in-memory transaction table instead of interfering with other live transactions' in-progress read/write sets, which is dramatically easier to implement correctly.

Under forward validation, when two transactions conflict, which one is conventionally killed, and why?::The transaction that is trying to commit kills itself — because deciding "who dies" among many concurrent transactions is itself a hard coordination problem, so self-sacrifice is the simplest convention.

What is a ==phantom read==, and why can neither 2PL nor OCC prevent it by default?::A phantom read is when a repeated range/predicate query returns different rows because a row was inserted or deleted (not just modified) between the two reads. Neither protocol can prevent it because you cannot lock (2PL) or validate against (OCC) an object that does not yet exist.

What is the difference between predicate locking and precision locking?::Predicate locking locks abstract regions of a high-dimensional predicate space — correct but NP-hard and impractical at scale. Precision locking approximates this by checking a new query's predicate against other transactions' actual read/write sets (treating them as "just another table").

What is a gap lock, and what problem does it solve?::A lock on the empty space between two existing index keys, covering any value that could be inserted into that range. It solves the phantom-insert problem by letting a transaction lock "nothing" in a bounded range.

What is a key-range lock?::A combined key-value lock plus its adjacent gap lock, spanning e.g. "14 inclusive to 16 exclusive" — covering both existing matching rows and the gap where a new matching row could be inserted, in one lock.

What is the industry's "dirty secret" about serializable isolation that this lecture reveals?::Most production databases do not default to serializable isolation, and some (notably Oracle) will silently accept a request for SERIALIZABLE and give a weaker guarantee instead, without erroring.

Under a 2PL-style implementation, how is "repeatable read" isolation different from strict 2PL serializable, in terms of mechanism?::Repeatable read is strict 2PL minus the index/gap-lock phantom protection — it's implemented by omitting a piece of locking work, not by using a different mechanism.

Under what contention conditions does OCC outperform 2PL, and vice versa?::Under low contention, OCC wins (no locking overhead paid when nothing conflicts). Under moderate contention, 2PL wins (OCC wastes work on transactions it ends up aborting instead of blocking them early). Under extreme contention, both degenerate to the same throughput since only one transaction can make progress at a time.

What does MVCC (next lecture) borrow from OCC and from 2PL/versioning, according to this lecture's closing framing?::MVCC reuses T/O's timestamp machinery to decide what a transaction can read, but instead of a fully private workspace, new versions of modified objects become visible directly in the global (versioned) database rather than staying private until commit.

#flashcards/cmu-db/lecture20

What are the two defining properties of MVCC?::Writers never block readers (a reader always sees whatever version is visible to it, even while a writer is concurrently creating a newer version) and readers never block writers (a reading transaction never interferes with another transaction trying to write the same object).

Is MVCC itself a concurrency-control protocol competing with 2PL/OCC/timestamp ordering?:::No — it is an orthogonal storage/versioning layer; you still need a protocol like 2PL, OCC, or basic timestamp ordering layered on top of it to resolve write-write conflicts.

What determines whether a physical version of a tuple is visible to a given transaction?::Each version carries a `[begin, end)` timestamp range; it's visible to a transaction if that transaction's own timestamp falls within the version's range.

Why is a separate transaction status table needed in addition to begin/end timestamps?::Because the begin/end range only says *when* a version was logically visible, not whether the transaction that created it ever actually committed — the status table tracks active/committed/aborted status so readers and the garbage collector can correctly judge visibility and reclaimability.

What is the "first-writer-wins" rule?::Of two concurrent transactions trying to write the same object, whichever one installs its new version first wins; the later one, on discovering the current head belongs to a still-active transaction, must abort rather than silently clobbering the first write.

What does snapshot isolation guarantee, and what does it NOT guarantee?::It guarantees a transaction sees a consistent snapshot containing only updates from transactions committed before it started (no torn writes). It does NOT guarantee serializability — two transactions' individually valid writes can interleave into a result no serial order could produce (write skew).

Describe Jim Gray's marbles example of write skew.::A database has 2 black and 2 white marbles. T1's job is to flip every white marble to black; T2's job is to flip every black marble to white. Both read the same starting snapshot (2 black, 2 white) and each writes based on that snapshot. The final result stays 2 black/2 white — a state no serial execution of T1 and T2 could ever produce.

What historical oversight let write skew go unnoticed for years?::The 1992 SQL standard's isolation-level definitions were written entirely in terms of 2PL systems and didn't account for write skew at all; the gap wasn't caught until a follow-up academic paper after the standard was already published.

What is serializable snapshot isolation (SSI)?::A stricter variant of snapshot isolation that detects and prevents write-skew-producing schedules, closing the gap between "consistent snapshot" and true serializability.

Name the three physical version-storage schemes covered and which real systems use each.::Append-only (full copy appended into the same live table space — Postgres), time-travel storage (old versions copied to a separate table-like area, main table holds only the latest — SQL Server), and delta storage (only a diff of changed columns stored in a separate rollback segment, main table overwritten in place — MySQL/InnoDB and Oracle).

Why does Pavlo call Postgres's append-only version storage "the worst" of the three schemes?::Because it forces the vacuum/garbage-collection process to touch the exact same hot table pages that live transactions are concurrently reading and writing, maximizing contention — unlike time-travel or delta storage, which keep GC work in a separate physical area.

What is the GC watermark, and what does it enable the garbage collector to safely reclaim?::The globally smallest active transaction timestamp/ID, tracked via the transaction status table; it only moves forward over time, and any version whose end timestamp is older than the watermark is provably unreachable by any current or future transaction and can be reclaimed.

What is Microsoft's "dusty corners" problem with cooperative/opportunistic cleaning?::Cooperative cleaning only reclaims dead versions that some transaction happens to scan past while looking for its own visible version — a version nobody ever reads again will never get cleaned this way, so periodic background vacuuming is still needed alongside it.

Why are secondary indexes the "genuinely hard case" for MVCC version-chain management?::Because a secondary index must store some pointer to find a row, but if the version-chain head's physical location moves on every write (as under newest-to-oldest append-only storage), every secondary index pointing at that tuple would need updating on every write — even for attributes that aren't indexed at all.

How does MySQL/InnoDB avoid the secondary-index update problem described above?::Every secondary index stores the row's primary key as its "value" instead of a physical record pointer; a lookup does secondary index → primary key → primary-key index → tuple, so moving the version-chain head never requires touching any secondary index.

Why does ==Postgres's "READ UNCOMMITTED" actually behave like READ COMMITTED==?::Implementing true dirty reads under MVCC is extra engineering work for an isolation level almost nobody actually wants, so Postgres silently gives you READ COMMITTED instead while claiming to honor the request ("lying to you, but in a good way").

How does MVCC's never-update-in-place design relate to Lecture 13's Halloween problem?::The Halloween problem arises when an in-place-updating scan revisits a tuple that physically moved mid-scan; MVCC never updates in place — every write creates a new immutable physical version — so a scan walking a version chain reads fixed versions rather than chasing a mutating row, structurally sidestepping that bug class as a side effect.

## Lecture 21 — Write-Ahead Logging + Shadow Paging

What does the "steal" policy determine?::Whether the buffer pool may evict a dirty page modified by an *uncommitted* transaction, overwriting the last-committed version on disk. #flashcards/cmu-db/lecture21

What does the "force" policy require?::That all of a transaction's dirty pages be flushed to disk before the system acknowledges that the transaction has committed. #flashcards/cmu-db/lecture21

What is the single defining rule of write-ahead logging?::A log record describing a change must be durable on disk *before* the corresponding data page may be written to disk. #flashcards/cmu-db/lecture21

Which buffer-pool policy combination does write-ahead logging specifically make safe and practical?::Steal + no-force. #flashcards/cmu-db/lecture21

In shadow paging, what does the master pointer point to?::The current page table/directory containing only data from committed transactions. #flashcards/cmu-db/lecture21

How does shadow paging achieve atomicity across many modified pages using only a single atomic write?::It performs one atomic write to the master pointer, switching which page table is "current" — the shadow page table (built from already-durable copies) instantly becomes the new master. #flashcards/cmu-db/lecture21

What are shadow paging's two main weaknesses that led most systems to abandon it?::(1) Copying entire page tables/paths is expensive; (2) copy-on-write leaves fragmented, non-contiguous pages that degrade sequential I/O into random I/O over time. #flashcards/cmu-db/lecture21

Which system is named as the most prominent production database still using shadow paging?::LMDB (single-writer, multi-reader, B+Tree-path copy-on-write). #flashcards/cmu-db/lecture21

What is physical logging?::Recording a byte-level diff of exactly what changed, at a specific page and offset, with before/after values. #flashcards/cmu-db/lecture21

What is logical logging, and what is its main weakness?::Recording the executed query/statement itself rather than its physical effect; its replay time is bounded below by the original query's execution time, and it requires care with non-deterministic functions. #flashcards/cmu-db/lecture21

What is physiological logging, and why do most production systems (Postgres, InnoDB) use it?::Recording the page and slot number plus a higher-level description of the change — cheaper and more precise than logical logging, while still letting the engine reorganize bytes within a page without invalidating log records. #flashcards/cmu-db/lecture21

What is group commit?::Batching multiple transactions' log flushes into one periodic physical write (e.g., every ~5ms) instead of flushing on every single commit, trading a small latency window for much higher throughput. #flashcards/cmu-db/lecture21

What does a checkpoint record guarantee?::That the dirty buffer-pool pages as of that point have been flushed to disk, bounding how far back recovery ever needs to scan the log. #flashcards/cmu-db/lecture21

What are the three steps of the naive blocking (consistent) checkpoint protocol?::(1) Pause all query execution; (2) flush the log buffer, then all dirty pages, to disk; (3) write and flush a checkpoint record, then resume execution. #flashcards/cmu-db/lecture21

What is the "dirty secret" about synchronous commit in major databases like Postgres and MySQL?::It is often not fully enabled by default, meaning there's a small window (bounded by the group-commit interval) where an acknowledged commit could still be lost on crash. #flashcards/cmu-db/lecture21

What two recovery mechanisms does every durability scheme need, and what does each do?::Undo (remove the effects of an incomplete/aborted transaction) and redo (reapply the effects of a transaction that did commit). #flashcards/cmu-db/lecture21

What technique did SQLite use before 2010, and what replaced it?::A shadow-paging-flavored "rollback journal mode" (copying original page content to a separate journal before overwriting the main file); it was replaced by write-ahead logging (WAL mode). #flashcards/cmu-db/lecture21

What is ARIES, and who invented it?::IBM's 1992 crash-recovery algorithm (Algorithm for Recovery and Isolation Exploiting Semantics), the field's gold-standard reference for analyze/redo/undo recovery, covered in Lecture 22. #flashcards/cmu-db/lecture21

#flashcards/cmu-db/lecture22

What does ARIES stand for, and where was it developed?::Algorithms for Recovery and Isolation Exploiting Semantics; developed at IBM Research as part of the DB2 project (circa 1992).

What are ARIES's three recovery phases, and in what fixed order do they always run?::Analysis, then redo, then undo — always in that order, regardless of which transactions ultimately commit.

What does a page's pageLSN record, and what does the global flushedLSN record?::pageLSN (per page) is the LSN of the most recent log record that modified that page's contents. flushedLSN (global) is the largest LSN that has actually been flushed to disk — the boundary between the on-disk and in-memory log.

What is the buffer pool eviction rule relating pageLSN and flushedLSN?::A dirty page can only be flushed to disk once its pageLSN is less than or equal to the global flushedLSN — guaranteeing the log record describing the page's last change already made it to disk first.

What is recLSN, and where is it stored?::Per dirty page, the oldest LSN that modified the page since it was last written to disk; stored in the in-memory Dirty Page Table (DPT), not in the page header itself.

What is a compensation log record (CLR)?::A log record, written during undo (or live abort), describing the reversal of a prior logged change — structurally identical to an update record but with before/after swapped; each CLR has an undoNextLSN pointing to the next record still needing undoing.

==Why are CLRs never themselves undone during the undo phase?==::Undoing a reversal would just reapply the original change, creating an unbounded regress with no guaranteed termination; never undoing a CLR is what guarantees undo always terminates.

What is a fuzzy checkpoint, and what two data structures does it snapshot?::A non-blocking checkpoint that lets transactions keep running while it records: the Active Transaction Table (ATT — every running transaction and its status) and the Dirty Page Table (DPT — every unflushed dirty page and its recLSN) at checkpoint-start time.

What specific problem did the "pause-in-place" (still-blocking) checkpoint design have that fuzzy checkpointing fixes?::A transaction could be paused mid-execution, have the checkpoint capture a page with only half its changes applied, then resume and make further changes afterward — leaving no record of exactly what the checkpoint actually captured.

What does the analysis phase reconstruct, and where does it start scanning from?::It scans forward from the last completed checkpoint's begin-LSN (found via the global master record) to the end of the log, rebuilding the ATT (who needs undoing) and the DPT (which pages might hold unflushed changes).

During the redo phase, what does it mean if a page referenced by an update record is NOT in the Dirty Page Table at all?::The change already made it to disk before the crash — no reapplication or disk access is needed; a page not in the DPT was, by construction, not dirty/unflushed at checkpoint time.

What does "repeat history" mean during the redo phase?::Redo reapplies EVERY logged update/CLR unconditionally, even changes made by transactions that will later be undone in the following phase — this is what pins down a known, unambiguous physical state before any undo is attempted.

Why does ARIES always redo everything before undoing anything, rather than undoing losers first?::Because the buffer pool uses steal (uncommitted transactions' dirty pages can reach disk before commit), a crash leaves genuine ambiguity about what's really on disk. Undo reverses whatever is physically there right now, so that state must first be pinned down unambiguously by redo — only then is reversing a specific change well-defined and safe.

What would change about redo-before-undo necessity if the buffer pool used no-steal instead of steal?::Under no-steal, uncommitted changes could never reach disk before commit, so there would be no ambiguity to resolve — undo-first would become perfectly safe. Redo-before-undo is a consequence of steal, not a universal law.

Why is recovery itself idempotent — safe to crash and restart at any phase?::Analysis is read-only bookkeeping (safe to redo from scratch). Redo is naturally idempotent (reapplying an already-applied change changes nothing). Undo's reversals are themselves logged as CLRs with undoNextLSN pointers, so a second recovery attempt that reaches an already-written CLR skips re-undoing it and simply follows undoNextLSN to resume exactly where the prior attempt left off.

What is ClickHouse, and what workload is it optimized for?::An open-source, column-oriented, distributed analytics database (originated at Yandex, ~10 years old, C++, runs from Raspberry Pi to hundred-node clusters); optimized heavily for append-only workloads (events, logs, time series) — fast inserts, deliberately slower updates/deletes.

How does ClickHouse physically store inserted data, and how are accumulated files merged?::Each insert creates an on-disk "part" (file + metadata), with rows sorted by the table's primary key / ORDER BY columns. A background compaction process merges multiple sorted parts into larger ones via K-way merge sort — similar to an LSM-tree, but parts are NOT organized into tiered levels, so any parts can merge with any others and scans parallelize freely across all of them.

What is a granule in ClickHouse, and how big is it by default?::The smallest unit ClickHouse's scan operator can load from disk — 8,192 rows by default.

What is ClickHouse's sparse primary index, and why can it be fully pinned in memory?::An index storing only the primary-key value of the FIRST row of each granule (one entry per 8,192 rows, not per row) — roughly 1,000 entries can index 8 million rows, making the whole index small enough to keep resident in memory for fast binary search.

What two additional pruning mechanisms does ClickHouse offer beyond the sparse primary index, and what's the key trade-off of each?::Projections — a full copy of the table sorted by an alternate key, implemented per-part; costly in storage (can double/triple footprint). Skipping indices — lightweight per-granule metadata (minmax, set, bloom filter) letting a scan skip whole non-matching granules; lighter-weight than projections but harder to tune since effectiveness depends on actual data distribution.

#flashcards/cmu-db/lecture23

What two assumptions does a distributed database lose relative to a parallel database's inter-worker communication?::That communication is fast (parallel databases assume it's near-instant IPC) and that it's reliable (a message either arrives or the machine is dead) — distributed systems must tolerate slow, unreliable networks instead.

What is a shared-nothing architecture?::Each node has its own local CPU, local memory, and local disk; nodes can only communicate via network messages, never by directly reading another node's memory or disk.

What is a shared-disk architecture?::Each node has its own local CPU and memory, but the primary resting location of all data is a single logical shared storage device (e.g., S3) that every node can read and write.

Why is adding a node easier in shared-disk than in shared-nothing?::In shared-disk, adding a node is a purely logical catalog update (assign it a range); in shared-nothing, data must be physically copied onto the new node since it starts with nothing.

What is the key weakness of hash partitioning?::Any query lacking the exact partition key, or any range query (even on the partition key), must be broadcast to every partition, because hashing destroys key ordering and offers no way to target a subset of nodes.

What happens to hash-partitioned data when the number of partitions changes (e.g., mod 4 to mod 5)?::Nearly every key's assigned partition can change, since the modulus itself changed — this forces a large-scale data reshuffle, unlike consistent or rendezvous hashing.

How does consistent hashing assign a key to a partition?::Keys and partitions are hashed onto a circular 0-to-1 keyspace; a key is owned by the first partition encountered walking clockwise from the key's position.

When a node is added to a consistent-hashing ring, which existing node's data is disturbed?::Only the immediate clockwise neighbor's data — specifically the slice of its arc that now falls before the new node's position; every other node's data is untouched.

How does rendezvous hashing assign a key to a node?::It computes a separate hash for each (key, node) pair (combining the key's bytes with each node's identifier) and assigns the key to whichever node produced the highest hash score.

What is the lookup cost difference between consistent hashing and rendezvous hashing?::Consistent hashing is O(n) (walking the ring); rendezvous hashing is O(log n) (ranking scores), at the cost of computing one hash per candidate node.

What is the difference between primary-replica and multi-primary replication?::Primary-replica: one designated node handles all writes to an object and propagates to replicas; leader election promotes a new primary on failure. Multi-primary: any node can read/write any object, requiring conflict resolution when two nodes write the same object concurrently.

What does K-safety define?::The minimum number of live copies of a piece of data required before the system will continue accepting new writes to it.

What is the difference between synchronous and asynchronous replication propagation?::Synchronous: the primary waits for replica(s) to acknowledge durable receipt before reporting commit to the client. Asynchronous: the primary reports commit immediately without waiting, risking loss of the "committed" write if it crashes before the change actually propagates.

What is the difference between continuous and on-commit propagation timing?::Continuous streams each update to replicas as the transaction executes, so only a final commit message is needed at commit time; on-commit batches all changes and sends them, plus the commit message, only once the transaction actually commits. Most systems use continuous.

What is a centralized coordinator (TP monitor) responsible for in distributed transaction commit?::Holding a complete, system-wide view of every running transaction (and often all lock state), granting lock requests, and — at commit time — asking every touched partition whether it's safe to commit before reporting success to the application.

How does a decentralized coordinator differ from a centralized one?::It has no single node with a global view of every transaction; instead, a per-transaction leader-election process designates one node to coordinate just that transaction's commit with the partitions it touched.

Why do federated database systems "not work very well" according to the lecture?::Supporting many heterogeneous backend engines forces the middleware down to a lowest-common-denominator query interface, which often degenerates into pulling all the data (e.g., a SELECT *) rather than pushing down predicates, projections, or joins to the specialized backend.

Why does Snowflake's choice of shared-disk-on-S3 count as a deliberate engineering trade, not a default?::Snowflake avoided building and maintaining its own fault-tolerant, synchronized distributed storage layer by betting on S3's durability and Amazon's continued infrastructure investment, accepting shared-disk's network-hop cost in exchange — a rational trade for an OLAP-focused startup, not automatically the right choice for every workload (e.g., latency-critical OLTP).

#flashcards/cmu-db/lecture24

What is an atomic commit protocol, and how does it relate to a "consensus protocol"?::A protocol that gets every node touched by a distributed transaction to agree, irreversibly and simultaneously, on commit or abort. The lecture states this is essentially the same problem as a consensus protocol — just named differently by the database vs. distributed-systems communities.

Why does the lecture dismiss Byzantine fault tolerant (BFT) protocols for ordinary production database systems?::Because they assume malicious/untrusted participants, a problem real database clusters don't need to solve (nodes are assumed non-malicious, controlled by the same organization) — and BFT protocols are roughly 5-10x slower, with no real non-cryptocurrency use case.

Describe the two phases of two-phase commit (2PC).::Phase 1 (Prepare): the coordinator sends `PREPARE` to all participants, each votes `OK` or `ABORT`. Phase 2 (Commit/Abort): if all voted `OK`, coordinator sends `COMMIT` to everyone and waits for acknowledgements before telling the application it succeeded; if any voted `ABORT`, the coordinator immediately switches to abort, without waiting for remaining votes.

What happens in 2PC if a participant never responds to the `PREPARE` message?::The coordinator waits for a timeout (since it can't distinguish "crashed" from "just slow," e.g. a long GC pause), then treats the missing response as an implicit `ABORT` and aborts the whole transaction.

What are "early prepare voting" and "early acknowledgement," the two 2PC optimizations?::Early prepare voting: piggyback a participant's commit vote onto its last query's response when the app knows in advance that's the last query. Early acknowledgement: tell the application the transaction committed as soon as Phase 1's vote is unanimous, without waiting for Phase 2's full round trip to finish (Phase 2 still runs in full behind the scenes).

In what precise sense is "two-phase commit a degenerate case of Paxos"?::Paxos only requires a majority of participants (acceptors) to agree before a transaction commits, rather than unanimous agreement; 2PC is exactly the point on that same design space where the required quorum size is set to 100% instead of a majority — proven formally in a 2006 paper by Lamport (Paxos's author) and Jim Gray (2PC's attributed originator).

Name the three roles in Paxos, and their 2PC-equivalent terms.::Proposer (≈ coordinator), acceptor (≈ participant), and learner (a passive role with no 2PC equivalent — observes the agreed state but doesn't vote).

What problem does Multi-Paxos's leader-election step solve?::Without it, every proposer competing to propose new transactions repeatedly invalidates ("clobbers") other proposers' in-flight proposals — liveness is maintained (the system still moves forward) but throughput suffers. Electing a single leader (itself just another Paxos round) to be the only one allowed to propose avoids this.

How does Raft's leader election differ from a generic leader election, as described in the lecture?::Raft specifically favors the candidate with the most up-to-date (freshest) log, ensuring the elected leader is never behind a majority of the cluster's already-committed state.

State the CAP theorem as given in the lecture.::A distributed system can guarantee at most two of: Consistency (every node sees the same, most up-to-date data), Availability (the system keeps responding to every request), and Partition tolerance (it keeps working despite network partitions) — "pick two out of three."

What is "split-brain," and how does it arise under a network partition?::Both sides of a partition independently assume the other side has failed; each promotes/keeps itself as the authoritative primary, accepts writes from its own application server, and reports those writes as committed — producing two divergent, independently "committed" histories that must be reconciled once the partition heals.

What does PACELC add to CAP that CAP alone doesn't cover?::That even with no partition at all, there's a real latency-vs-consistency trade-off: waiting for full replica acknowledgement before confirming a write costs real time, so you must choose between lower latency (weaker consistency) and stronger consistency (higher latency) during normal operation, not just during a partition.

What are the two "easy" distributed join cases that require zero cross-node data movement?::(1) One table partitioned on the join key, the other fully replicated on every node. (2) Both tables partitioned on the join key with aligned partition boundaries. In both cases every node already has everything it needs locally.

Distinguish a broadcast join from a shuffle join.::Broadcast join: one table is small enough to copy in full to every node, so each node joins locally against its own partition of the big table plus the full small table. Shuffle join: neither table is small enough to broadcast and neither is partitioned on the join key, so both tables must be repartitioned on the fly (by hash or range on the join key) before a local join is possible.

What does the semi-join optimization send instead of full table data, and why might it send a Bloom filter specifically?::It sends only the minimum information needed to compute the join — a filtered/projected subset of records, or even more compactly, a Bloom filter representing the filtered key set, since a Bloom filter is far more compact to ship over the network than a literal list of keys (false positives only cost a few extra unneeded rows, not a correctness violation).

According to the lecture's own correction, what is usually the real bottleneck in a distributed analytical query — the join algorithm or the shuffle phase?::The shuffle/repartitioning phase — moving data across the network to get it into the right place is usually the biggest cost, not the local join algorithm (hash join, sort-merge join, etc.) that runs once the data has already arrived.

#flashcards/cmu-db/lecture25

Is Lecture 25 structured as four separate guest-company talks (Databricks, Yellowbrick, ClickHouse, RelationalAI), as its title might suggest?::No — Databricks, Yellowbrick, and ClickHouse are Pavlo's own case studies woven into his review of query-execution optimization techniques; RelationalAI (Leonid Libkin) is the lecture's single actual guest flash talk.

Why does a "branchy" scan (a plain `if` per tuple) get slower as predicate selectivity moves away from the extremes?::Modern superscalar CPUs speculatively execute past branches by predicting their outcome; as selectivity moves toward the middle of the range, the branch predictor's misprediction rate rises, forcing expensive pipeline flushes and rollbacks.

What is the "branchless" scan technique, concretely?::Always unconditionally copy the tuple into the output buffer, evaluate the predicate as a 0/1 value (not a branch), and advance the output write position by that 0/1 delta — turning a data-dependent branch into a fixed-cost computation.

What does SIMD let a scan operator do, and who does the lecture credit with popularizing it commercially?::SIMD lets one CPU instruction evaluate a comparison across many packed values (lanes) in a wide register at once; Marcin Żukowski (Vector Wise, CWI) popularized this, and later co-founded Snowflake.

What is "horizontal vectorization" applied to hash-table probing?::Packing multiple keys/fingerprints per hash-table slot so a single SIMD instruction can compare several candidates against a lookup key at once, since the full cache line is already loaded into a register regardless.

What are "selection vectors," and what do they let operators do?::Offset arrays (or bitmaps) that an operator passes upward identifying exactly which tuples in a batch satisfy the predicate so far, letting the next operator skip tuples that already failed.

What is the core trade-off between JIT query compilation (HyPer/Umbra) and pre-compiled primitives (Vector Wise/Snowflake/Photon)?::JIT compiles a query plan to machine code at runtime for maximum speed but is a nightmare to debug (crashes in generated code/IR have no symbols tracing back to source); pre-compiled primitives pre-generate every needed operation ahead of time and stitch pointers together at runtime, trading some peak speed for debuggability and long-term maintainability.

Why did Databricks build Photon instead of continuing with Spark SQL's original JIT approach?::Spark SQL's JIT approach (emitting Scala bytecode for the JVM) required engineers simultaneously expert in compilers, databases, and JVM internals, and the team spent more effort fighting JVM instrumentation than making the engine faster.

What is Photon, architecturally, and how does it integrate with Spark?::A native, vectorized C++ runtime connected to Spark's JVM via JNI; Spark's Catalyst optimizer still plans the query, and Photon takes over execution for operations it has a pre-compiled kernel for, falling back to ordinary JVM/Spark execution otherwise.

What is "expression fusion," as Photon uses it?::Pre-generating combined primitives for common compound predicates (e.g., fusing two separate comparisons into one between-clause kernel) to cut function-call overhead, rather than chaining two separate pre-compiled primitives.

What makes Yellowbrick's performance engineering more extreme than Photon's or Snowflake's?::Yellowbrick writes its own kernel drivers for NVMe drives and NICs, its own UDP-based network protocol (TCP was too slow), and uses kernel-bypass techniques (SPDK/DPDK) so the system never talks to the OS kernel on the data path after startup.

What distinguishes ClickHouse's approach to hash joins from most other systems?::ClickHouse ships roughly 24 different hash-table implementations, specialized by data type and expected key-size/cache-line-fit characteristics, rather than one generic hash table — a more granular version of the pre-compiled-primitive philosophy applied specifically to joins.

Where did ClickHouse originate, and when was it open-sourced?::It originated inside Yandex (development started ~2009, live internally by 2012 powering Yandex.Metrica) and was open-sourced in 2016.

Why must a distributed transaction's integrity-constraint check be resolved before a Paxos/Raft commit protocol begins, unlike under 2PC?::Under 2PC, each node can independently veto a commit at prepare time, mid-protocol; Paxos/Raft's ordering protocol has no such veto mechanism once started, so the commit-or-not decision (including constraint checks) must already be deterministic and agreed-upon before the protocol runs.

What causes `R EXCEPT S`, a `NOT IN` subquery, and a `NOT EXISTS` subquery (otherwise equivalent set-difference formulations) to return three different answers?::Introducing a single NULL into the subquery's relation — SQL's three-valued logic makes `NOT IN` evaluate to `UNKNOWN` (never `TRUE`) for every row once any comparison involves NULL, while `NOT EXISTS` and `EXCEPT` are unaffected because they test existence/membership rather than a chain of equality comparisons.

What happens when `SELECT * FROM (SELECT a, a FROM R)` (duplicating one column) is run across different SQL vendors?::Postgres and SQLite return the duplicated-column result; Oracle, SQL Server, MySQL, and Db2 all raise a compile-time error instead — for the identical query, demonstrating vendor inconsistency even in basic `SELECT *` semantics.

What real-world scale does Leonid Libkin cite for the SQL standard, and what is RelationalAI's alternative approach?::The SQL standard is roughly 4,500 pages across 11 non-consecutively-numbered parts, with "not a single person in the world" who knows all of it; RelationalAI's Rel language instead builds a small, formally defined core extended by composable libraries.

How does a NULL-driven false positive arise in a typical "find unpaid orders" LEFT JOIN query?::The query cannot distinguish "genuinely unpaid" from "a payment exists but the join can't find it" (e.g., due to a data-entry mismatch), so SQL reports rows as unpaid that may actually be paid — a consequence of relying on NULL to signal absence.
