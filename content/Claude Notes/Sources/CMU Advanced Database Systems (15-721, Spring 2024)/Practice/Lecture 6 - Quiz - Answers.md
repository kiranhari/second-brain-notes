---
title: "Lecture 6 — Quiz — Answers"
tags: [book-notes, course-notes, quiz-answers]
---

# Lecture 6 — Quiz — Answers
Quiz: [[Lecture 6 - Quiz]]. Back to the unit note: [[Lecture 6 - Vectorized Query Execution Using SIMD]].

## Medium

**M1. Correct: A.** SIMD = Single Instruction, Multiple Data, tracing back to Flynn's taxonomy from the 1960s (per the lecture's Section 3). B and D invent incorrect expansions of the acronym. C's decade (1980s) is wrong — the taxonomy itself is 1960s, even though practical hardware came decades later.

**M2. Correct: B.** Vertical vectorization lines up corresponding lanes across two or more registers and operates across them — the technique the lecture says databases mostly rely on, since one lane maps naturally to one tuple. A describes horizontal vectorization instead (reduction within one register). C describes ordinary core-level/task parallelism, not SIMD. D is a storage-layout decision unrelated to vectorization technique.

**M3. Correct: C.** AVX-512's headline feature, per the lecture, is dedicated predicate/permutation mask registers letting the database specify exactly which lanes an operation applies to — previously, masking had to be emulated with a separate general-purpose register. A is wrong — floating point support existed in earlier extensions too. B is false; AVX-512 is x86-specific. D is unrelated — AVX-512 is about per-core SIMD width, not multi-core scheduling.

**M4. Correct: B.** `restrict`/`__restrict` tells the compiler a pointer is the only reference to its memory region for the pointer's lifetime in that function, removing the aliasing uncertainty that otherwise blocks auto-vectorization (Section 6). A, C, and D all describe things `restrict` does not do — it has nothing to do with selecting an ISA, loop unrolling count, or bounds checking.

**M5. Correct: B.** Downclocking is the CPU reducing its own clock speed in response to running AVX-512 ("heavy") instructions, which can make overall execution slower despite doing more per instruction (Section 8). A, C, and D all describe unrelated or fabricated mechanisms.

**M6. Correct: B.** Compress packs only the masked-in (surviving) values of a vector densely into the front of an output vector — exactly how a selection vector/position list is produced from a predicate's bitmask (Section 10/11). A describes a different, unrelated bit-width operation. C describes concatenation, not compress. D is storage-layer compression, unrelated to this SIMD primitive.

**M7. Correct: C.** The lecture states Intel fuses off AVX-512 on consumer CPUs specifically to avoid customers perceiving their system as running slower due to downclocking (Section 8, quoted directly in the note). A, B, and D are not reasons given in the lecture.

## Hard

**H1. Correct: B.** The lecture's worked example (Section 6) is exactly this: the compiler cannot prove `x`, `y`, `z` don't alias, so it conservatively refuses to vectorize. A is false — SIMD registers process a fixed-size chunk per instruction regardless of total array size (the loop just iterates more). C is false — addition is one of the most basic SIMD-supported operations. D is a fabricated constraint not mentioned in the lecture.

**H2. Correct: A.** Selective load reads from contiguous memory, skipping (not advancing past) masked-out positions as it writes into a destination vector; gather reads from arbitrary, index-vector-specified memory offsets into one output vector (Section 10). B, C, and D are all incorrect characterizations — type restriction, horizontal/vertical labeling, and "no difference" are all wrong per the lecture's definitions.

**H3. Correct: B.** The lecture explains that in vertical hash-table probing, non-matching lanes need to advance to the next slot in their probe chain, and a real implementation tracks per-lane position and ideally refills resolved (matched) lanes with fresh keys to avoid wasting capacity on already-resolved lanes (Section 15, tying to the refill-algorithm discussion in Section 14). A, C, and D are fabricated mechanisms not discussed in the lecture; branch misprediction specifically is a different phenomenon (Lecture 4) not invoked here.

**H4. Correct: A.** This is a direct application of Amdahl's Law: the full-query speedup is bounded by what fraction of total time is actually spent in the vectorized operation, which the lecture states explicitly (Section 12). B overstates the downclocking effect as applying universally and erasing all gains, which isn't what the lecture claims (downclocking explains specific query regressions, not the general full-query-vs-isolated gap). C and D are not mentioned in the lecture and not consistent with its framing.

**H5. Correct: B.** ROF relaxes full, uninterrupted operator fusion by inserting deliberate staging/buffering breakpoints, so expensive downstream stages only run once a batch is filled with genuinely live tuples (Section 13). A, C, and D mischaracterize what's being relaxed — correctness, cache-fit requirements, and SIMD usage are all unrelated to ROF's actual mechanism as described.

**H6. Correct: B.** The lecture explains that because probe-key processing order shifts depending on which SIMD lanes resolve (match) first, the resulting output order isn't guaranteed stable across runs, even though hashing itself and the data are identical (Section 15). A, C, and D are fabricated mechanisms not discussed in the lecture.

**H7. Correct: B.** The lecture explicitly warns that a team avoiding AVX-512 directly can still be bitten if a linked third-party library gets auto-vectorized to AVX-512 underneath it (Section 8/17), since the final compiled binary's instruction mix isn't fully controlled by the team's own code alone. A, C, and D are fabricated and not discussed in the lecture.

## Very Hard

**V1. Correct: B.** The lecture's own TPC-H evidence (Section 14) shows prefetching helping significantly for Q19 (which decomposes into substages, e.g., involving a join with irregular access patterns) but barely helping for Q1 (high selectivity, little data discarded, no natural staging benefit) — selectivity alone (e.g., "50%") isn't the deciding factor; what matters is whether the pipeline's access pattern is irregular enough (typically via a join or similar structure) for prefetching to have something useful to predict. A, C, and D all overstate or mischaracterize prefetching's behavior relative to what the lecture actually shows.

**V2. Correct: B.** This matches the lecture's own explanation (via the assigned reading's footnote) for Q3/Q9/Q18: AVX-512 downclocking caused the CPU's reduced clock speed to outweigh the benefit of executing fewer instructions, producing a net slowdown despite the lower instruction count (Section 7/8). A assumes a false universal rule the lecture explicitly contradicts with real data. C and D are fabricated explanations not supported by the lecture.

**V3. Correct: B.** Partial refill requires tracking, per lane, exactly which positions still need filling as dead lanes get spilled to the next operator for replacement — genuinely more bookkeeping than buffered refill's simpler "don't overwrite what's already staged" approach (Section 14). The lecture states AVX-512's larger register file (more available registers than earlier extensions) makes this kind of fine-grained, per-lane tracking more tractable than it would have been on hardware with fewer SIMD/mask registers. A reverses which algorithm is more intensive and overstates what register width alone solves. C and D are incorrect — buffered refill does not inherently require scatter/gather, and the two algorithms are not equally intensive per the lecture's own framing.

**V4. Correct: B.** The lecture explicitly notes horizontal's drawback: hash-table slots aren't guaranteed to be fully occupied (e.g., 2 of 4 keys populated), so lane utilization during a horizontal comparison is not guaranteed full either — both approaches can suffer underutilization, just via different mechanisms (empty slot entries for horizontal; lanes resolving at different times for vertical) (Section 15). A is false — horizontal is presented as a real, implemented, benchmarked approach in the cited paper. C overstates vertical's refill mechanism as a complete fix (it mitigates, not eliminates, underutilization, and adds its own bookkeeping cost). D ignores lane utilization entirely, contradicting the lecture's own framing of it as a real factor.

**V5. Correct: A.** The lecture explicitly names these three assumptions (32-bit values, 32-bit pointers, everything fitting in L3 cache) as the reason the 2015 Columbia paper is no longer assigned reading, since they don't hold for real modern workloads (Section 16). B, C, and D are fabricated assumptions not attributed to that paper in the lecture.

**V6. Correct: B.** Lane underutilization's cost scales with how much expensive downstream work dead lanes get carried into — moderate-to-low selectivity (so a meaningful fraction of lanes go dead) combined with a costly aggregation step (so carrying dead lanes into it wastes real compute) is exactly the scenario the lecture's own worked example (`SELECT COUNT(*) ... WHERE age > 20`, Section 13) illustrates. A describes a case where the comparison itself, not aggregation, would dominate, and doesn't match the lecture's framing of the underutilization problem. C is backwards — 100% selectivity means no dead lanes at all, hence no underutilization. D is false; the lecture ties underutilization directly to predicate selectivity, not merely batch size.

**V7. Correct: B.** This is the most defensible inference strictly from what the lecture states: AMD's dual-256-bit-register approach reportedly avoids downclocking, but the lecture notes this "may not deliver the same raw advantage AVX-512 could theoretically provide" on hardware with genuinely native 512-bit execution units — a nuanced tradeoff, not a strict win or loss in either direction. A and C overstate the comparison as absolute in one direction; D denies a tradeoff the lecture explicitly describes.
