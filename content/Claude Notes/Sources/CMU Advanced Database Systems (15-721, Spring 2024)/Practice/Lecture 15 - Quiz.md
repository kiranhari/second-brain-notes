---
title: "Lecture 15 - Quiz"
tags: [quiz, database-systems, query-optimization, course-notes]
---

# Lecture 15 — Quiz

Multiple choice, three difficulty tiers. No answers here — see [[Lecture 15 - Quiz - Answers]].

## Medium

**M1.** Per the lecture, what is identified as the most common, most expensive root cause of a poor-performing query plan in analytical workloads?
A. Insufficient buffer pool memory
B. Incorrect join ordering, driven by inaccurate cardinality estimation
C. A missing index on the primary key
D. Network latency between compute nodes

**M2.** What is the core definition of adaptive query optimization (AQO), as the lecture states it?
A. Running the exact same plan faster by adding more CPU cores
B. Using data observed while actually executing a query to help decide what the right plan should be, rather than relying solely on pre-execution statistical estimates
C. Precomputing every possible join order before the query ever executes
D. Replacing histograms with machine learning models trained offline once per year

**M3.** In reversion-based plan correction, what triggers a revert to a previously-used plan on a later invocation of the same query?
A. The DBA manually flags the new plan as suspicious
B. The new plan's actual observed performance is worse than a plan already recorded in execution history
C. The optimizer's estimated cost for the new plan happens to be a round number
D. The new plan uses a different join algorithm than the original, regardless of performance

**M4.** What does Plan Stitch do that simple reversion-based correction cannot?
A. Guarantee an optimal plan in all cases
B. Recombine logically-equivalent sub-plans drawn from multiple historical plans into a new plan that may beat any single historical plan
C. Eliminate the need for an execution history table entirely
D. Avoid any dependency on relational-algebra equivalence rules

**M5.** Why does the lecture say determining general logical equivalence between two arbitrary sub-plans is especially hard?
A. It requires more CPU than most optimizers have available
B. It has been proven undecidable — no algorithm can always correctly answer the question for arbitrary inputs
C. SQL's grammar does not define equivalence formally
D. It is only hard when more than four tables are involved

**M6.** According to the lecture, what must be true for Apache Quickstep's look-ahead information-passing technique to apply?
A. The query must involve at least one self-join
B. The schema must be a star schema (one fact table, independent dimension tables)
C. The system must already have materialized the final result once before
D. The dimension tables must be larger than the fact table

## Hard

**H1.** In the worked example from the lecture, the newer index-nested-loop-join plan had an estimated cost of 800 (cheaper than the original plan's 1000) but what actual outcome triggered reversion on the next invocation?
A. The new plan's actual cost was also 800, matching its estimate exactly
B. The new plan's actual cost came in at 1200, worse than the original plan's actual cost of 1000
C. The new plan failed to execute due to a missing index
D. The new plan's actual cost was 750, slightly better, so no reversion occurred

**H2.** What synthetic operator does Plan Stitch introduce purely for search purposes (never for actual execution), and what does it represent?
A. A "merge" operator representing a mandatory materialization point
B. An "OR" operator indicating that the sub-plans beneath it are logically equivalent alternatives
C. A "fork" operator that always executes both branches in parallel
D. A "checkpoint" operator that persists intermediate state to disk

**H3.** How does Apache Quickstep's look-ahead technique decide to reorder its fact-table join probes, per the lecture?
A. It consults a precomputed, static cost model built entirely before query time
B. It builds Bloom filters on dimension tables, passes them to the fact-table side, and samples their actual selectivity before the real probes run, reordering based on which is more selective
C. It always probes dimension tables in alphabetical order of their names
D. It waits until the query completes once, then reorders for the next invocation only

**H4.** What distinguishes "replanning the current invocation" (Category 2 in the lecture) from "pivot points" (Category 3)?
A. Category 2 always restarts from scratch; Category 3 never does
B. Category 2 round-trips back to the optimizer mid-query when divergence is detected; Category 3 bakes alternative pre-planned paths into the plan up front so no optimizer round-trip is needed at runtime
C. Category 2 only applies to OLTP queries; Category 3 only applies to OLAP queries
D. There is no real distinction — the lecture treats them as the same technique under two names

**H5.** What additional mechanism does proactive reoptimization add on top of parametric optimization, per the lecture?
A. A requirement that all sub-plans be logically equivalent, which parametric optimization does not require
B. Explicit "bounding boxes" on acceptable divergence between planning-time assumptions and observed reality, triggering a fallback to full reoptimization if exceeded
C. A hard limit of exactly two candidate plans, down from parametric optimization's unlimited branching
D. The elimination of any runtime condition checking, replacing it with a fixed schedule

## Very Hard

**V1.** The lecture argues optimizer-as-a-service architectures (like Orca or Calcite) face specific friction adopting the AQO techniques covered. What is the underlying reason given?
A. Orca and Calcite do not support SQL parsing
B. These architectures are deliberately decoupled from any one execution engine, but AQO techniques require the optimizer and execution engine to be co-designed so the optimizer knows which runtime-switching strategies the engine can actually support
C. Orca and Calcite only generate logical plans, never physical plans, so AQO is structurally impossible
D. AQO techniques require a closed-source execution engine, which Orca and Calcite are not

**V2.** Redshift's compiled-code-fragment caching (Section 6) is described as a conceptual cousin of Plan Stitch, but operating at a different level. At what level does Redshift's technique operate, and across what scope can fragments be reused?
A. At the logical-algebra level; fragments are reused only within a single query's own execution
B. At the compiled-code level; fragments are reused across different queries and even different customers sharing the same access-method-and-predicate shape against a column-store table
C. At the storage-format level; fragments are reused only for identical byte-for-byte queries
D. At the network-protocol level; fragments represent cached RPC responses, not code

**V3.** Suppose a star-schema query's dimension-table Bloom filters are built and sampled as Quickstep describes, and sampling reveals dimension table D2 is far more selective than D1, even though the optimizer's pre-execution statistics predicted the opposite. What does the lecture's description imply Quickstep would do, and at what point in execution?
A. Nothing — Quickstep only acts on information gathered after the probes have already run
B. Reorder the join so the more-selective D2's probe happens before D1's, and it can make this decision before executing either probe, since the filters and sampling already supply the needed information
C. Discard the query and restart it from the SQL parsing stage
D. Request a full re-ANALYZE of both dimension tables before proceeding

**V4.** The lecture states that Plan Stitch's search method is a bottom-up dynamic-programming search "the same way we did with System R." What is the key implication of calling it bottom-up DP rather than, say, an exhaustive enumeration of all stitched combinations?
A. It guarantees finding the single cheapest possible stitched plan across all logically equivalent combinations, with no risk of missing a better plan
B. It builds up per-level cost decisions incrementally (cheapest choice at each level feeding into the next), trading exhaustive guarantees for tractable search cost — consistent with the lecture's statement that Plan Stitch is not guaranteed to find a better plan than the best one already seen
C. It requires no cost information at all, relying purely on heuristics
D. It is identical in all respects to Cascades' top-down search, just renamed

**V5.** Considering the lecture's three-category framework (future invocations / current invocation / pivot points) together with its emphasis on cost-vs-flexibility tradeoffs, which statement best characterizes why no single category "wins" universally?
A. Pivot points always win because they require no optimizer round-trip
B. Reversion always wins because it is the cheapest to implement
C. Each category trades off re-search cost against plan-quality flexibility differently (pivot points push cost to planning time for near-free runtime decisions; full replanning pays optimizer cost again but can escape any plan shape; reversion and stitching sit in between), so the right choice depends on how cheap re-search is relative to how wrong the original plan might be
D. Plan Stitch always wins because it is the only technique proven to run in production today
