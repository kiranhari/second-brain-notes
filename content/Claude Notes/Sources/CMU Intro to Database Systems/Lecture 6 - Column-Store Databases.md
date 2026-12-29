---
title: "Lecture 6 — Column-Store Databases"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 6
tags: [book-notes, databases, column-store, compression, course-notes]
status: done
---

# Lecture 6 — Column-Store Databases

> [!cite] Source reference
> *CMU 15-445/645: Intro to Database Systems (Fall 2025)*, Lecture 6: "Column-Store Databases." Instructor: Andy Pavlo, Carnegie Mellon University. Video: [#06 - Column-Store Databases — YouTube](https://www.youtube.com/watch?v=yWnToWrskXE&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=6), published 16 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Fetched (transcript extracted) 2026-12-28. Stated runtime: 1:21:20. This note is built from the lecture's full auto-generated transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Storing a table column-by-column instead of row-by-row (and almost always via the hybrid PAX layout underneath) means analytical queries only pay I/O for the attributes they actually touch, and because each column now holds values from one narrow domain, the database can compress it far more aggressively than a row store ever could — turning compression from "save disk space" into "make queries run directly on smaller, denser, CPU-friendly data."

## Why this matters
This is lecture 6 of 25. Lecture 5 ended with a guest talk from SingleStore explicitly framing the row-store-vs-column-store divide as "a fundamental fact of the universe" — this lecture is where that divide gets fully explained from first principles. Pavlo opens by naming the three practical database workload categories (OLTP, OLAP, HTAP) and then shows, using a live Wikipedia-schema example, exactly why a row store (the default you've been looking at since Lecture 3) is structurally bad at analytical queries, why the column store (decomposition storage model, or DSM) fixes that at the cost of slow writes, and why virtually every real "column store" you've heard of (Parquet, ORC, Snowflake, Databricks) is actually neither pure row nor pure column but a hybrid called PAX. The back half of the lecture is a deep catalog of columnar compression techniques — run-length encoding, bit-packing/patching, bitmap encoding, delta encoding, dictionary encoding — which matter because they are the actual mechanism that makes column stores fast, not just small. This vocabulary (row-oriented NSM vs. columnar DSM vs. hybrid PAX, plus each named compression scheme) is a direct prerequisite for OLAP-adjacent systems you'll meet constantly in industry: Parquet/ORC file formats, DuckDB, ClickHouse, Snowflake, Redshift, BigQuery, and the "lakehouse" ecosystem generally.

## Direct quotes from the source
> [!quote] On why row stores fail at analytical queries
> "because this is a row store... whatever is attached to the query, whatever columns attributes a... tupil has, they come along for the ride because they're in the page with all the other data that I do need." (24:44–24:57)

> [!quote] On the column store's fundamental trade-off
> "this is going to be better for analytical queries because... I don't bring in pages that have data that I don't need. I only get exactly the data that I do need. Of course, now what's the challenge of this? ... Faster reads, slow for what? Writes." (26:58–27:22)

> [!quote] On why PAX, not pure DSM, is what "column store" really means in practice
> "most systems when they say they're going to use a column store, almost 99% of the time they're doing this [PAX]. I can only think of one or two systems that don't do this, but everyone else is doing this." (40:11–40:24)

> [!quote] On why embedding tuple IDs in columns is a bad idea (the Data Allegro/Microsoft story)
> "Microsoft bought them for like $200 million. And then within three months, they realized that was a huge waste of money and threw all the code away... he told him, 'You're wasting your money.'" (33:06–33:29)

> [!quote] On the opacity of off-the-shelf compression vs. database-aware compression
> "the compression algorithm we're using whether it's gzip or snappy or zstandard... it's considered an opaque box to the database system... the compression schemes also don't understand the high level meaning or semantics of the data." (59:13–59:51)

> [!quote] On picking the "best" sort order for columnar compression
> "This might be good for one of the columns but suck for the other ones. Absolutely... So how do you pick what the best sorting scheme is? MP hard." (1:05:26–1:05:40)

## The chapter in full (so you never need to go back to the source)

### 1. Class logistics, and the SingleStore acquisition news (0:00–4:16)
Housekeeping: homework 2 and project 1 are both due in the coming weeks; a Zoom recitation is scheduled; "database talks" (industry visit day) continue the next morning. Pavlo then reveals that SingleStore — whose engineer gave the Lecture 5 guest talk — was acquired by Vector Capital literally while that talk was happening. SingleStore began life as MemSQL around 2011–2012, with an unlikely early investor: Ashton Kutcher. This is framed as a direct bridge into today's material, since "the SingleStore talk... is actually the introduction for this [lecture] because a lot of things he was saying maybe didn't make any sense on why you want to use a column store."

### 2. Review of storage models, and the three database workload types (4:16–13:31)
Quick recap of Lecture 5's two alternatives to tuple-oriented (slotted-page) storage: log-structured storage (append-only, with level/universal compaction) and index-organized storage (B+Tree leaf nodes hold the tuple itself). Both were framed as good for write-heavy ingestion but poor for complex analytical reads.

**The three workload categories** (Pavlo's own framing of what the SingleStore talk covered):
- **OLTP (online transaction processing)**: what you build when starting a brand-new application. Each operation (posting a Reddit comment, adding an Amazon cart item) touches a *small* amount of data, but there are *many* such operations, and they need to run fast.
- **OLAP (online analytical processing)**: once you have a lot of existing data, you run aggregate queries over it to extract new knowledge — e.g., "what's the #1 item bought in Pittsburgh on days above a given temperature." These queries are inherently more complex (joins, window functions, aggregations) than OLTP's simple point lookups.
- **HTAP (hybrid transaction/analytical processing)**: the "holy grail" — fast ingestion *and* fast analytics on the same live data without one slowing the other. SingleStore, PingCAP/TiDB target this niche; it's "hit or miss" because a system optimized for both is rarely the best at either, and organizations with serious OLTP or OLAP needs usually pick dedicated systems instead.
- *(AI workloads are treated as "OLAP's descendant" — not a fourth category — because they ask *why* something happened rather than just *what* happened, and are covered later via vector indexes.)*

**The OLTP/OLAP quad chart**: plotting workloads by write-heavy↔read-heavy and simple↔complex query shape places OLTP in the write-heavy/simple corner and OLAP in the read-heavy/complex corner, with HTAP occupying the middle. The term "OLAP" itself traces to Jim Gray's student-era colleague Edgar "Ted" Codd, who coined it in a 1993 paper — commissioned (and paid for) by Arbor Software to market their Essbase product, a fact that caused a minor scandal when Computerworld later retracted the piece after learning Codd was paid.

### 3. Worked example: Wikipedia's schema, OLTP vs. OLAP queries on it (13:31–20:16)
The lecture adopts Wikipedia's real (open-source, MySQL-based) schema as a running example: a `user` table (login info), a `page`/article table, and a `revision` table (every historical version of a page's content). Three OLTP-style queries are shown: fetch the latest revision for a page by page ID (index lookup), update a user's last-login timestamp and hostname on login (index lookup), and insert a new revision row — each touches only one or two tuples. Contrast this with an OLAP query: count logins whose hostname ends in `.gov` — modeled on a real scandal where congressional staff used government-salaried time to edit Wikipedia pages promoting their bosses (Pavlo notes this implicated figures across the political spectrum, including Joe Biden and Mike Pence). This query can't use an index on a specific key; it must scan every row's hostname column, which is where the row-store performance problem starts to bite.

### 4. Row storage (NSM) and why it fails OLAP (20:16–26:25)
**N-ary Storage Model (NSM)** — the academic name for what everyone just calls a "row store." All of one tuple's attributes are stored contiguously within a page (spilling to an overflow/TOAST page for oversized values, as seen in Lecture 3). This is ideal for OLTP: inserts/updates write/rewrite one whole tuple at once, and point-select queries that need *all* columns of *one* row get everything in a single page fetch.

The failure mode for OLAP is demonstrated directly on the `.gov`-hostname query: finding matches requires scanning every page and evaluating the `WHERE` clause against the hostname attribute, but because NSM stores all of a tuple's attributes together, *every other attribute rides along for free whether the query needs it or not* — Pavlo estimates roughly 50%+ of the bytes fetched for this query were attributes the query never touches. Row stores are explicitly called out as excellent for "fast inserts, updates, and deletes" and point lookups needing a whole tuple, but bad for analytical queries specifically because of this wasted I/O and the resulting buffer-pool pressure from caching pages full of irrelevant data.

### 5. Column storage (DSM) — the decomposition storage model (26:25–35:32)
**Decomposition Storage Model (DSM)**, i.e. a true column store: split each tuple's attributes apart and store each *column's* values contiguously across many tuples instead. Applied to the Wikipedia example, the `.gov`-hostname query now only needs to pull in the hostname column's pages — no username, password-hash, or other unrelated attribute bytes are fetched at all.

**Fixed-length column pages**: a column store's pages hold simple fixed-length arrays, each with its own small header and null-bitmap (versus NSM's per-tuple header/null-bitmap). All column pages across all attributes use the *same physical page size* (there's no such thing as mismatched page sizes per attribute — that would break buffer-pool page-frame management); a column with wider or more values than others simply spans more pages, not larger ones.

**Reconstructing a tuple from separate columns** needs a way to know which value in column A corresponds to which value in column B. Two approaches:
1. **Fixed-length offsets** — since every value in a column array has the same width, simple arithmetic computes the offset of tuple N in any column; if you find a match at offset 5 in one column, you can directly jump to offset 5 in any other column.
2. **Embedded tuple IDs** — store a small ID alongside each value, with an auxiliary index mapping IDs to positions. Pavlo explicitly tells you **not** to do this: it requires a separate index on top (defeating the point) and was the architecture a database called Data Allegro used after hacking a column-store veneer onto Ingres (a row store) in the 2000s — Microsoft bought the company for roughly $200 million and threw the code away within three months, hiring Jignesh Patel's advisor David DeWitt to rebuild a real column store (the Parallel Data Warehouse) from scratch.

Fixed-length offsets only work if every value is actually fixed-length — which breaks for strings. The fix (deferred to the compression section) is **dictionary encoding**: convert variable-length strings into small fixed-length integer codes, with a side dictionary to translate back.

**DSM's three payoffs**, beyond "don't fetch columns you don't need": (1) queries become sequential scans over tightly-packed, same-domain data — great for modern superscalar CPUs that hate branches/jumps; (2) because a column's values share one domain (all integers, all timestamps, etc.), compression ratios are far higher than mixed-type row data — "trying to compress a JPEG... [mixed data] doesn't" compress as well as homogeneous data; (3) this sets up operating directly on compressed data without decompressing first (expanded in the compression section). The cost, restated plainly: writing one tuple now means touching as many separate column pages as it has attributes — a thousand-column insert means writing to a thousand different places, which is why DSM is bad for OLTP-style write-heavy workloads.

### 6. PAX — the hybrid storage model that's what "column store" actually means (35:32–46:52)
**PAX (Partition Attributes Across)**: from a 2001 paper first-authored by Natassa Ailamaki (a CMU database professor before Pavlo, who left for Switzerland in 2007; her PhD advisor at Wisconsin was David DeWitt — the same person from the Data Allegro story). PAX is the hybrid Pavlo says **~99% of self-described "column stores" actually use** — including Parquet, ORC, and newer formats like Meta's Nimble and SpiralDB's Vortex.

**Mechanism**: horizontally partition the table into **row groups** (Parquet's term; a size/row-count threshold decides the boundary — Parquet defaults to roughly 1 million rows, ORC to roughly 100MB). Within each row group, data is laid out column-by-column (**column chunks**), so a query needing only column A can skip columns B and C *within that row group* exactly like pure DSM — but because an entire tuple's data lives close together (within one row group), stitching a full row back together across row groups is cheaper than in pure DSM. Each row group carries its own metadata header (compression scheme used, dictionary for decompression, etc.); the overall file's top-level metadata (footer) is written *last*, after all row groups are known, even though conceptually it's described "first." Unlike fixed 4KB/8KB/16KB OLTP page sizes, OLAP row groups are sized to match bulk-storage units like S3 object sizes (often 8MB+), trading some wasted I/O for far fewer, larger reads.

**A real implementation wrinkle raised in class**: Parquet encodes its metadata as Protobuf, which must be deserialized *in its entirety* even if you only need a few bytes of it — a 10MB metadata blob costs a full 10MB deserialization even for a trivial lookup. Newer formats replace Protobuf with Google's FlatBuffers specifically to allow incremental (partial) deserialization.

### 7. Why compression matters, and the four required properties (46:52–51:23)
**The core motivation**: I/O (not CPU, for this course's scope) is the dominant bottleneck for query execution. Compressing pages on disk means more useful tuples fit per I/O — e.g., turning 10 tuples/page into 100 tuples/page quadruples (in this example, 10×) the useful data moved per disk read, and in some cases the engine can operate on the compressed form directly without ever decompressing. The fundamental trade-off is the classic compute-vs-storage tension: pay CPU cost to compress/decompress in exchange for lower storage and I/O cost.

**Four properties any DBMS-grade compression scheme must have**:
1. **Fixed-length output** — compressed values must still support direct offset arithmetic; variable-length output (as from generic gzip/Snappy/zstd) is pushed into a separate overflow storage pool instead.
2. **Postponed decompression** — the engine should be able to run query predicates directly on compressed data, decompressing only as late as possible (ideally never, for data never returned to the user).
3. **Lossless only** — compression must return bit-for-bit identical data on decompression. Lossy compression (MP3/MP4-style, acceptable for audio/video because humans can't perceive the discarded information) is never done automatically by the DBMS — only at explicit user/application request, e.g. bucketing a year of 1-second temperature readings into 10-minute aggregates and discarding the originals. (A related but distinct technique, **approximate query execution**, deliberately trades accuracy for speed on *unmodified* data — mentioned but deferred.)

**Four granularities at which compression can be applied**: block/page-level (compress a whole page — the common case, demonstrated via InnoDB below); tuple-level (compress one entire row — rare; the one example cited is a RocksDB fork called "Terark," later acquired by ByteDance); attribute-level (compress one value within one column of one tuple — e.g. Postgres TOAST pages running gzip on oversized text/varchar values); and columnar compression (compress an entire column's worth of values together) — the last is what virtually every modern column store (DSM or PAX) actually relies on for its biggest wins, and is where the rest of the lecture focuses.

### 8. Block-level compression in practice: InnoDB's mod-log trick (51:23–58:52)
Worked example of page-level compression in MySQL/InnoDB. Compressed pages are rounded up to a multiple-of-page-size bucket (InnoDB's default uncompressed page is 16KB; a compressed page that comes out to ~900 bytes still gets padded up to the next bucket, e.g. 1KB). Each compressed page carries a **mod log**, conceptually similar to a write-ahead log: if a write only needs to blindly overwrite a value (no need to read the old value first — e.g., overwriting a login timestamp), InnoDB appends that change to the page's mod log *without decompressing the page*. The page is decompressed only when the mod log fills up (forcing an apply-and-clear) or when a read actually needs to inspect the tuple's current contents (at which point the full 16KB decompressed form is reconstructed, the mod log applied, and the compressed copy is kept around in case no further changes are needed). This is explicitly the same "fast append, deferred reconciliation" pattern as Lecture 5's LSM-tree delta/mod areas, generalized: "no free lunch" — a full mod log still stalls a write when it must be flushed and reapplied.

### 9. Run-length encoding and bit-packing/patching (58:52–1:09:24)
**Run-length encoding (RLE)**: instead of storing a repeated value N times, store a `(value, start-offset, run-length)` triplet once. This only pays off if the data is **sorted** so repeats cluster together — unsorted alternating values (e.g., no/yes/no) can make RLE output *larger* than the original. Sorting one column for RLE requires re-sorting every other column in the same row group to keep tuples aligned by position — and Pavlo notes picking the globally best sort column across all columns in a table is an NP-hard optimization problem, since a sort order that helps one column's compression can hurt another's.

**Bit-packing**: when a declared column type (e.g., a 32-bit integer `age` column) is wider than the data actually needs (ages never need 32 bits), store only the bits actually required (e.g., 8 bits) and discard the rest — the lecture's example goes from 256 bits to 64 bits with zero precision loss, because all stored values remain fixed-length (just narrower).

**Patching / "mostly encoding"** (Amazon Redshift's term: e.g. "mostly 8"): handles the case where bit-packing works for most values but an occasional outlier needs more bits than the packed width allows. Store everything at the narrow width, but reserve a sentinel bit pattern (e.g., all-ones) to mean "look this one up in a side patch table" that holds the true, wider value. A repeated outlier value only needs one patch-table entry, reused by every offset that hits it.

### 10. Bitmap encoding, and why it beats a plain integer for compressible aggregation (1:09:24–1:13:28)
**Bitmap encoding**: for a column with low cardinality (few distinct values — e.g., a boolean `is_dead` flag), maintain one bitmap per distinct value, with a `1` at every tuple-offset holding that value. A student pushes back hard in class, asking why this beats simply storing a single small integer per tuple; Pavlo's answer: modern CPUs can apply bit-shifting/vector instructions across an entire bitmap in very few instructions to answer aggregate questions ("how many are dead") far faster than scanning an integer column value-by-value. The trade-off is that bitmap encoding explodes in size for high-cardinality columns (e.g., ZIP codes) — compressed/sparse variants like **roaring bitmaps** exist for that case but weren't covered in depth due to time.

### 11. Delta encoding and dictionary encoding (1:13:28–1:20:20)
**Delta encoding**: for columns whose consecutive values change little (sensor temperature readings, monotonically incrementing timestamps), store one base value plus the *difference* from the previous value, rather than the full absolute value every time. This composes multiplicatively with other schemes — the lecture's own numeric example goes from 320 bits raw, to 128 bits with delta encoding alone, down to 96 bits combining delta encoding with RLE (since many deltas repeat, e.g. a string of `+1` timestamp increments). A closely related variant, **frame-of-reference encoding**, uses one global minimum value shared across multiple pages instead of a per-page base.

**Dictionary encoding/compression**: replace frequently-recurring values (classically strings) with small fixed-length integer codes, backed by a separate dictionary structure supporting *both* directions of lookup (code → original value, and original value → code). This is what general-purpose compressors (LZ4, zstd) are doing internally too — they just never expose their dictionary to the database, so the DBMS can't exploit it for query predicates. Crucially, **the dictionary should be kept sorted by original value**, which lets range/prefix predicates (e.g., `WHERE name LIKE 'and%'`) be rewritten against the dictionary first (translating the string bounds into a numeric code range) and then evaluated as a fast integer `BETWEEN` scan over the compressed column — only falling back to the original (uncompressed) data when the actual string value, not just its presence, must be returned. Deletes against a dictionary are trivial (just remove the entry — no gap-filling needed); inserts are the hard case, since inserting a new value between two adjacent codes may force recompressing surrounding codes — mitigated in practice because OLAP data is "mostly immutable." Dictionary compression is order-preserving by convention/default, though non-order-preserving dictionary schemes do exist.

The lecture ends mid-topic (time ran out) with a preview that the next lecture (hash tables, with a YugabyteDB guest talk) will pick up how OLTP and OLAP data flow between systems.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| NSM (row store) | All of a tuple's attributes stored contiguously in a page | Baseline since Lecture 3; contrasted throughout this lecture |
| DSM (column store) | Each column's values stored contiguously across tuples, in separate pages | Foundation for OLAP-oriented systems discussed all semester |
| PAX | Hybrid: horizontally partition into row groups, column-organize within each group | Parquet/ORC and nearly every real "column store" (99% per Pavlo) |
| Row group / column chunk | A PAX horizontal partition / the columnar data for one attribute within it | Query execution, Lecture 14 (parallel engines) |
| OLTP / OLAP / HTAP | Write-heavy+simple / read-heavy+complex / both-at-once workload categories | SingleStore (Lecture 5), YugabyteDB (Lecture 7) |
| Run-length encoding (RLE) | Store (value, offset, run-length) instead of repeating a value | Combines multiplicatively with delta encoding |
| Bit-packing / patching | Store only the bits a value actually needs; sentinel-flag outliers to a patch table | RocksDB/Parquet-style columnar formats |
| Bitmap encoding | One bitmap per distinct low-cardinality value, enabling fast vectorized aggregation | Roaring bitmaps, index structures (Lecture 9) |
| Delta / frame-of-reference encoding | Store base value + differences, not repeated absolute values | Time-series and sorted-key column stores |
| Dictionary encoding | Replace repeated values with small fixed-length codes + a reversible dictionary | Query rewriting against compressed predicates |

## Explain it simply (the Feynman test)
Imagine a filing cabinet for a school's student records. The **row store** way: one folder per student, containing every fact about them (name, grades, attendance, locker number) stapled together. Perfect if your job is "update Timmy's locker number" — grab one folder, done. Terrible if your job is "what's the average grade across all students" — you have to open *every single folder* and dig past the locker number and attendance sheet just to find the one grade number you needed each time.

The **column store** way: instead of folders per student, keep separate binders — one binder of nothing but names, one of nothing but grades, one of nothing but locker numbers. Now "average grade" means grabbing exactly one binder (grades) and nothing else — no wasted flipping. But "update Timmy's locker number" now means finding Timmy's entry in *every single binder* if you ever need to touch his whole record, which is clumsy.

**PAX** is the compromise: keep 30 students' worth of records as one small group, and *within that group*, still organize by binder (names-for-these-30, grades-for-these-30, locker-numbers-for-these-30) — so a grade-only query still skips the other binders, but a "give me everything about Timmy" query only has to hunt inside one group's worth of binders, not across the whole school's.

**Compression, simply**: if your grades binder has "B, B, B, B, A, A, A" written out, you don't need to write "B" four times — you write "B×4, A×3" (that's run-length encoding). If every student's locker number is close to the school's starting locker number, you can write just the small difference from a base number instead of the full number each time (that's delta encoding). And if "Carnegie Mellon University" appears 10,000 times in an address column, you replace it everywhere with a tiny code number, and keep one lookup card that says "code 7 = Carnegie Mellon University" (dictionary encoding) — you can even compare code numbers directly for many queries without ever spelling the name back out.

## First-principles breakdown

**Claim examined**: "Column stores are only a storage-layout trick (reorganizing bytes); the compression and performance wins are a separate story."

1. **Plain restatement**: the lecture presents DSM as "move attributes apart" and compression as "shrink columns," as if they're two independent optimizations stacked on top of each other.
2. **Ground truth underneath**: compression ratio is fundamentally a function of *redundancy within the data you're compressing*. A page of mixed types (a string, then an integer, then a timestamp, repeated) has low redundancy because no two adjacent bytes share a value domain. A page containing *only* one column's values — all integers from one semantic domain, likely with repeats or small deltas — has structurally higher redundancy, independent of which specific compression algorithm you later apply.
3. **Why this makes DSM a precondition, not a bonus, for strong compression**: the lecture's own comparison ("trying to compress a JPEG [of mixed data]" vs. compressing uniform temperature integers) is really saying that columnar layout is what *creates* the redundancy compression schemes exploit. RLE, bit-packing, bitmap encoding, and delta encoding all implicitly assume "the neighboring values are from the same narrow domain" — a property DSM/PAX manufactures by construction and NSM structurally prevents (adjacent bytes in an NSM page are, by design, different attributes of different types).
4. **Rebuilt plainly**: column stores aren't "row stores plus a compression step" — splitting data by column is itself what manufactures the uniformity that later makes every one of this lecture's compression tricks effective. The causal order is: columnar layout → locally uniform data → exploitable redundancy → compression ratio and vectorizable, branch-free CPU scans (the "contiguous strides in memory" benefit Pavlo names directly).
5. **Boundary condition this reveals**: this is exactly why row stores *can* still compress (Postgres TOAST, InnoDB page compression, both discussed in-lecture) but get comparatively modest ratios — they're compressing heterogeneous data, paying the "JPEG problem" tax the lecture names explicitly. Any claim that "we added page compression to our row store, so it's basically as compact as a column store" should be checked against this: compression effectiveness without columnar homogeneity is capped well below what the same algorithm achieves on genuinely columnar data.

## Visual representation

### Row store (NSM) vs. column store (DSM) vs. hybrid (PAX)
```mermaid
flowchart TB
    subgraph NSM["NSM — Row Store"]
        direction LR
        T1["Tuple 1: id,name,host,pw"]
        T2["Tuple 2: id,name,host,pw"]
        T3["Tuple 3: id,name,host,pw"]
    end

    subgraph DSM["DSM — Column Store"]
        direction LR
        C1["Column: id (1,2,3,...)"]
        C2["Column: name (A,B,C,...)"]
        C3["Column: host (x,y,z,...)"]
        C4["Column: pw (h1,h2,h3,...)"]
    end

    subgraph PAX["PAX — Hybrid (row group + column chunks)"]
        direction TB
        subgraph RG1["Row group 1 (tuples 1-3)"]
            direction LR
            P1["col id chunk"]
            P2["col name chunk"]
            P3["col host chunk"]
        end
        subgraph RG2["Row group 2 (tuples 4-6)"]
            direction LR
            P4["col id chunk"]
            P5["col name chunk"]
            P6["col host chunk"]
        end
    end

    style NSM fill:#2b5,color:#fff
    style DSM fill:#555,color:#fff
    style PAX fill:#357,color:#fff
```
NSM is fast for "give me everything about one tuple," terrible for "give me one attribute across every tuple" (wasted I/O on unused attributes). DSM is the mirror image. PAX gets DSM's within-row-group column skipping while keeping one tuple's data close enough together to avoid NSM's full penalty when reconstructing whole rows — which is why ~99% of real "column stores" (Parquet, ORC, Snowflake, Databricks) are actually PAX.

### Columnar compression pipeline (composability)
```mermaid
flowchart LR
    RAW["Raw column values\n(e.g. timestamps: 100,101,102,103)"] --> SORT{"Sort/group by\ncompressibility?"}
    SORT -->|sorted/clustered| RLE["RLE: value+offset+run-length\n(collapses repeats)"]
    SORT -->|monotonic/close values| DELTA["Delta encoding: base + diffs\n(100, +1,+1,+1)"]
    DELTA --> RLE2["+ RLE on repeated deltas\n(+1 x3)"]
    RAW -->|strings/low cardinality| DICT["Dictionary encoding:\nvalue -> small fixed code"]
    RAW -->|over-provisioned width| BITPACK["Bit-packing:\nkeep only bits needed"]
    BITPACK --> PATCH["Patching: sentinel code ->\noutlier patch table"]
    RLE2 --> OUT["Compressed, fixed-length\ncolumn chunk on disk"]
    DICT --> OUT
    PATCH --> OUT
```
The lecture's own numeric example: 320 bits raw → 128 bits with delta encoding alone → 96 bits combining delta encoding with RLE, demonstrating that these schemes are explicitly multiplicative/composable, not mutually exclusive choices.

## Worked example — built directly in your vault
Built `Examples/Lecture6-columnar-compression.py`: a small, in-memory toy implementation of the four core compression schemes walked through on the whiteboard — run-length encoding, bit-packing with a patch table for outliers, bitmap encoding, and delta encoding (plus delta+RLE composition) — applied to the lecture's own small worked examples (the `is_dead` yes/no column, a temperature/timestamp series, an `age` column with one oversized outlier). Each function returns both the compressed representation and a decompressor, with a short `assert`-based self-check per scheme confirming round-trip correctness (lossless, per the lecture's own requirement). This is deliberately a toy, non-file-backed model — no real PAX row groups, no dictionary order-preservation tricks, no actual on-disk page layout — built purely to make each compression scheme's mechanics and its size trade-off visible and testable in isolation, exactly as the lecture introduces each one on slides before any real system's file format (Parquet, ORC) complexity gets layered on.

## Real-world implementation guide
1. Default to a row store (Postgres, MySQL/InnoDB, Oracle) for OLTP-shaped workloads: many small, simple, write-heavy operations that each need a full row. Default to a column-oriented engine (Snowflake, BigQuery, ClickHouse, DuckDB, or Parquet/ORC files queried by a lake engine) for OLAP-shaped workloads: large aggregate queries over a subset of columns across many rows.
2. If you're producing analytical data files yourself (ETL output, data lake exports), prefer Parquet or ORC over a row-oriented format (CSV, JSON lines) the moment downstream consumers run column-subset aggregate queries — you get PAX's column-skipping and compression for free from the file format, not something you have to build.
3. When choosing a row-group/chunk size for a self-managed PAX-style pipeline, remember the lecture's two real defaults (Parquet: ~1M rows; ORC: ~100MB) as starting points, and size for bulk-storage I/O units (e.g., 8MB+ for S3-backed storage), not traditional 4–16KB OLTP page sizes.
4. If you need to sort data to improve compression (RLE, delta encoding), remember the lecture's explicit warning: picking the single best sort column across an entire table is NP-hard, because sorting for one column's compressibility can hurt another's — pick the column your heaviest, most frequent queries filter or aggregate on, not whichever compresses "best" in isolation.
5. Don't reach for dictionary encoding only as a size-reduction trick — its real power is rewriting range/prefix query predicates against the (much smaller) dictionary first, then scanning the compressed column as fast integer comparisons; this only pays off if you keep the dictionary sorted/order-preserving.
6. If you're evaluating or tuning a columnar system in production, ask specifically which of these techniques (RLE, bit-packing/patching, bitmap, delta, dictionary) it applies per column and whether it chooses automatically per column's cardinality/distribution — most real systems (this lecture's own framing) pick per-column, not per-table.

Checklist for this week:
- [ ] Run `Examples/Lecture6-columnar-compression.py` and verify each scheme's round-trip (`assert`) passes, then try feeding it an *unsorted* version of the `is_dead` example to confirm RLE can make output bigger than the input, exactly as the lecture warns.
- [ ] Open an actual Parquet file (e.g. via `pyarrow` or `duckdb`) from any of your own work data and inspect its row-group count/size and per-column encoding (dictionary vs. plain vs. RLE) to connect this lecture's vocabulary to a real file on disk.
- [ ] Before Lecture 7, review hash table basics, since the next lecture (hash tables, with a YugabyteDB guest talk) picks up how OLTP/OLAP data actually flows between systems.

## What the source doesn't tell you — community perspective (web, 2024–2026)
- **DuckDB's own documentation frames its "vectorized, columnar" execution engine as a direct, modern production instance of exactly this lecture's DSM/PAX ideas**, applying compression and operating on compressed vectors of data per column rather than row-at-a-time — confirming that the "operate on compressed data directly" goal the lecture describes in the abstract (59:38–1:00:47) is an actual, widely-used engineering target in a popular embedded OLAP engine, not just a lecture aspiration. *(Source: DuckDB documentation, "Vectorized Query Execution.")*
- **Apache Parquet's own format documentation confirms the PAX structure point-for-point**: files are split into row groups, each row group stores column chunks (one per column), and each column chunk carries its own encoding/compression metadata — including the exact "dictionary encoding, RLE, bit-packing" trio this lecture covers as Parquet's actual, named encodings (`PLAIN_DICTIONARY`, `RLE`, `BIT_PACKED`/newer `DELTA_BINARY_PACKED`). This is strong direct confirmation that the lecture's compression catalog maps to real, shipped encodings rather than being an academic simplification. *(Source: Apache Parquet format documentation, "Encodings.")*
- **ClickHouse's documentation on its MergeTree family explicitly recommends ordering/sorting the primary key by low-cardinality, highly-compressible columns first** — a production-system instantiation of the lecture's own point that sort order drives RLE/delta compressibility, and an implicit acknowledgment of the same NP-hard "which column do I sort by" trade-off Pavlo names, resolved in practice by heuristics (sort by your most common filter columns, lowest cardinality first) rather than an optimal solution. *(Source: ClickHouse documentation, "MergeTree table engine" § choosing a primary key.)*

## Deeper commentary — how this applies to your setup specifically
Your Oracle/MongoDB background means your instinctive mental model of "a table's storage" is NSM — Oracle's default heap-organized tables and MongoDB's per-document BSON storage are both fundamentally row/document-oriented, exactly the architecture this lecture frames as the OLTP-optimized baseline. The most directly actionable translation: if your Spring Boot services ever export data for analytics (reporting pipelines, data warehouse loads, BI dashboards feeding off an Oracle extract), the moment that export format is CSV or row-oriented JSON instead of Parquet/ORC, you are deliberately throwing away the column-skipping and compression wins this lecture spends an hour justifying — a one-line change (write Parquet instead of CSV, e.g. via Spark, Pandas, or a JDBC-to-Parquet tool) can be a multi-x read-performance and storage-cost win for the exact same downstream BI query shape Pavlo describes (the Australian telco example: query time dropping from days to minutes after switching to a column store). Given your first-principles preference, the dictionary-encoding mechanism is worth internalizing as the clearest bridge between "SQL `LIKE`/`BETWEEN` predicates" (which you already reason about daily in Oracle) and "how a column store actually executes that predicate without ever materializing the original strings" — a concrete, reusable mental model for evaluating any OLAP tool's query-pushdown claims going forward.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run and verify `Examples/Lecture6-columnar-compression.py`'s round-trip assertions, then try the "unsorted RLE blows up" experiment described above.
- [ ] Inspect a real Parquet file's row-group/column-chunk structure (via `pyarrow`/`duckdb`) to connect PAX's abstract description to an actual file layout.
- [ ] If you export data from an Oracle/Mongo-backed service for analytics, check whether the export is row-oriented (CSV/JSON) or columnar (Parquet/ORC) — and connect that choice directly to the I/O-waste argument from this lecture (Section 4 above).

## Questions / things to decide for your own vault
- Whether to build a second worked example later (once indexes/B+Trees are covered) comparing a simple PAX-row-group reconstruction cost against pure DSM reconstruction cost, now that both are explained.
- Whether to track, per OLAP tool you evaluate at work, which of this lecture's five named compression schemes it actually exposes/chooses automatically — this lecture gives the exact vocabulary to ask vendors this question precisely.

## Practice
- Exercises: [[Lecture 6 - Exercises]] · Answers: [[Lecture 6 - Exercises - Answers]]
- Quiz: [[Lecture 6 - Quiz]] · Answers: [[Lecture 6 - Quiz - Answers]]
- First-principles assignments: [[Lecture 6 - First-Principles Assignments]] · Answers: [[Lecture 6 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture6`

## Sources (external, beyond the original material)
- [DuckDB documentation — Vectorized Query Execution](https://duckdb.org/docs/) — modern production example of columnar, compressed, vectorized execution
- [Apache Parquet format documentation — Encodings](https://parquet.apache.org/docs/file-format/data-pages/encodings/) — dictionary encoding, RLE, bit-packing as shipped, named Parquet encodings
- [ClickHouse documentation — MergeTree table engine, choosing a primary key](https://clickhouse.com/docs/engines/table-engines/mergetree-family/mergetree) — sort-order guidance for compressibility, mirroring the lecture's NP-hard sort-order trade-off
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official schedule, slides, notes

## Footnotes
[^1]: Ailamaki, Natassa; DeWitt, David J.; Hill, Mark D.; Skounakis, Marios. "Weaving Relations for Cache Performance" (the PAX paper), VLDB 2001 — referenced by Pavlo as the origin of the PAX hybrid storage model, discussed at ~39:09–39:50.
[^2]: The Data Allegro / Microsoft Parallel Data Warehouse story (tuple-ID-embedded column store rebuilt from scratch after a ~$200M acquisition), discussed at ~33:06–33:37, with David DeWitt's role as the engineer brought in to replace it.
[^3]: Jim Gray / Edgar "Ted" Codd and the 1993 coining of "OLAP," discussed at ~12:24–13:18, including the Computerworld retraction after Codd's paid consulting relationship with Arbor Software was revealed.

## Claude's pick — what I'd flag as most important
- The single most reusable idea: columnar layout is a *precondition* for strong compression, not an independent add-on — splitting data by column is what manufactures the domain-uniformity that RLE, bit-packing, bitmap, and delta encoding all silently assume (see the first-principles breakdown above).
- The PAX revelation — that "pretty much every real column store" (Parquet, ORC, Snowflake, Databricks) is actually a row-group/column-chunk hybrid, not pure DSM — is the single fact most likely to correct a wrong mental model you'd otherwise carry into every OLAP tool you touch professionally.
- The dictionary-encoding mechanism (keep the dictionary sorted, rewrite range predicates against it, scan the column as integers) is the cleanest concrete bridge this lecture offers between "SQL predicates you already understand" and "how a column store executes them without ever materializing the original data."

## Related
- Previous: [[Lecture 5 - Log-Structured Database Storage]]
- Next: [[Lecture 7 - Database Hash Tables]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
