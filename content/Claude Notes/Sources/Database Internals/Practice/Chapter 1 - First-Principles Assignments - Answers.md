---
title: "Chapter 1 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 1 — First-Principles Assignments — Answers

Model answers for [[Chapter 1 - First-Principles Assignments]].

### Assignment 1 — Column-oriented storage for analytics
1. **Restate:** grouping same-typed values together on disk helps when a query touches a few fields across many records, instead of whole records across few.
2. **Assumption:** that the query mostly reads a small subset of fields per record and scans a large number of records — not every "analytical" query actually does this (e.g., "show me these 10 full customer records" is analytics-adjacent but is a whole-record access).
3. **Ground truths:** block-granularity I/O (whatever is stored adjacent to your target data is fetched "for free" alongside it), SIMD requiring same-typed values to be contiguous to vectorize over, and type-homogeneous compression being more effective than mixed-type compression.
4. **Rebuild:** if your access pattern reads a narrow slice of fields across many rows, physically grouping those fields together means the disk only has to deliver what you actually use, the CPU can process many values per instruction, and the bytes compress tighter because they share a type — three independent, hardware-grounded wins that compound.
5. **Boundary:** a dashboard that shows "the last 20 full customer support tickets, every field" is nominally "analytics" (used for review/analysis) but is actually a whole-record access pattern — column storage would force reassembling full rows from many separate column files, which can be slower than a row-oriented fetch. The claim's actual trigger is access pattern, not the label "analytics."

### Assignment 2 — "In-memory DB ≈ disk DB with a big cache"
1. **Counter-claim:** even with everything cached, an in-memory-native engine still avoids costs a disk-oriented engine can't, so the two are not equivalent.
2. **Assumption behind the original claim:** that "data happens to live in RAM" is the only thing that matters for performance, treating memory purely as a location rather than also as a different programming and layout model.
3. **Ground truths:** a disk-oriented engine's on-disk format still has to support serialization/deserialization, pointer indirection via offsets (not real pointers), and fixed page/block structure designed for the disk's access granularity — all of that overhead persists even when the bytes happen to be sitting in RAM, because the *format* hasn't changed, only its location.
4. **Rebuild:** performance isn't determined by "is this byte on a physical disk or in RAM" alone — it's determined by whether the data structures and layout were designed assuming disk constraints (seek cost, block granularity, offset-based references) or memory constraints (real pointers, flexible-sized allocations). Caching disk-format pages in RAM keeps the disk-shaped overhead; it doesn't remove it.
5. **Boundary:** if the "disk-based" engine's page format is simple enough (e.g., fixed-size records, no complex serialization, direct in-page pointers once loaded) and the working set is fully and permanently resident, the practical performance gap narrows substantially — the counter-claim is strongest when the on-disk format is complex (variable-size records, heavy serialization), and weakest when it's already close to a memory-native layout.

### Assignment 3 — Indirection vs. direct offsets, generalized
1. **Restate:** indirection through the primary key is the better general default for secondary indexes.
2. **Assumption:** that records move often enough (updates, compaction, defragmentation) that the cost of updating every secondary index on each move exceeds the cost of one extra lookup per read.
3. **Ground truths:** each physical record move requires an index update proportional to the number of indexes referencing it directly; each indirected read requires exactly one additional seek, regardless of how many total secondary indexes exist; disk seeks and index-page writes are both real, non-negligible costs, not free operations.
4. **Rebuild:** the total cost of direct offsets scales with (writes/moves × number of secondary indexes), while the total cost of indirection scales with (reads × one extra lookup) — whichever term dominates your actual read/write ratio and index count should determine the design, not a universal rule.
5. **Boundary:** a read-dominated workload with very few secondary indexes (say, one) and records that almost never move (append-only, immutable storage) flips the math — the per-read indirection cost is paid constantly, while the per-move update cost is paid rarely or never, so direct offsets win. This is exactly why the "always use indirection" framing in the restated claim is too strong — the book itself frames it as workload-dependent, not universal.
