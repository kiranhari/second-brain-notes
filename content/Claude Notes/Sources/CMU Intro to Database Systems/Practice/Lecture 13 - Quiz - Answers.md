# Lecture 13 — Quiz — Answers

Related note: [[Lecture 13 - Query Execution Part 1]] · Questions: [[Lecture 13 - Quiz]]

## Medium

**M1. Answer: B** — The `next()` contract returns either the next tuple or a null/EOF sentinel once exhausted, after which the caller never calls `next()` again (§2). (A), (C), (D) all misdescribe the contract.

**M2. Answer: B** — A pipeline breaker (e.g., the build side of a hash join, or a sort) cannot emit anything until all of its input has been consumed (§1). (A) is false — parallelization is a separate topic (next lecture); (C), (D) are unrelated.

**M3. Answer: B** — Operator fusion pushes upper-level logic (like a LIMIT or filter) down into lower operators so the materialization model doesn't pass along far more data than is actually needed (§2). (A), (C), (D) are unrelated to the problem fusion solves.

**M4. Answer: C** — The vectorized model passes a fixed-size batch (e.g., 1024 tuples) per call, the middle ground between one tuple and the whole table (§2). (A) describes the iterator model; (B) describes materialization; (D) misdescribes the model entirely.

**M5. Answer: B** — Pull-based execution starts at the root and recursively calls down; push-based starts at the leaves, with a scheduler pushing results upward based on dependencies (§3). (A), (C), (D) all misstate the actual distinguishing property.

**M6. Answer: B** — A zone map stores precomputed per-block statistics (min/max/etc.) so blocks that provably can't satisfy a predicate can be skipped without reading them (§5). (A), (C), (D) describe unrelated structures.

## Hard

**H1. Answer: C** — The build side (R) is fully drained first — a pipeline breaker — before the probe side (S) is pulled one tuple at a time to check against the completed hash table (§2). (A), (B), (D) all misdescribe the actual order dictated by the pipeline-breaker semantics.

**H2. Answer: B** — Symmetric hash joins are a real, named technique, but the lecture explicitly keeps single-threaded execution simple and defers any such concurrent-build strategy, noting plainly that "nobody does that" in practice (§2). (A), (C), (D) are false/unsupported claims.

**H3. Answer: B** — Hash indexes support only equality point lookups because hashing destroys key ordering; an inequality predicate like `age < 30` cannot be satisfied by a hash index under any circumstance (§6). (A), (C), (D) all misstate what a hash index can do.

**H4. Answer: A** — Postgres calls this a bitmap scan (building and intersecting bitmaps of candidate record IDs); MySQL calls the equivalent an index merge (§6). (B), (C), (D) use incorrect or invented terminology.

**H5. Answer: B** — Picking the best index among several candidates is explicitly deferred to the query optimizer, covered in a later lecture; this lecture assumes that choice has already been made (§6). (A), (C), (D) are false/overstated claims.

**H6. Answer: B** — The Halloween problem occurs because an update changes the very column the scan structure is ordered by, physically relocating the row to a position the scan hasn't reached yet (§7). (A), (C), (D) misidentify what actually moves.

## Very Hard

**VH1. Answer: B** — JIT only removes the overhead of interpreting the predicate's expression tree within an otherwise row-at-a-time, pull-based engine; DuckDB removes a structurally larger source of overhead (per-tuple `next()` calls, row-major layout) via vectorized batches and columnar storage, which dominates even without any compilation at all (§8). (A), (C), (D) are unsupported/false claims not made in the lecture.

**VH2. Answer: B** — Since `tenant_id` is not the leading column, there's no usable prefix, forcing a skip scan across every leaf; reordering the index to lead with `tenant_id` would make the dominant query pattern a prefix lookup instead (§6/§7 composite-index logic, applied). (A), (C), (D) misapply or ignore the prefix/skip-scan distinction.

**VH3. Answer: B** — A cursor-based application loop that both scans and writes the same ordered column can re-encounter a row that was moved forward past the cursor's current position by its own earlier write in the same pass, incrementing it twice; a single atomic `UPDATE` statement relies on the DBMS's own internal protection against exactly this scenario, which an external, hand-rolled loop does not automatically receive (§7). (A), (C), (D) are false or overly narrow claims.

**VH4. Answer: B** — Decoupling control flow from data flow lets operators place output somewhere more specific than a generic buffer (e.g., registers within a fused pipeline) and gives the scheduler a more global view to make better decisions than an implicit `next()`-call chain permits (§3). (A), (C), (D) are unsupported or false claims.

**VH5. Answer: B** — A prepared statement's cached plan reflects the optimizer's decision for whatever parameter value(s) were used (or assumed) at prepare time; a later call with an atypical value doesn't trigger re-optimization, so the speed gained by skipping that step can cost a worse-fitting plan for some inputs — exactly the "no free lunch" trade-off described (§8). (A), (C), (D) misstate how prepared statements actually behave.
