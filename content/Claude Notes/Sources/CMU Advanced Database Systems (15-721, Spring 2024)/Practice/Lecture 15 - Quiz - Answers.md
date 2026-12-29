---
title: "Lecture 15 - Quiz - Answers"
tags: [quiz, database-systems, query-optimization, course-notes]
---

# Lecture 15 — Quiz — Answers

Answers and brief rationale for [[Lecture 15 - Quiz]].

## Medium

**M1.** B — Incorrect join ordering, driven by inaccurate cardinality estimation. The lecture states this explicitly as the recurring reason analytical plans perform poorly.

**M2.** B — Using data observed during execution to inform the plan decision, rather than relying solely on pre-execution estimates. This is the lecture's own stated definition of AQO/adaptive query processing.

**M3.** B — The new plan performs worse in actual observed terms than a plan already on record. Reversion is purely performance-history-driven, not based on estimated cost alone.

**M4.** B — Plan Stitch recombines logically-equivalent sub-plans from multiple historical plans, producing a new plan that may beat any single one of them — something whole-plan reversion cannot do.

**M5.** B — It has been proven undecidable. This is a formal result, not simply "computationally expensive."

**M6.** B — The schema must be a star schema with a fact table and (relatively independent) dimension tables; the lecture is explicit this technique does not generalize beyond that shape.

## Hard

**H1.** B — The new plan's actual cost came in at 1200, worse than the original's actual cost of 1000, despite looking cheaper on paper (estimated 800) — exactly the lecture's worked numbers.

**H2.** B — The "OR" operator, used purely for search, indicating the sub-plans beneath it are logically equivalent alternatives the search may choose between.

**H3.** B — It builds Bloom filters on dimension tables, passes them to the fact-table side, samples real selectivity before probing, and reorders based on that sampled selectivity — all before the actual probes execute.

**H4.** B — Category 2 (replanning current invocation) always requires going back to the optimizer mid-query; Category 3 (pivot points) avoids any optimizer round-trip by pre-planning alternative paths and switching among them at runtime via a synthetic operator.

**H5.** B — Explicit bounding boxes bound how far observed reality may diverge from planning-time assumptions before the system falls back to full reoptimization — an escape hatch parametric optimization alone lacks.

## Very Hard

**V1.** B — Decoupled optimizer-as-a-service architectures don't know, by design, which runtime-switching/discarding strategies a given execution engine supports, but AQO techniques (pivot points, partial replanning, pinning) require exactly that knowledge — hence the friction Pavlo flags.

**V2.** B — Redshift's technique caches compiled machine code fragments, reusable across different queries and even different customers sharing the same access-method-and-predicate shape against column-store data — a broader reuse scope than Plan Stitch's per-system logical sub-plan recombination.

**V3.** B — Quickstep can reorder the join to probe the more-selective dimension table first, and it makes this decision before either probe actually executes, because the Bloom filters and their sampled selectivity are already available pre-execution — this is the "look-ahead" part of the technique's name.

**V4.** B — Bottom-up DP builds incremental, level-by-level cost decisions rather than exhaustively enumerating every possible stitched combination, which is exactly why the lecture states Plan Stitch is not guaranteed to find the globally best possible plan — it's a tractable approximation, not an exhaustive search.

**V5.** C — The three categories sit on one continuous cost-vs-flexibility tradeoff curve: pivot points push cost to planning time for cheap runtime decisions, full replanning pays optimizer cost again but can escape any plan shape, and reversion/stitching sit in between — no category dominates universally; the right choice depends on context.
