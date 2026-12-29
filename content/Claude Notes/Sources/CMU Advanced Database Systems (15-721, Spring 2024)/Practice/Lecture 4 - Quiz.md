---
title: "Lecture 4 - Quiz"
tags: [practice, quiz, cmu-adb, lecture4]
---

# Lecture 4 — Quiz

No answers here — see [[Lecture 4 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the first and most obvious of the three hardware optimization goals for query execution?
A. Reduce the number of instructions executed on the CPU
B. Maximize the number of operator instances per task
C. Eliminate every pipeline breaker from the query plan
D. Replace all row stores with column stores

**M2.** What does the lecture say about shipping production databases with `-O3` compiler optimization enabled?
A. Most systems enable it by default because it strictly dominates `-O2`
B. Most systems avoid it, since its aggressive reordering can introduce correctness risk
C. It is required for any system that uses the vectorized processing model
D. It only affects disk I/O scheduling, not query execution

**M3.** In the lecture's query-plan vocabulary, what distinguishes an "operator instance" from an "operator"?
A. An operator instance is a cached result; an operator is the live computation
B. An operator instance is one invocation of an operator, e.g. one of several parallel scans over different row groups of the same table
C. An operator instance only exists in the materialization model, never in the iterator model
D. An operator is a logical plan node; an operator instance is only created after the query finishes running

**M4.** What paper does the lecture identify as "seminal," crediting it with laying out design guidelines nearly every modern OLAP system still follows?
A. The Volcano/Extensible Query Evaluation paper
B. The original System R paper
C. MonetDB/X100: Hyper-Pipelining Query Execution (2005)
D. The C-Store column-store paper

**M5.** In the iterator (Volcano) model, what does a single call to an operator's `next()` function return?
A. The operator's entire output table in one call
B. A bitmap marking which rows in the whole table are valid
C. A single tuple, or an end-of-file/null marker
D. A batch of roughly 1024-2048 tuples

**M6.** What company did the MonetDB/X100 prototype get spun out into as a startup, per the lecture?
A. Snowflake
B. Vectorwise
C. Databricks
D. DataFusion

**M7.** What is a "pipeline breaker," as defined in the lecture?
A. Any operator that runs on more than one CPU core
B. A point in the query plan where all of a child's tuples must be consumed before the operator can produce output, e.g. a hash join's build side
C. A compiler flag that disables instruction reordering
D. An operator that only exists in push-based execution engines

## Hard

**H1.** The lecture describes a benchmark varying predicate selectivity and measuring CPU cycles per tuple for a branching vs. a branchless scan implementation. Based on that benchmark, at roughly what selectivity does the branching version outperform the branchless version?
A. Only above about 95% selectivity
B. Only when selectivity is exactly 50%
C. Below roughly 5% selectivity, where the predictor is almost always correct
D. Branchless always wins regardless of selectivity

**H2.** A student asks why Postgres's numeric-addition function, full of nested `if` checks and a large switch statement, is a bad pattern for a modern CPU when applied over a billion-row column. What is the lecture's actual explanation?
A. Because numeric types cannot be stored in columnar format at all
B. Because switch statements and conditional branches force per-tuple runtime dispatch that a type-specialized, catalog-aware implementation could avoid entirely
C. Because Postgres's numeric type does not support NULL values
D. Because the function allocates memory on every call, exhausting the heap

**H3.** In the vectorized model, why does the lecture say a selection vector or bitmap is needed, when the iterator model never needed one?
A. Because the iterator model doesn't support predicates at all
B. Because a vectorized operator processes a whole batch at once, so some rows in that batch may fail a predicate while others survive, and copying only survivors would cost a resize/reallocate the model is trying to avoid
C. Because selection vectors are required by SQL's ANSI standard for any WHERE clause
D. Because bitmaps are the only data structure AVX-512 instructions can read at all

**H4.** According to the lecture's discussion of push-based execution, what is one genuine structural advantage push-based engines have over pull-based engines, beyond just "it enables fusion"?
A. Push-based engines never need a query optimizer
B. Push-based engines can naturally express DAG-shaped query plans, where one operator's output is consumed by more than one downstream operator
C. Push-based engines cannot support joins of any kind
D. Push-based engines always use less total memory than pull-based engines

**H5.** The lecture distinguishes control flow from data flow in a processing model. Which statement correctly captures that distinction as Pavlo describes it?
A. Control flow is who runs next; data flow is where each operator's output actually goes and in what unit (tuple, batch, or table) — they're independent dimensions
B. Control flow only exists in the vectorized model; data flow only exists in the iterator model
C. Control flow determines batch size; data flow determines whether execution is parallel
D. Control flow and data flow are two names for exactly the same mechanism, with no real distinction

**H6.** A classmate asks whether a pull-based operator could wait to fill its output buffer completely (topping it off from the child) before passing a batch up, instead of passing a partially-full batch. What is Pavlo's response and reasoning?
A. It's impossible in principle because pull-based control flow cannot buffer partial results
B. It's technically possible but not worth it, since the extra bookkeeping (tracking free slots, merging prior partial results) adds more branching/indirection than it saves
C. It is already what every production vectorized engine does by default
D. It would require switching from a selection vector to a bitmap representation

## Very Hard

**VH1.** Based on the lecture's framing of why vectorization works, which scenario would most *undermine* the general claim that "vectorized batches have few data/control dependencies between elements within a batch"?
A. A simple predicate like `col > 5` applied independently to each row in the batch
B. A window function whose computation for one row depends on the values of other rows in the same batch
C. A scan reading a fixed-length integer column
D. An aggregate like COUNT(*) applied to an entire table at once

**VH2.** The lecture notes that Rust's `match` statement, like a C-style switch, typically compiles to a jump table — and that "jumps are bad." Combining this with the lecture's code-specialization discussion (Section 8), which conclusion follows most directly?
A. Rust's `match` is therefore always slower than an equivalent sequence of `if`/`else` branches
B. A database operator that dispatches on data type via a runtime `match`/switch pays similar per-call dispatch overhead to Postgres's numeric-add function, motivating ahead-of-time specialization (JIT or pre-compiled function-pointer arrays) instead
C. Jump tables are only a performance concern in interpreted languages, not compiled ones like Rust
D. The lecture concludes `match` should never be used anywhere in a database system's codebase

**VH3.** A student argues that since push-based execution lets the scheduler have "complete control over everything," pull-based engines must therefore have strictly worse support for `LIMIT` clauses than push-based engines. Based on the lecture's own back-and-forth on this exact question, what is the more accurate characterization?
A. Pull-based engines actually have an edge for LIMIT, since the caller can simply stop calling `next()` once enough tuples are produced, whereas a push-based producer may generate more data in a batch than a downstream LIMIT wants
B. Push-based engines have a strict LIMIT advantage because the scheduler can halt any pipeline instantly with zero cost
C. LIMIT clauses are not implementable in the push-based model at all, per the lecture
D. Both models handle LIMIT identically, with no distinction raised in the lecture

**VH4.** Combining Sections 9-11 of the note (iterator, materialization, vectorized models) with Section 12 (push vs. pull), which statement best reflects a nuance the lecture explicitly draws out as a common misconception?
A. Materialization, vectorization, and the iterator model are mutually exclusive with push/pull — only pull-based engines can use the iterator model
B. The processing model (how much data moves per call) and the control-flow direction (who invokes whom) are two independent axes — e.g., push-based fusion is compatible with, and actually benefits from, vectorized batching rather than competing with it
C. Push-based execution is only a theoretical construct and has no real implementations the lecture names
D. Vectorization was invented specifically to work around the limitations of push-based execution

**VH5.** The lecture states that "current research literature" favors selection vectors over bitmaps for representing filtered-out rows, citing the Photon paper and the instructor's own research, but does not walk through a benchmark in the lecture itself. Given the note's "First-principles breakdown" caution about this claim, which statement is the most epistemically careful one a student should make?
A. The claim is false, since bitmaps are required for all SIMD operations
B. The claim should be treated as resting on cited authority rather than a mechanism demonstrated in this lecture, and is worth verifying directly against the cited sources before treating it as settled
C. The claim is self-evidently true because Pavlo is the instructor and therefore cannot be mistaken
D. The claim contradicts the lecture's own branchless-scanning benchmark and should be discarded

**VH6.** Considering both the branchless-scanning benchmark (Section 7) and the selection-vector discussion (Section 13), which underlying principle connects the two techniques most precisely?
A. Both techniques eliminate conditional branches in favor of unconditional, data-independent work (copying/including by default) plus a cheap, separate bookkeeping step to recover the "real" logical result later
B. Both techniques are only applicable to join operators, not scans or filters
C. Both techniques require JIT compilation to function at all
D. Both techniques were invented in the same paper by the same research group
