---
title: "Lecture 5 - Quiz - Answers"
tags: [practice, quiz, answers, cmu-adb, lecture5]
---

# Lecture 5 — Quiz — Answers

Questions: [[Lecture 5 - Quiz]]

## Medium

**M1.** **B. Intra-operator (horizontal) parallelism.** The lecture explicitly calls this the far more common of the two intra-query types (Section 4); inter-operator/pipeline parallelism (A) is described as comparatively rare in general OLAP plans. C and D are different parallelism categories entirely (inter-query parallelism is across queries, not within one; "adaptive query parallelism" isn't a term the lecture uses).

**M2.** **B.** An operator instance is one of several independent copies of an operator running the same computation on different data chunks (e.g., one scan instance per Parquet file partition), per Section 4. A describes caching, which isn't discussed here; C describes a catalog entry, not an instance; D is a fabricated scenario.

**M3.** **C.** Gather combines results from multiple workers into a single output stream (Section 6) — the most common exchange variant. A describes distribute; B describes repartition; D describes the (separately discussed) full plan-restart adaptivity, unrelated to exchange taxonomy.

**M4.** **B.** Velox explicitly lacks a query optimizer, SQL parser, and metadata catalog (Section 8) — "it literally is just the execution engine." A, C, and D are all things Velox *does* provide (pre-compiled primitives, Arrow compatibility, connectors).

**M5.** **B.** Late materialization passes up only what's strictly needed (e.g., a tuple ID), fetching more later on demand (Section 9). A describes early materialization. C is fabricated. D is wrong — late materialization is specifically what column stores favor, not a row-store-only technique.

**M6.** **C. Apache Arrow.** Directly stated across Sections 8 and 10 as the lecture's and course's own preferred internal representation. Parquet/ORC (B) are on-disk formats discussed as the contrast case; Protobuf (A) and Thrift (D) are mentioned only as the kind of serialization Arrow's zero-copy design is trying to avoid.

**M7.** **B. Repartition, which they call "shuffle."** Explicitly named in Section 6 — BigQuery, Databricks, and Hadoop/MapReduce-lineage systems all call their repartition-style exchange "shuffle." A, C, and D invent terminology not used in the lecture.

## Hard

**H1.** **B.** Pavlo states plainly that in the last few years "things have flipped" — the CPU is now often the bottleneck, not the network, especially within a rack (Section 2). A is the opposite of what's said; C and D mischaracterize or evade the actual answer given.

**H2.** **B.** The 12-divergent-substring-implementations survey finding is the concrete motivation given in the lecture (Section 8), straight from the Velox paper. A, C, and D are not mentioned in the lecture at all.

**H3.** **B.** Arrow optimizes for sequential scan/vectorized processing, while Parquet/ORC also support efficient random access to an arbitrary offset without full decode (Section 10) — this is the explicit tradeoff named. A, C, and D misstate basic facts about these formats (Arrow supports many types; both Arrow and Parquet/ORC are columnar; none require a GPU).

**H4.** **B.** The size and a fixed-length prefix are always stored inline, regardless of string length — only the remainder (for long strings) requires a pointer to the blob region (Section 11). A is wrong (size is always stored); C is only true for short strings, not long ones; D (checksum) is not part of this scheme per the lecture.

**H5.** **B.** Each node typically requires a virtual-function-table lookup, and this indirection repeats per tuple across potentially billions of rows (Section 14) — this is Pavlo's detailed answer to a student's direct "why is it slow" question. A, C, and D are not claims made in the lecture.

**H6.** **B.** Velox's default path flattens the expression tree and dispatches to pre-compiled, type-specialized functions invoked per batch, without necessarily invoking a full C++ compiler (that's the separate, experimental path) — Section 14. A contradicts the lecture's explicit point that Velox is *not* like BusTub's naive tree walk; C describes only the experimental branch, not the default; D is fabricated.

## Very Hard

**VH1.** **B.** This lecture introduces exchange operators purely as a parallelism/collection mechanism; nothing in the lecture ties them exclusively to push-based execution, and the worked R⋈S example (Section 5) doesn't depend on which control-flow direction is used. A, C, and D all assert a false exclusive linkage the lecture never makes.

**VH2.** **B.** Repartition is specifically motivated by the need to rebalance when cardinality estimates are wrong and data is skewed, potentially changing the number of downstream workers (Section 6's shuffle/skew discussion). A, C, and D describe scenarios with no plausible skew or rebalancing need at all.

**VH3.** **B.** Materialization timing (what data moves) and internal representation (how it's encoded) are explicitly separate design axes in the lecture's own structure (Sections 9 and 10 are presented as distinct topics) — a system could combine either materialization choice with either encoding choice. A conflates two genuinely separate decisions; C and D invent false dependencies between them.

**VH4.** **A.** The lecture reports Velox's own benchmarked numbers: an order-of-magnitude difference from the ASCII fast path on some string functions, plus another ~25-40% from buffer reuse (Section 16) — these are the lecture's own cited, non-trivial figures, directly refuting "small cost." B, C, and D misstate what the lecture actually claims (it's about performance, not correctness).

**VH5.** **B.** Expression compilation (Gandiva, Velox's default) can coexist with an otherwise fully interpreted engine; holistic query compilation (deferred to next week) would instead compile the entire query plan's control flow — this distinction is explicitly drawn when a student asks exactly this question (Section 14). A, C, and D are not supported by the lecture.

**VH6.** **B.** Velox's concrete fast paths are narrow-scope instances of the general adaptive-execution principle (make runtime decisions based on observed data), explicitly positioned by the lecture as short of the full plan-level adaptivity (abort-and-restart) it defers to later lectures (Sections 15-16). A, C, and D misstate the relationship the lecture actually draws.
