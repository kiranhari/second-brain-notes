# Lecture 3 — Quiz

Related note: [[Lecture 3 - Database Storage Files Pages Tuples]] · Answers: [[Lecture 3 - Quiz - Answers]]

## Medium

**M1.** In the disk-oriented architecture this course assumes, what must happen before the DBMS can read or modify any data?
A) The data must be indexed
B) The relevant page must be brought from disk into volatile memory
C) The page directory must be rebuilt
D) The buffer pool must be flushed

**M2.** What is the smallest unit of data a storage device can guarantee writing atomically?
A) The database page
B) The OS page
C) The hardware page
D) A single tuple

**M3.** Which of the following best describes a heap file?
A) A collection of pages sorted by primary key
B) An unordered collection of pages where tuples can be placed wherever there's free space
C) A tree-structured collection of pages traversed top-down
D) A hash-addressed collection of pages

**M4.** In a slotted page, which two regions grow toward each other from opposite ends of the page?
A) The page header and the checksum
B) The slot array and the tuple data region
C) The null bitmap and the attribute data
D) The page directory and the buffer pool

**M5.** What does a tuple's Record ID typically encode?
A) The tuple's primary key value
B) The transaction that created the tuple
C) A reference to the tuple's physical location, such as (page ID, slot number)
D) The tuple's schema version

**M6.** Why does a database system use a null bitmap in the tuple header rather than checking each column individually at read time?
A) It's required by the SQL standard
B) It gives a fixed, simple, per-tuple structure regardless of which columns happen to be nullable
C) It makes compression impossible otherwise
D) It eliminates the need for a page header

## Hard

**H1.** A table has columns ordered (int32, int64, int16, char[6]) with no padding. Which attribute is most likely to end up straddling a 64-bit word boundary, forcing extra handling on some architectures?
A) The int32
B) The int64
C) The int16/char[6] pair, depending on prior offsets
D) None of them — row order never affects alignment

**H2.** A system uses the "special sentinel value" approach to represent NULL (e.g., reserving INT32_MIN) instead of a null bitmap. What is the direct cost of this choice?
A) It requires an extra byte per attribute regardless of nullability
B) It permanently removes one otherwise-usable value from that column's domain
C) It makes the page header larger
D) It prevents the column from ever being indexed

**H3.** Why might a read-heavy analytical workload prefer larger database pages (e.g. 16KB) while a write-heavy OLTP workload prefers smaller ones (e.g. 4KB)?
A) Larger pages are always faster regardless of workload
B) Large pages amortize a sequential scan's I/O cost over more useful tuples, while small pages limit the write-amplification cost of updating a single byte
C) Small pages are required for indexes to work
D) Page size has no measurable effect on performance

**H4.** Postgres's `ctid` and SQLite's `rowid` differ in one key way described in the lecture. What is it?
A) `ctid` is derived at read time from physical location; `rowid` is actually stored and used as the de facto primary key
B) `rowid` is derived at read time; `ctid` is always stored
C) Both are always stored identically
D) Neither is ever exposed to the application layer

**H5.** A page uses the slotted-page design. A tuple is deleted and the page is later compacted by moving a different tuple's bytes. What is the only metadata that must change as a result?
A) The page checksum only
B) The moved tuple's slot array entry (its offset)
C) Every index entry referencing any tuple on the page
D) The page directory entry for this page

**H6.** Why does the lecture say most systems avoid reordering tuple attributes physically (even though it could eliminate padding)?
A) It is illegal under the SQL standard
B) The added complexity isn't adopted in practice even though it's described in research literature, and reinterpret-cast access is already compile-time-cheap without it
C) It would break the page header checksum
D) It increases the page size unpredictably

## Very Hard

**VH1.** A DBMS allows a different page size per table (like IBM DB2) but requires uniform page size within a single table's files. A column store (covered later in the course) groups data by attribute rather than by row. Which of this lecture's page-size trade-offs (§5) would you expect to shift, and why, once pages hold single-attribute runs instead of whole rows?
A) Nothing changes — page size trade-offs are workload-independent
B) Larger pages become attractive even for some write-heavy columnar workloads, since each page holds many values of one type rather than few whole rows, changing the write-amplification calculus
C) Column stores cannot use pages at all
D) Page size becomes irrelevant once compression is applied

**VH2.** Suppose a system's page directory becomes desynchronized from the actual on-disk pages after a crash (per the lecture's note that 100% sync isn't strictly required). Under what condition does the lecture imply this is recoverable, and what's the cost?
A) It's never recoverable — data is permanently lost
B) If pages carry enough self-describing metadata (e.g., self-contained Oracle-style pages), the directory can be reconstructed by scanning, at the cost of slower recovery
C) The OS automatically rebuilds the directory
D) Recovery requires restoring from a backup in all cases

**VH3.** A table stores money values as native IEEE 754 `double` instead of a fixed-point decimal type. Which specific failure mode from the lecture does this risk, and why does it NOT show up when printing values at low display precision?
A) Integer overflow; it shows up at any precision
B) Rounding/representation error for decimal fractions like 0.1+0.2; it's masked at low display precision because the output is rounded for display even though the underlying stored bits differ from the exact decimal value
C) Null-handling corruption; it only shows up under concurrent access
D) Page checksum mismatch; it only shows up after a crash

**VH4.** Combine two ideas from the lecture: (a) record IDs are not guaranteed stable across physical reorganization, and (b) a B+Tree/secondary index stores pointers to the heap. What must a slotted-page system with secondary indexes do when it compacts a page, to avoid silently breaking every secondary index pointing at the moved tuple?
A) Nothing — secondary indexes never store physical pointers
B) Rebuild every secondary index on the table after any compaction
C) Ensure compaction never changes the tuple's logical (page ID, slot number) RID — only its raw byte offset within the page — so indexes referencing the RID stay valid without updates
D) Disable secondary indexes during compaction

**VH5.** Why does German-strings-style prefix storage (§13) reduce I/O specifically for prefix-match queries but provide no benefit for a query checking whether a value *ends with* a given suffix?
A) Suffix queries are always faster than prefix queries regardless of storage
B) The stored prefix only covers the start of the value; a suffix check still requires following the overflow pointer and reading the full value, since the needed bytes aren't present inline
C) German strings store suffixes, not prefixes
D) Suffix queries never touch overflow pages
