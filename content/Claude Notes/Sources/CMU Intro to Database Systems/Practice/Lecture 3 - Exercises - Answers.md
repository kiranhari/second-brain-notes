# Lecture 3 — Exercises — Answers

Related note: [[Lecture 3 - Database Storage Files Pages Tuples]] · Questions: [[Lecture 3 - Exercises]]

### 1. 4KB vs. 16KB page size for an OLTP app
Per §5 of the note, write-heavy workloads favor smaller pages because nonvolatile storage is block-addressable — updating even a single byte forces rewriting the entire page. A 16KB page means every small single-row update pays 4× the write-amplification of a 4KB page for the same logical change, and also increases buffer-pool contention (more rows compete for the same page lock/latch, covered later in concurrency control). A 4KB page is the right default here, consistent with the lecture's framing that read-heavy/analytical workloads are the ones that benefit from larger pages (more useful contiguous data per sequential scan I/O), not write-heavy OLTP ones.

### 2. First page-7 request after startup
1. Execution engine calls the buffer pool manager: "give me page 7."
2. Buffer pool checks its frames — nothing is cached yet (fresh startup), so it's a miss.
3. Buffer pool (or the disk/storage manager beneath it) must first load the **page directory** if it isn't already resident, since the directory maps page 7 to its physical file + offset.
4. Storage manager computes the offset: `file_start + 7 × page_size` (or resolves via the directory if page 7 lives in a different file/multi-file setup).
5. Storage manager issues the actual disk read for that page's bytes.
6. Buffer pool copies the page into a free frame, pins it so it can't be evicted while in use, and hands the execution engine a pointer to that frame.
7. Execution engine reads/interprets the page's header + slot array + tuples as needed.

### 3. Minimum slot metadata for variable-length tuples + tombstones
Each slot needs at minimum: an **offset** (where the tuple's bytes start in the page) and a **length** (how many bytes it occupies). A tombstoned slot is represented by setting `length = 0` (or a dedicated sentinel) — the offset becomes irrelevant/ignorable once length is zero. No separate "deleted" boolean is strictly required since length=0 already encodes it, though some real systems do add an explicit flag bit for clarity/robustness. The page header needs, at minimum: page size, a free-space pointer (where new tuple data can be appended), and a slot count.

### 4. Caching a `ctid` in application code
This is unsafe in general. Per §9, record IDs like Postgres's `ctid` (page ID + slot number) can change whenever the physical tuple is relocated — e.g. via `VACUUM FULL`, `CLUSTER`, or any update that Postgres implements as delete+reinsert rather than in-place modification. If the application later uses the stale cached `ctid` to re-fetch, it may silently return a *different* row (whatever now occupies that slot) or nothing at all, with no error raised — a serious correctness bug, not just a performance one. It would only be "safe" within the scope of a single transaction, where the engine guarantees no concurrent compaction/vacuum can invalidate it between the two reads (and even then, it's fragile and non-idiomatic) — the right approach is always to re-fetch by logical primary key for anything crossing a transaction boundary.

### 5. Storage strategy for an occasionally-large column
Two realistic threshold choices, with trade-offs:
- **Low threshold (e.g. Postgres-style ~2KB)**: most 50-byte rows stay fully inline and fast; the rare 10KB values get pushed out-of-line early. Benefit: narrow queries that don't touch the big column never pay for it, and typical rows pack densely per page (more rows per I/O for common-case scans). Cost: any query that *does* need the large column pays an extra pointer-chase/page-fetch, and the overflow mechanism (chunking table, index, compression) adds engineering complexity.
- **High threshold (e.g. only split values > half the page size, ~MySQL/SQL-Server style)**: more values stay inline (avoiding overflow overhead) but typical-row density drops if a decent fraction of rows size up toward the threshold, and more of each page's useful read bandwidth risks being consumed by one wide column even when queries don't need it.
In prose: prefer the low threshold here, since the *common case* (50 bytes) is overwhelmingly typical and the rare 10KB values are naturally rare outliers — this matches the lecture's general "optimize for what you read/write most often" framing and Postgres's own real design choice for exactly this access pattern.

### 6. Insert-only, fixed-length tuples, no deletes/updates
Fragmentation and compaction simply don't apply: with only appends and fixed-length tuples, the page never develops gaps (nothing is ever removed or resized), so the naive "append sequentially, compute offset via simple arithmetic" scheme from §8 works perfectly well on its own — there's no need for the slot-array indirection at all in this restricted case. Record-ID stability *would* still technically hold trivially (since nothing ever moves), but it's not a meaningful guarantee being tested, since there's never a scenario that would invalidate it. This is essentially the design space of append-only/log-structured storage (previewed in §9 of the lecture as next week's topic) — minus the "delta/multiple versions on update" part, since there are no updates at all here.
