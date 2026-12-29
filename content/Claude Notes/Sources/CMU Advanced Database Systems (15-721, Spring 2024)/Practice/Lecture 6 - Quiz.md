---
title: "Lecture 6 — Quiz"
tags: [book-notes, course-notes, quiz]
---

# Lecture 6 — Quiz
No answers here — see [[Lecture 6 - Quiz - Answers]]. Back to the unit note: [[Lecture 6 - Vectorized Query Execution Using SIMD]].

## Medium

**M1.** What does SIMD stand for, and which decade's theoretical classification (Flynn's taxonomy) does the term trace back to?
A. Single Instruction Multiple Data; 1960s
B. Sequential Instruction Multiple Data; 1970s
C. Single Instruction Multiple Device; 1980s
D. Simultaneous Instruction Multiple Data; 1960s

**M2.** Which of the following best describes "vertical vectorization," the technique the lecture says databases mostly rely on?
A. Reducing all elements within a single SIMD register down to one scalar output
B. Lining up two or more SIMD registers lane-for-lane and operating across corresponding lanes to produce a new vector
C. Running separate scalar instructions on each core in parallel
D. Converting a column-store table into a row-store table before applying SIMD

**M3.** According to the lecture, what is the headline new capability AVX-512 added relative to prior x86 SIMD extensions like SSE and AVX2?
A. Support for floating-point numbers for the first time
B. The ability to run on ARM processors
C. Dedicated predicate/permutation mask registers for per-lane operation control
D. Automatic multi-threading across cores

**M4.** What problem does the C99 `restrict` keyword (or `__restrict` in C++) solve for auto-vectorization?
A. It tells the compiler which SIMD instruction set to target
B. It tells the compiler that a pointer is the only reference to its memory region, removing aliasing uncertainty
C. It forces the compiler to unroll loops four times
D. It disables bounds checking on array accesses

**M5.** What is AVX-512 downclocking?
A. A technique for reducing memory bandwidth usage during SIMD operations
B. The CPU reducing its own clock speed when running AVX-512 ("heavy") instructions, sometimes slowing overall execution
C. A compiler optimization that lowers instruction count at the cost of register width
D. The process of converting AVX-512 code back to scalar code at runtime

**M6.** In the lecture's SIMD primitive vocabulary, what does "compress" do?
A. Reduces the bit-width of values to save memory
B. Packs only the masked-in values of a vector densely into the front of an output vector
C. Combines two vectors into one by concatenation
D. Applies lossless compression to a column before storage

**M7.** Why does Intel reportedly fuse off AVX-512 entirely on consumer-grade CPUs, per the lecture?
A. To save manufacturing cost
B. Because consumer software never needs floating-point SIMD
C. To avoid customers perceiving their system as running slower due to downclocking
D. Because consumer CPUs lack the register space for 512-bit operations

## Hard

**H1.** A developer writes a tight loop computing `z[i] = x[i] + y[i]` for `i` in `0..n` and expects the compiler to auto-vectorize it, but inspecting the generated assembly shows no SIMD instructions were emitted. Which of the following is the most likely root cause, per the lecture's discussion?
A. The array `n` is too large for any SIMD register
B. The compiler cannot prove `x`, `y`, and `z` don't alias in memory
C. Addition is not a supported SIMD operation
D. The loop index `i` must be a 64-bit integer for vectorization to apply

**H2.** The lecture distinguishes "selective load" from "gather." What is the key structural difference between them?
A. Selective load reads from contiguous memory (skipping masked-out positions as it advances); gather reads from arbitrary, index-specified memory offsets
B. Selective load only works on integers; gather only works on floats
C. Gather is horizontal vectorization; selective load is vertical vectorization
D. There is no real difference — they are two names for the same instruction

**H3.** In the vertical approach to vectorized hash-table probing, why can't an operator simply discard a SIMD lane the moment its key fails to match at the current slot?
A. SIMD registers cannot have any lane set to an "empty" state
B. Because probing must track, per lane, which hash-table position each still-unmatched key needs to check next, and ideally refill resolved lanes with fresh keys to avoid wasting lane capacity
C. Discarding a lane requires a full pipeline flush, same as a branch misprediction
D. The hash function itself prevents partial lane updates

**H4.** The lecture's full-query benchmark showed hashing with AVX-512 giving up to a 2.3x improvement in isolation, but a much smaller improvement when embedded in a complete query. What principle explains this gap?
A. Amdahl's Law — the speedup is bounded by what fraction of total query time is spent in the vectorized code path
B. AVX-512 downclocking erases all gains once a full query runs
C. The query optimizer disables vectorization for complete queries
D. Isolated benchmarks use a different, faster CPU than production

**H5.** What specifically does Relaxed Operator Fusion (ROF) relax, relative to the holistic operator fusion approach associated with HyPer?
A. It relaxes correctness guarantees to gain speed
B. It inserts deliberate staging/buffering breakpoints inside an otherwise fully-fused pipeline, rather than fusing every operator into one uninterrupted loop
C. It relaxes the requirement that data fit in CPU cache
D. It removes SIMD vectorization from the pipeline entirely to simplify fusion

**H6.** Why does the lecture say vectorized hash-table probing can produce non-deterministic output row ordering across repeated runs on identical data?
A. Hash functions themselves are randomized per run
B. Probe-key processing order shifts depending on which SIMD lanes resolve (match) first, changing the order results are produced in
C. SIMD registers are cleared between runs in a random order
D. The CPU's branch predictor affects which rows are returned

**H7.** According to the lecture, why might a team that carefully restricts their own code to AVX2 intrinsics still unexpectedly experience AVX-512 downclocking in production?
A. AVX2 intrinsics are automatically upgraded to AVX-512 by the CPU
B. A linked third-party library could get auto-vectorized to AVX-512 without the team's awareness
C. The operating system forces AVX-512 for all system calls
D. AVX2 and AVX-512 share the same downclocking circuitry regardless of which is used

## Very Hard

**V1.** Consider a query with a predicate of roughly 50% selectivity, run on a system using Relaxed Operator Fusion with vectorized sub-stages. Which combination of this lecture's concepts best predicts whether software prefetching (enabled by ROF's staging breakpoints) will help meaningfully?
A. Prefetching always helps equally regardless of selectivity, since it's a memory-level optimization independent of predicate outcomes
B. Prefetching helps most when the pipeline decomposes into substages (e.g., involves a join) with irregular access patterns, and tends to help less for a simple, high-selectivity scan with no join, independent of the 50% figure alone
C. Prefetching only matters for AVX-512 code, never for AVX2
D. Prefetching is irrelevant whenever ROF is used, since ROF's buffering already eliminates all memory stalls

**V2.** A system auto-vectorizes a filter primitive and the resulting code runs *slower* than the unvectorized scalar version, despite having fewer total instructions executed. Based on the lecture's TPC-H Q3/Q9/Q18 discussion, which explanation is most consistent with the evidence presented?
A. Fewer instructions always implies faster execution, so this result must indicate a measurement error
B. The auto-vectorized code likely triggered AVX-512 downclocking, and the resulting reduced clock speed outweighed the benefit of executing fewer instructions
C. The scalar version must have been using a faster memory allocator
D. Auto-vectorized code is always incorrect and silently produces wrong results, which appear as a performance anomaly

**V3.** Between the "buffered refill" and "partial refill" vector-refill algorithms, which is more bookkeeping-intensive, and what resource constraint from an *earlier* database-systems era made partial refill more practical to implement on AVX-512-era hardware than on hardware with fewer SIMD registers?
A. Buffered refill is more intensive; AVX-512's wider 512-bit registers alone solve the bookkeeping problem
B. Partial refill is more intensive; AVX-512's larger number of available mask/SIMD registers makes tracking per-lane fill state more tractable than it would be with fewer registers available
C. They are equally intensive; the difference is purely stylistic
D. Buffered refill is more intensive because it requires scatter/gather instructions, which partial refill does not use

**V4.** A colleague argues: "Since horizontal vectorization packs 4 keys per hash-table slot, it should always have equal or better lane utilization than vertical vectorization, which processes 4 different probe keys that might resolve at different times." What is the flaw in this argument, per the lecture's discussion?
A. Horizontal vectorization is not real; the lecture only described it hypothetically
B. Horizontal's lane utilization during a comparison is not guaranteed to be full either, since hash-table slots may not be fully occupied (e.g., only 2 of 4 keys populated) — so both approaches can suffer underutilization, for different reasons
C. Vertical vectorization never suffers underutilization because of its refill mechanism
D. Lane utilization is irrelevant to hash-table performance; only cache size matters

**V5.** The lecture notes that a 2015 Columbia University paper's SIMD histogram technique is no longer assigned reading because of specific dated assumptions. Which combination of assumptions, if any one were violated by a real modern workload, would most directly undermine that paper's approach as originally described?
A. 32-bit values, 32-bit pointers, and the full working set fitting in L3 cache — violating any of these (e.g., 64-bit pointers, or a working set exceeding L3) breaks an assumption the original paper relied on
B. The paper assumed AVX-512 availability, which modern CPUs no longer have
C. The paper assumed single-threaded execution only, which is now rare
D. The paper assumed row-store layout, which no longer exists in OLAP systems

**V6.** Suppose a query plan fuses a scan, a filter, and an aggregation into one tight loop with no staging breakpoints (pure HyPer-style fusion, no ROF). Under which predicate-selectivity regime would you expect lane underutilization to hurt performance most, and why?
A. Very low selectivity (almost nothing matches) — because comparisons themselves become the bottleneck, independent of aggregation cost
B. Moderate-to-low selectivity combined with an expensive downstream aggregation step, because many dead lanes get carried unnecessarily into the costly aggregation stage
C. Exactly 100% selectivity — because every lane does useful work, maximizing waste
D. Underutilization is independent of selectivity; it only depends on batch size

**V7.** Given the lecture's description of AMD's original AVX-512 implementation (two 256-bit hardware register paths combined) versus Intel's native approach, what is the most defensible inference about the performance tradeoff this implies, strictly from the information given in the lecture?
A. AMD's approach is strictly worse in every way and should never be used
B. AMD's approach avoids the downclocking penalty but may not deliver the same raw per-instruction advantage that genuinely native 512-bit execution units could theoretically provide
C. AMD's approach is strictly faster than Intel's in all workloads
D. There is no meaningful difference between the two approaches in any dimension
