# Lecture 3 — Quiz — Answers

Related note: [[Lecture 3 - Database Storage Files Pages Tuples]] · Questions: [[Lecture 3 - Quiz]]

## Medium

**M1. Answer: B** — The disk-oriented architecture assumption requires the relevant page to be staged from disk into volatile memory before any read/write can occur (§1). (A) indexing is a separate concern; (C) the page directory may already be resident and doesn't need rebuilding for a normal read; (D) flushing the buffer pool is the opposite operation (writing memory back to disk).

**M2. Answer: C** — The hardware page (typically 4KB) is the smallest atomic write unit a storage device guarantees (§5). (A) and (B) are higher-level, software-defined page sizes layered on top of the hardware page; (D) a tuple is smaller still but has no atomicity guarantee of its own.

**M3. Answer: B** — A heap file is explicitly defined as an unordered collection of pages where tuples go wherever there's free space (§6). (A) describes a sorted/ISAM file; (C) describes a tree file organization; (D) describes hash-based organization.

**M4. Answer: B** — The slot array grows downward from the header while tuple data grows upward from the bottom of the page, meeting in the middle when full (§9). (A), (C), (D) name real page/tuple components but not the two regions that grow toward each other.

**M5. Answer: C** — A Record ID is a logical identifier for a tuple's physical location, typically (page ID, slot number) (§9). (A) is the application-level primary key, a different concept; (B) and (D) are stored elsewhere (tuple header / page header), not encoded in the RID itself.

**M6. Answer: B** — The null bitmap is sized uniformly per tuple regardless of which specific columns are actually nullable, because it's simpler than conditional per-column checking (§12). (A) is false — this is an implementation choice, not an SQL standard requirement; (C) and (D) are unrelated/false claims.

## Hard

**H1. Answer: B** — Given (int32 @ offset 0, int64 @ offset 4, int16 @ offset 12, char[6] @ offset 14) with no padding, the int64 starts at byte offset 4, which is not a multiple of 8 — so it straddles a 64-bit word boundary (§10's exact example: "I have now a 64-bit date or time stamp here and that's going to span two words"). (A) the int32 at offset 0 is naturally aligned; (C) and (D) are incorrect — the problem is specifically the 64-bit value following a 32-bit one without padding.

**H2. Answer: B** — Reserving a sentinel value (e.g. INT32_MIN) for NULL removes that value from the column's usable domain permanently (§12). (A) describes the cost of the explicitly-rejected "per-attribute flag byte" approach, not the sentinel approach; (C) and (D) are false.

**H3. Answer: B** — Larger pages help read-heavy/sequential-scan workloads by amortizing I/O over more useful contiguous tuples; smaller pages limit the write-amplification cost of rewriting an entire page for a one-byte update, which matters more for write-heavy OLTP (§5). (A) and (D) are absolute claims the lecture explicitly contradicts by discussing workload-dependent trade-offs; (C) is unrelated/false.

**H4. Answer: A** — The lecture states most systems (including Postgres's `ctid`) derive the record ID at runtime rather than storing it, while SQLite is the explicit outlier that stores `rowid` and uses it as the de facto primary key (§9). (B), (C), (D) invert or misstate this distinction.

**H5. Answer: B** — Because the slot array is the only indirection layer between a logical reference and a tuple's physical bytes, compaction only needs to update the moved tuple's own slot entry — nothing external changes (§9). (A) a checksum update may happen but isn't the defining metadata change being tested here; (C) and (D) are exactly what the slot-array indirection is designed to avoid.

**H6. Answer: B** — Pavlo states attribute reordering to eliminate padding exists in research literature but isn't used by any system he knows of, since reinterpret-cast-based attribute access is already cheap (resolved at compile time) without it (§10). (A), (C), (D) are false/unsupported claims.

## Very Hard

**VH1. Answer: B** — Once a page holds many values of a single attribute (columnar layout) rather than a few whole rows, a single-value update touches a much smaller fraction of the page's total content proportionally, and larger pages can better amortize scan I/O for analytical queries over that one column — shifting part of the §5 write-amplification calculus even for some write-heavy columnar cases, since the "whole page rewritten per update" cost is spread over many same-typed values rather than a handful of heterogeneous rows (this synthesizes §5 with the lecture's own forward-reference to column stores in §5 and §10). (A) and (D) are absolute/false claims the lecture doesn't support; (C) misstates that column stores can't use pages — they do, just organized differently.

**VH2. Answer: B** — The lecture explicitly notes that if a crashed system's files carry enough self-describing metadata (as in Oracle's self-contained page design), the page directory can be reconstructed by scanning those pages, at the cost of slower recovery — this is the direct trade-off named at ~39:05–39:19 (§6). (A), (C), (D) are false or overstated relative to what the lecture actually claims.

**VH3. Answer: B** — IEEE 754 floating point cannot exactly represent many decimal fractions (0.1 + 0.2 ≠ exactly 0.3 at full precision), per §11's own worked example; at low display precision, the output is rounded for display, masking the fact that the underlying stored bits are not the mathematically exact decimal value. (A), (C), (D) name unrelated failure modes not discussed in this context.

**VH4. Answer: C** — The entire point of the slot-array indirection (§9) is that compaction changes a tuple's raw byte offset within the page but never its logical (page ID, slot number) RID, so any secondary index storing that RID remains valid with zero updates required. (A) is false — many real systems' secondary indexes do store physical-ish pointers (RIDs); (B) and (D) describe unnecessarily expensive approaches the slot-array design specifically avoids.

**VH5. Answer: B** — The stored inline prefix (§13, German strings) only covers the beginning of the value; checking a suffix condition requires bytes from the end of the value, which are only available by following the overflow pointer and reading the full stored value — the prefix optimization provides no shortcut for that access pattern. (A), (C), (D) are false/unsupported claims about how the technique works.
