---
title: "Lecture 6 — First-Principles Assignments — Answers"
tags: [book-notes, course-notes, first-principles-answers]
---

# Lecture 6 — First-Principles Assignments — Answers
Assignments: [[Lecture 6 - First-Principles Assignments]]. Back to the unit note: [[Lecture 6 - Vectorized Query Execution Using SIMD]].

### 1. Vectorizing inner loops with SIMD is a reliable speedup technique

**Restated:** Doing the same operation on several pieces of data with one instruction, instead of one piece of data per instruction, tends to make a database's hot loops faster.

**An assumption it depends on, and what breaks if false:** It assumes the operation being vectorized is a meaningful fraction of total query time. If the operation is a small slice of overall execution (most of a query's time going to data movement, materialization, or non-vectorizable logic), vectorizing it provides only a proportionally small overall benefit — exactly the lecture's full-query benchmark result (up to 2.3x in isolation shrinking to far less once embedded in a complete query).

**Ground truths it rests on:** (a) instruction dispatch/decode has a real, nonzero fixed cost per instruction, so amortizing it across more data per instruction is a genuine mechanical win when the underlying work is independent and uniform across elements; (b) Amdahl's Law — total speedup from accelerating one part of a system is capped by that part's share of total time — is pure arithmetic, true regardless of what's being accelerated.

**Rebuilt in plain language:** If you can get a machine to do four things at once instead of one at a time, and those four things don't depend on each other, you save real time — but only on the part of the job that machine is actually doing. If sorting letters by zip code is only 10% of your total mail-delivery job, making sorting four times faster barely changes your total delivery time.

**Boundary case:** A query dominated by a hash-join probe against a hash table that doesn't fit in CPU cache — the bottleneck becomes memory latency (cache misses), not instruction throughput, so vectorizing the comparison step itself buys little, matching the lecture's own cache-size-dependent hash-table results (Section 15).

### 2. Wider SIMD registers (AVX-512) are strictly better than narrower ones (AVX2)

**Restated:** A SIMD instruction that processes more data per call (512 bits vs. 256 bits) should always be faster.

**An assumption it depends on, and what breaks if false:** It assumes the CPU's clock speed stays constant regardless of which SIMD width is used. The lecture directly falsifies this: AVX-512 instructions can trigger downclocking (the CPU reducing its own clock speed), so a wider register executing fewer total instructions can still finish *slower* in wall-clock time if the resulting clock-speed reduction outweighs the saved instruction count (the TPC-H Q3/Q9/Q18 results).

**Ground truths it rests on:** (a) Clock speed is not fixed hardware — it is a dynamically managed operating point that real chips trade off against power and heat, meaning the same chip can run at different effective speeds depending on the instruction mix it's executing; (b) total time is a function of both instructions executed *and* the clock rate at which they execute, not instruction count alone — so "fewer instructions" is necessary but not sufficient for "faster."

**Rebuilt in plain language:** A truck that carries 4x the cargo per trip only beats four smaller trucks if it doesn't have to drive 4x slower to carry that much weight. AVX-512 sometimes is that slower truck: it moves more data per instruction, but can force the whole engine to idle down, erasing some or all of the per-instruction advantage.

**Boundary case:** Running the exact same AVX-512 code on a modern AMD Zen 4 CPU (which implements genuinely native 512-bit datapaths, per community research in this note's "what the source doesn't tell you" section) versus an older Intel chip with the classic downclocking behavior — the same instructions could show opposite verdicts on "is AVX-512 worth it" purely because of which specific CPU microarchitecture is running them, meaning the claim isn't even stable across hardware generations, let alone universally true.

### 3. Vertical vectorization should be the default; horizontal is niche

**Restated:** Lining up corresponding lanes across multiple registers (vertical) is usually the right way to vectorize a database, while reducing all the lanes within one register down to one value (horizontal) is rarely useful.

**An assumption it depends on, and what breaks if false:** It assumes the workload's natural unit of parallelism is "one tuple per lane," which holds for column-oriented filtering/comparison operations but not for every operation — e.g., summation aggregates, where you genuinely want to reduce many values down to one scalar, is exactly the case the lecture names ClickHouse as using horizontal vectorization for. If the operation is inherently a reduction, forcing a vertical-only mental model doesn't naturally fit.

**Ground truths it rests on:** (a) most core database operations (filters, comparisons, arithmetic over columns) are embarrassingly parallel across rows — each row's computation is independent of every other row's, which is exactly the shape vertical vectorization (lane = row) exploits directly; (b) a true reduction (sum, min, max across many elements down to one) is a fundamentally different computational shape — not element-wise, but tree-like/sequential-dependency — which is why it needs a separate instruction category (horizontal) rather than being expressible as a vertical operation at all.

**Rebuilt in plain language:** If you have four workers each independently checking one form against a rule, that's vertical — each worker's job doesn't depend on the others. If you instead want one combined total from four workers' individual numbers, that's horizontal — a fundamentally different kind of task (combining, not parallel-checking). Most of what a database spends its time on is the first kind, which is why vertical dominates, but the second kind exists and matters for specific operations like sums.

**Boundary case:** A query dominated by an aggregate computation (e.g., `SELECT SUM(revenue) FROM huge_table`) rather than filtering — here the final combining step is inherently horizontal in shape, even if the scan feeding it is vertically vectorized; treating horizontal as purely "niche" risks underestimating its role in exactly the aggregate-heavy queries where it's actually load-bearing.

### 4. ROF's staging breakpoints are worth their bookkeeping complexity

**Restated:** Pausing a fused pipeline at deliberate points to make sure a batch is full of genuinely useful rows, before running the expensive next stage, is worth the extra tracking logic it requires.

**An assumption it depends on, and what breaks if false:** It assumes a meaningful fraction of tuples in a typical batch actually get invalidated (go "dead") before reaching the expensive stage, *and* that the downstream stage is expensive enough that avoiding wasted lanes matters. If selectivity is very high (almost nothing is discarded) or if the downstream stage is cheap regardless of how many dead lanes it processes, the staging mechanism adds overhead (tracking buffer fill state, deciding when to advance) without removing a correspondingly large amount of wasted work — exactly the lecture's own Q1 example, where high selectivity meant prefetching (enabled by the same staging points) provided little benefit.

**Ground truths it rests on:** (a) SIMD lane capacity is a fixed, finite resource per instruction — a lane spent processing a dead tuple is capacity that produced zero useful output, a real, measurable waste; (b) the cost of staging (extra buffer-management instructions, extra branches to check "is the buffer full yet") is itself nonzero, so the net benefit is a genuine tradeoff, not a free win — the lecture's own framing ("relaxed," not "better in every case") reflects this.

**Rebuilt in plain language:** If you're loading a truck and some of what you're loading is garbage you'll just throw out at the destination, it's worth pausing to sort out the garbage before the expensive long-haul trip — but only if there's actually a lot of garbage, and the trip is actually expensive. If almost nothing is garbage, or the trip is cheap regardless of cargo quality, stopping to sort first just slows down the loading process for no real benefit.

**Boundary case:** A query with a highly selective predicate (e.g., a unique-key equality lookup where virtually every batch has either 0 or 1 surviving tuple) — the staging mechanism's bookkeeping overhead would likely exceed any savings from avoiding wasted lanes, since there's rarely a meaningful number of dead lanes to protect against in the first place.

### 5. Compiler auto-vectorization (with hints) is sufficient; hand-written intrinsics are never needed

**Restated:** If you give the compiler enough hints (`restrict`, pragmas), it can always vectorize database code as well as a human writing SIMD intrinsics by hand would.

**An assumption it depends on, and what breaks if false:** It assumes the compiler can correctly identify and compose the *specific sequence* of SIMD primitives (compare, AND, compress, gather, etc.) a particular query operation needs — but the lecture directly shows this fails for operations that require coordinating multiple primitives based on what downstream consumers need (Section 11's point about needing both bitmask-producing and offset-producing variants of the same logical comparison, depending on what the rest of the plan does with the result) — a decision the lecture states explicitly "has to take a human" to work out.

**Ground truths it rests on:** (a) a compiler's auto-vectorization pass operates on the code as locally written — it cannot restructure a database's logical data flow or anticipate what multiple possible downstream consumers of an intermediate result might need, since that's a whole-query-plan-level decision, not a loop-level one; (b) the lecture's own empirical study (Section 7) found the best *measured* instruction-count reduction came from a hybrid of "auto-vectorize everything, then hand-patch what didn't get vectorized" — direct empirical evidence that pure auto-vectorization alone was not sufficient to match the hybrid's results.

**Rebuilt in plain language:** A compiler is very good at optimizing the code exactly as you handed it to it, loop by loop — but it can't redesign your program's overall data flow to make different parts work together more efficiently. If a specific operation needs to produce its result in two different shapes depending on what happens next in the query, that's a decision about the query plan as a whole, which is outside what a compiler looking at one function at a time can figure out on its own.

**Boundary case:** The lecture's own TPC-H study found specific functions that simply did not get auto-vectorized by any of the three tested compilers (clang, GCC, ICC) even with hints applied, requiring hand-written intrinsics to close the gap — a directly observed counterexample to "hints are always sufficient," not merely a hypothetical one.
