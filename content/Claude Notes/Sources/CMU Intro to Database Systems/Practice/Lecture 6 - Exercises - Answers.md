---
title: "Lecture 6 - Exercises - Answers"
tags: [exercises, cmu-db, lecture6, answers]
---

# Lecture 6 — Exercises — Answers

1. **OLTP**: ingesting/updating small amounts of data per operation, many operations, typically write-heavy with simple queries (point lookups/updates). **OLAP**: running aggregate analytical queries over large amounts of existing data, typically read-heavy with complex queries (joins, aggregations, window functions). **HTAP**: attempting both fast ingestion and fast analytics on the same live data simultaneously — the "holy grail," often hit-or-miss since a system optimized for both rarely beats dedicated systems at either.

2. OLTP: "get the latest revision for a given page by page ID" — touches the `page` table (index lookup on page ID) and `revision` table (latest row for that page). OLAP: "count logins whose hostname ends in `.gov`" — touches the `user` table's hostname and last-login columns across *all* rows, with no usable index on a specific key.

3. Because NSM stores all of a tuple's attributes contiguously in a page, scanning for matches on one attribute (hostname) forces every other attribute of that tuple (username, password hash, etc.) to be read into memory as well, even though the query never uses them — roughly half the bytes fetched in the lecture's example were unused. OLTP lookups don't suffer this because they typically need the *entire* tuple anyway, so nothing is wasted.

4. DSM stores each column's values contiguously across tuples instead of each tuple's attributes contiguously. It solves NSM's wasted-I/O problem for analytical queries (only the needed columns are fetched). It introduces a write-amplification problem: inserting one tuple now requires writing to as many separate column pages as the tuple has attributes.

5. Embedding tuple IDs in column values (as Data Allegro did) requires maintaining a separate index to map IDs back to positions, defeating much of the simplicity/speed benefit and adding real overhead — and it was abandoned in practice (the $200M Microsoft acquisition that was rebuilt from scratch). The lecture recommends fixed-length offset arithmetic instead: because every value in a column array has the same width, offset N in one column directly corresponds to offset N in every other column, with no separate index needed — but this only works if every value is fixed-length (hence why variable-length strings need dictionary encoding to become fixed-length codes).

6. PAX (Partition Attributes Across) horizontally partitions a table into row groups, then stores data column-by-column (column chunks) *within* each row group. This gives DSM's column-skipping within a row group while keeping one tuple's full data close together (within the same row group), making row reconstruction cheaper than pure DSM. Pavlo's claim is that essentially every real-world system marketed as a "column store" (Parquet, ORC, Snowflake, Databricks, etc.) actually implements this hybrid, not pure DSM.

7. The four properties: (1) fixed-length output, so offset arithmetic still works; (2) support for postponing decompression, ideally running query predicates directly on compressed data; (3) lossless only — compression must be bit-for-bit reversible, with lossy compression only done at explicit user request; (4) (implicitly) a granularity choice (block/tuple/attribute/columnar) appropriate to the workload. Variable-length output is a problem because columnar storage relies on being able to jump directly to offset N within a column array — variable-length compressed values break that arithmetic and force falling back to an index.

8. RLE replaces a repeated value with a `(value, start-offset, run-length)` triplet. It fails (makes output larger) when values alternate rapidly instead of clustering in runs — e.g., no/yes/no/yes/no/yes, where every "run" has length 1, so you pay triplet overhead for every single value instead of saving anything.

9. Bit-packing stores only the number of bits a column's typical values actually need (e.g., 8 bits instead of a declared 32-bit int), discarding unused high-order bits. Patching reserves a sentinel bit pattern (e.g., all-ones) meaning "look up the real value in a side patch table" for the rare outlier that doesn't fit the narrow width. Widening every value to fit the outlier would waste space for every normal value just to accommodate rare exceptions — exactly the "wasted 24 bits per value" problem bit-packing exists to fix in the first place.

10. Dictionary encoding replaces frequently-recurring values (often strings) with small fixed-length integer codes, backed by a two-way dictionary (code→value and value→code). Keeping the dictionary sorted by original value means a range/prefix predicate on the original string (e.g., `LIKE 'and%'`) can be translated into a numeric code range against the (much smaller) dictionary, and then the actual column scan becomes a fast integer `BETWEEN` comparison — without ever decompressing the column unless the original string value itself must be returned.
