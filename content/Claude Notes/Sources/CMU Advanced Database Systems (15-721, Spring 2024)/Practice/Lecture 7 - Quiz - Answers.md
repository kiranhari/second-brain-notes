---
title: "Lecture 7 - Quiz - Answers"
tags: [practice, quiz, answers, cmu-adb, lecture7]
---

# Lecture 7 — Quiz — Answers

## Medium

**M1. A.** To run 10x faster, a database must execute roughly 90% fewer instructions than before. The lecture cites this directly from a 2011 Microsoft paper as the motivating benchmark for the whole code-specialization discussion (Section 2). B is about parallelism (a different lever, deferred to Lecture 8). C and D aren't claims the lecture makes.

**M2. B.** Hardcoding a program that does exactly and only what a specific query plan needs, instead of generic runtime dispatch (Section 3). A describes the opposite (more dispatch, not less). C overstates it — SQL itself isn't replaced, only the *execution* of the plan is specialized. D is about parallelism, a separate axis.

**M3. B.** Transpilation (source-to-source) and direct-to-IR JIT compilation (Section 7). A, C, and D are not distinctions the lecture draws; C is also wrong because the lecture explicitly says compilation and vectorization are not mutually exclusive.

**M4. B.** It generates C++ source, forks/execs GCC to compile it into a shared object, and links that in at runtime (Section 8). A describes Umbra/Flying Start, not HIQUE. C describes SQLite. D describes Vectorwise.

**M5. B.** Compilation is slow — forking a general-purpose compiler process incurs config-reading, library-resolution, and memory-allocation overhead it wasn't designed to skip when run in a query's critical path (Section 8). A, C, D are not stated and are false.

**M6. B.** LLVM-IR code compilation and push-based execution with operator/code fusion (Section 15) — the lecture explicitly flags these as two separate ideas introduced together, easy to wrongly treat as inseparable. A, C, D are unrelated pairings not discussed in this context.

**M7. B.** Pre-generate and pre-compile every (operation × data type) combination ahead of time, at build time, selecting pre-built function pointers at runtime (Section 23). A is the opposite of Vectorwise's strategy. C and D are not accurate descriptions.

## Hard

**H1. B.** The code-generation component only needs to be built once and can bake in every known optimization trick, whereas hand-optimizing queries individually requires redoing that work per query (Section 12). A is too strong/false as a general principle; C and D are not what the lecture says — it explicitly notes the specific mechanism (fewer branch mispredictions, less memory allocation, more effective inlining), not just "compilers are always better."

**H2. B.** Compilation time scales super-linearly with query complexity (joins, aggregations, predicates), largely independent of data volume (Section 18) — this is precisely why OLTP's repeated, parameterizable queries aren't badly hurt by compilation cost while OLAP's novel queries are. A and D contradict the stated finding; C is also contradicted (it does scale, just not with data size).

**H3. B.** PG Admin's catalog-enumeration queries caused ~20-second pauses because HyPer had to fully compile those queries before running them, unlike native Postgres which responds instantly (Section 18). A, C, and D are not part of the anecdote as described.

**H4. B.** Interpret a custom bytecode form of the generated IR immediately, compile progressively more optimized machine code in the background, and swap it in at task/pipeline boundaries when ready (Section 19). A is the opposite of the point of adaptive execution (which exists specifically to *not* block on full compilation). C describes Redshift's/Vectorwise's strategies, not adaptive execution. D ignores that the background compiled tiers do eventually get used when the query runs long enough.

**H5. B.** A single cache shared globally across every Redshift database in all of AWS, ~99.95% global hit rate, safe because generated C++ fragments carry no customer-specific data (Section 24). A is the opposite of what's described; C and D are not stated.

**H6. C.** Constant internal API churn in the still-evolving System R kept breaking the hand-generated assembly code, and failures were extremely hard to trace back to their cause (Section 22). A, B, and D are not the reasons given in the lecture's retrospective-paper discussion.

## Very Hard

**VH1. C.** The results also reflect other factors (e.g., HyPer's efficient fixed-point decimal handling vs. Vectorwise's Postgres-like approach in one query) and HyPer's specific register-residency control, not a universal law that IR generation beats source-to-source transpilation in general (Section 17). A and B are both overgeneralizations the lecture explicitly cautions against; D mischaracterizes the lecture's own acknowledgment that the comparison used different hardware/era papers, which is a caveat, not an invalidation.

**VH2. B.** A simple, short-running, never-before-seen ad hoc query whose execution time would be only a small multiple of its own compilation cost — this is exactly Section 13's central tension (HIQUE's ~600ms compile vs. ~10–20ms execution at scale factor 1). A and D both describe long-running queries where compilation cost is easily amortized away by runtime. C describes OLTP's repeated/prepared-statement case, which also amortizes compilation cost across many invocations — the worst case specifically combines short runtime *and* no reuse, which is B.

**VH3. B.** Conflating "compiled" with "push-based" or "vectorized" with "pull-based" risks misreading vendor architecture documents that may combine techniques the HyPer paper's framing presented as alternatives (Section 15, 29). A is factually false (the lecture's own closing point is that real systems increasingly combine both). C and D invert or misstate the actual relationship the lecture describes.

**VH4. B.** Flying Start trades some peak optimization for much faster compilation, making it the better choice specifically for short-running queries, while a slower LLVM pass can still run in the background and get swapped in for longer-running queries — exactly the tiered tradeoff HyPer's own adaptive execution exploits, and exactly what Umbra also does (Section 19, 27). A and C are both too absolute and contradicted by the lecture's own tiered framing; D is factually wrong — Umbra does use LLVM as one of its backends alongside Flying Start.

**VH5. B.** Code generation's debuggability/maintainability cost is a recurring, unresolved engineering tax that each system either avoided (System R abandoning it under Section 22's API-churn pressure), paid for at massive operational scale (Redshift's pre-warming service against version mismatches, Section 24), or paid for by building entirely new tooling (Umbra's custom RR-based debugger, Section 27) — the lecture frames all three as variations on the same underlying tension, not as independent, unrelated stories. A is false for Redshift and Umbra, which both still use code generation. C is false — the three use entirely different mechanisms (abandonment, operational caching/pre-warming, and custom debugger tooling, respectively). D contradicts the lecture's explicit framing of debuggability as a first-class concern throughout.

**VH6. B.** Multi-threading without JIT outperformed single-threading with JIT in QuestDB's own published numbers, and the two techniques compounded further when combined — Pavlo's stated reasoning is that parallelism provided the larger standalone gain, so it's "backwards" to have built JIT first (Section 28). A and C both claim the techniques don't combine or that one makes the other redundant, which contradicts the reported "multi-threaded + JIT is the best combined result." D contradicts the explicit numbers showing multithreading alone beat single-threaded JIT.
