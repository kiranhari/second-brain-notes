---
title: "Lecture 4 - Quiz - Answers"
tags: [practice, quiz, cmu-adb, lecture4, answers]
---

# Lecture 4 — Quiz — Answers

See the questions in [[Lecture 4 - Quiz]].

## Medium

**M1. A** — Reduce the number of instructions executed on the CPU.
- A: Correct — the lecture explicitly lists this first, as the "most obvious thing we can do."
- B: Wrong — maximizing operator instances isn't one of the three named goals; it's a scheduling detail.
- C: Wrong — pipeline breakers are often unavoidable (joins, sorts, aggregates); eliminating them isn't a stated goal.
- D: Wrong — row vs. column store is a storage-layer decision from earlier lectures, not one of this lecture's three execution goals.

**M2. B** — Most systems avoid it, since its aggressive reordering can introduce correctness risk.
- A: Wrong — the lecture says the opposite, citing Linus Torvalds calling `-O3` "generally unsafe."
- B: Correct — matches the lecture's statement that most production databases ship with `-O2`, not `-O3`.
- C: Wrong — no such requirement is stated; vectorization is a processing-model choice, independent of this compiler flag.
- D: Wrong — `-O3` affects how the compiler generates/reorders CPU instructions generally, not disk I/O scheduling specifically.

**M3. B** — An operator instance is one invocation of an operator, e.g. one of several parallel scans over different row groups of the same table.
- A: Wrong — invented distinction; not how the lecture defines either term.
- B: Correct — directly matches the lecture's billion-tuple-table example, splitting one scan operator into 10 operator instances.
- C: Wrong — operator instances exist regardless of processing model; the distinction is about parallelism, not model type.
- D: Wrong — operator instances are created to *run* the query, not after it finishes.

**M4. C** — MonetDB/X100: Hyper-Pipelining Query Execution (2005).
- A: Wrong — the Volcano paper is referenced in a YouTube comment, not what the lecture calls seminal here; this lecture's assigned seminal paper is X100.
- B: Wrong — System R is not mentioned in this lecture.
- C: Correct — explicitly named and described as seminal, with a test-of-time award mentioned.
- D: Wrong — C-Store is not discussed in this lecture.

**M5. C** — A single tuple, or an end-of-file/null marker.
- A: Wrong — that's the materialization model's behavior, not the iterator model's.
- B: Wrong — bitmaps are introduced later, in the vectorized-model selection-representation discussion, not as what `next()` returns in the iterator model.
- C: Correct — matches the lecture's definition directly.
- D: Wrong — that's the vectorized model's batch-based behavior.

**M6. B** — Vectorwise.
- A: Wrong — Snowflake was founded later by Marcin Żukowski after Vectorwise was acquired by Actian; it wasn't the direct spinout.
- B: Correct — the lecture traces X100 → Vectorwise → acquired by Actian → rebranded Vector/Avalanche.
- C: Wrong — Databricks is mentioned only in passing re: Peter Boncz's current affiliation (MotherDuck), not as the X100 spinout.
- D: Wrong — DataFusion is not part of this lineage; it's mentioned elsewhere in the course as a reference implementation.

**M7. B** — A point in the query plan where all of a child's tuples must be consumed before the operator can produce output, e.g. a hash join's build side.
- A: Wrong — invented; pipeline breakers are about data dependencies, not core/thread count.
- B: Correct — matches the lecture's direct definition and the hash-join build-side example.
- C: Wrong — no such compiler flag is discussed.
- D: Wrong — pipeline breakers exist in both pull-based and push-based engines; they're a logical property of operators like joins/sorts/aggregates, not tied to one control-flow model.

## Hard

**H1. C** — Below roughly 5% selectivity, where the predictor is almost always correct.
- A: Wrong — reverses the finding; branching does well at *low*, not high, selectivity, since "not matching" is the easy, predictable case.
- B: Wrong — 50% selectivity is specifically where branching performs *worst* (coin-flip prediction), not where it wins.
- C: Correct — matches the lecture's description of the crossover point in the cited benchmark.
- D: Wrong — the lecture explicitly shows branching wins below that threshold.

**H2. B** — Because switch statements and conditional branches force per-tuple runtime dispatch that a type-specialized, catalog-aware implementation could avoid entirely.
- A: Wrong — not the lecture's point; numeric types absolutely can be stored columnarly, that's not the issue raised.
- B: Correct — directly matches the code-specialization discussion: the catalog already knows the type, so repeated runtime dispatch per row is avoidable overhead.
- C: Wrong — NULL handling isn't the example's point; the conditionals shown are for sign/NaN checks and subtype dispatch for addition.
- D: Wrong — the lecture's criticism is about branching/switch overhead, not memory allocation.

**H3. B** — Because a vectorized operator processes a whole batch at once, so some rows in that batch may fail a predicate while others survive, and copying only survivors would cost a resize/reallocate the model is trying to avoid.
- A: Wrong — the iterator model does support predicates; it just never needs to represent "partial survival" since it only ever handles one tuple at a time.
- B: Correct — this is exactly the lecture's stated reasoning for why selection vectors/bitmaps exist.
- C: Wrong — no such ANSI SQL requirement exists or is claimed.
- D: Wrong — bitmaps are one option AVX-512 can consume directly, but selection vectors are the other valid representation; this overstates bitmaps' exclusivity.

**H4. B** — Push-based engines can naturally express DAG-shaped query plans, where one operator's output is consumed by more than one downstream operator.
- A: Wrong — not claimed anywhere in the lecture; optimizers are a separate, orthogonal concern.
- B: Correct — explicitly named in the lecture's discussion as a structural advantage distinct from fusion.
- C: Wrong — push-based engines (e.g., HyPer) absolutely support joins; this is factually and textually wrong.
- D: Wrong — no memory-usage claim like this is made in the lecture.

**H5. A** — Control flow is who runs next; data flow is where each operator's output actually goes and in what unit (tuple, batch, or table) — they're independent dimensions.
- A: Correct — matches the lecture's explicit clarification to a student's question.
- B: Wrong — invented relationship; neither axis is defined as determining batch size or parallelism specifically.
- C: Wrong — same issue; conflates two genuinely separate dimensions the lecture is at pains to distinguish.
- D: Wrong — the lecture explicitly distinguishes them as different things, precisely because a student's question conflated them.

**H6. B** — It's technically possible but not worth it, since the extra bookkeeping (tracking free slots, merging prior partial results) adds more branching/indirection than it saves.
- A: Wrong — Pavlo says it's technically possible, just not worth doing, not impossible in principle.
- B: Correct — matches his stated reasoning directly.
- C: Wrong — the opposite; the lecture says it's *not* how it's typically done, precisely because the overhead isn't worth it.
- D: Wrong — no such requirement connects this question to selection-vector-vs-bitmap representation.

## Very Hard

**VH1. B** — A window function whose computation for one row depends on the values of other rows in the same batch.
- A: Wrong — this is exactly the easy, independent case vectorization handles well; it doesn't undermine the claim.
- B: Correct — the lecture explicitly flags window functions as a case where "not always entirely true" data-independence breaks down within a batch.
- C: Wrong — a fixed-length column scan is maximally independent across rows; this reinforces, not undermines, the claim.
- D: Wrong — COUNT(*) over the whole table is a pipeline-breaker/aggregation concern, not a within-batch dependency issue as discussed in this specific passage.

**VH2. B** — A database operator that dispatches on data type via a runtime `match`/switch pays similar per-call dispatch overhead to Postgres's numeric-add function, motivating ahead-of-time specialization (JIT or pre-compiled function-pointer arrays) instead.
- A: Wrong — overgeneralizes; the lecture's point is about jump-table dispatch overhead in a hot per-tuple loop specifically, not a blanket claim about all `match` usage everywhere.
- B: Correct — connects the two sections exactly as the lecture does: `match`/switch-based dispatch is the same category of problem as Postgres numeric-add, motivating specialization.
- C: Wrong — the lecture doesn't restrict this concern to interpreted languages; it explicitly discusses Rust, a compiled language, having the same jump-table issue.
- D: Wrong — the lecture doesn't make this sweeping a claim; it only discusses the specific hot-loop dispatch context.

**VH3. A** — Pull-based engines actually have an edge for LIMIT, since the caller can simply stop calling `next()` once enough tuples are produced, whereas a push-based producer may generate more data in a batch than a downstream LIMIT wants.
- A: Correct — this is exactly the nuance Pavlo tentatively agrees to in the lecture's discussion, reversing the student's assumption that push is "strictly" better.
- B: Wrong — inverts the actual finding; push does not have a clean LIMIT advantage per the lecture's discussion.
- C: Wrong — overstated; LIMIT is implementable in push-based systems, just less cleanly than in pull.
- D: Wrong — the lecture explicitly raises this as a point of difference, not something it treats as identical.

**VH4. B** — The processing model (how much data moves per call) and the control-flow direction (who invokes whom) are two independent axes — e.g., push-based fusion is compatible with, and actually benefits from, vectorized batching rather than competing with it.
- A: Wrong — the lecture explicitly states fusion done per-batch (vectorized) amortizes cost better than per-tuple, showing the iterator model is not locked to pull, nor fusion locked away from vectorization.
- B: Correct — directly matches the lecture's clarification that "push-based fusion and vectorization are compatible, not competing, techniques."
- C: Wrong — the lecture names real implementations (HyPer, Umbra).
- D: Wrong — reverses causality; vectorization (MonetDB/X100, 2005) predates and is independent of the later push-based/HyPer line of work.

**VH5. B** — The claim should be treated as resting on cited authority rather than a mechanism demonstrated in this lecture, and is worth verifying directly against the cited sources before treating it as settled.
- A: Wrong — overstates; bitmaps are useful for some SIMD instructions but the lecture doesn't claim they're the *only* possible SIMD-compatible representation, nor does this make the selection-vector claim false.
- B: Correct — matches the note's own first-principles caution: this specific claim is asserted on authority (Photon paper, unnamed internal research) without an in-lecture demonstration, unlike the directly-benchmarked branchless-scanning claim.
- C: Wrong — appeal to authority is exactly the epistemic error the note is warning against, not a valid justification.
- D: Wrong — the two claims (branchless scanning and selection-vector preference) are about different mechanisms and don't actually contradict each other.

**VH6. A** — Both techniques eliminate conditional branches in favor of unconditional, data-independent work (copying/including by default) plus a cheap, separate bookkeeping step to recover the "real" logical result later.
- A: Correct — branchless scanning unconditionally copies then fixes up via a delta/overwrite step; selection vectors unconditionally keep data in place and track validity via a separate offset list — same underlying "do the work unconditionally, track correctness separately" pattern.
- B: Wrong — both techniques apply broadly (scans, filters), not only to joins.
- C: Wrong — neither technique as described requires JIT compilation; both are usable in interpreted/vectorized engines too.
- D: Wrong — branchless scanning and selection vectors come from different parts of the lecture's lineage (CPU-architecture-driven coding pattern vs. MonetDB/X100-era batch representation), not one single paper.
