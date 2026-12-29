---
title: "Lecture 15 — Query Optimizer Implementation 3"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 15
tags: [book-notes, database-systems, query-optimization, course-notes]
status: done
---

# Lecture 15 — Query Optimizer Implementation 3

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #15: "Query Optimizer Implementation 3." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #15 - Query Optimizer Implementation 3](https://www.youtube.com/watch?v=anVC4AJeXqw), CMU Database Group channel, published 2 years ago, 2.7k+ views, runtime 43:13. Slides/Notes: linked from [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/). Fetched (full transcript extracted) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.
>
> **Notably shorter than the course's usual runtime.** At ~43 minutes, this lecture runs roughly half the length of most other 15-721 sessions (typically 80-90 minutes). It is the third and final lecture in the optimizer-implementation arc (Lectures 13-15) and functions as a wrap-up on the topic of *adaptive* query optimization, rather than introducing a large new architecture — consistent with its shorter runtime. The YouTube comments on this video (visible as of this note's fetch) explicitly flag that **"S2024 #16" does not exist** in the public playlist; the course jumps directly from this lecture to Lecture 17.

> [!summary] One-line takeaway
> Because a query optimizer must commit to a plan before execution using only statistical estimates that are frequently wrong by orders of magnitude, every adaptive query optimization (AQO) technique in this lecture is a different answer to the same question — *given that my plan might be bad, when and how do I use what I observe while running it to fix things* — ranging from "remember what worked last time" (reversion, plan stitching) to "fix the query I'm running right now" (replanning) to "bake multiple candidate paths into the plan itself and pick at runtime" (parametric optimization, proactive reoptimization).

## Why this matters
This lecture closes the three-part optimizer-implementation arc that began with top-down/bottom-up search frameworks ([[Lecture 13 - Query Optimizer Implementation 1]]) and continued with specific production optimizer architectures ([[Lecture 14 - Query Optimizer Implementation 2]]). Where those two lectures assumed an optimizer that plans once, before execution, and never revisits that decision, this lecture explicitly breaks that assumption: it names the core reason optimizers go wrong (inaccurate cardinality estimation feeding bad join orderings) and surveys the space of techniques real systems use to detect and correct for it *during or after* execution, rather than solely *before* it. It also sets up the next lecture (cost models) directly — Pavlo repeatedly defers the question of *why* cardinality estimates are wrong to "next class," using this lecture instead to answer *what you do once you already know they're wrong*. After this lecture, the course's public playlist skips a number — **Lecture 16 was never published** (confirmed by multiple viewer comments on the source video itself) — and jumps to [[Lecture 17 - Google BigQuery and Dremel]], which pivots the course from building optimizer theory and implementation to profiling real, production-scale analytical systems (BigQuery/Dremel, and later Redshift). This lecture is therefore the last stop in the course's "how do you build a query optimizer" arc before it turns to "how do real systems actually operate at scale."

## Direct quotes from the source
> [!quote] On why plans generated up front can be wrong
> "what we think is the best plan during the uh during this optimization phase before we even start running it may actually be incorrect right because... there's some assumptions we have to make about what the database and what our environment looks like but these things can change over time."

> [!quote] On the recurring root cause
> "the biggest problem we're always going to have is... we're going to get the join order incorrect... and the reason why we're going to [select an] incorrect ordering is because we're going to have inaccurate cardinality estimation."

> [!quote] On the core definition of adaptive query optimization
> "rather than just rely on our statistical models that are estimations or approximations of what the data looks like, we're trying to use the data we've collected while we actually execute the query to then help us make a decision about what the right plan should be."

> [!quote] On the undecidability problem plan stitching must work around
> "determining whether any arbitrary logical expressions or logical sub plans are equivalent has been shown to be undecidable... there's no algorithm that exists [that] has been proven [to] always give the correct answer."

> [!quote] On why the optimizer and execution engine can't be designed independently
> "it's just not... you don't want to implement your optimizer and your execution engine completely separately from each other — it's sort of a symbiotic relationship... you build your optimizer around what your execution engine can actually do."

## The chapter in full (so you never need to go back to the source)

### 1. Why plans generated up front can become wrong (0:00–3:31)
Pavlo opens by contrasting the "classic" optimizers covered so far — parse SQL, run it through the optimizer, generate one plan, *then* begin executing — with the reality that the assumptions behind that plan (physical design, data distribution, parameter values in a prepared statement, freshly recomputed statistics) can all change after the plan is generated, or can simply have been estimated wrong in the first place. The single most expensive and most common failure mode in analytical workloads is an incorrect **join order**, which traces back to **inaccurate cardinality estimation** — the optimizer's guess for how many tuples a join will produce can be off by orders of magnitude from reality (cost-model mechanics deferred explicitly to the next lecture).

### 2. The motivating example and the core AQO idea (3:31–6:49)
A worked illustration: a four-way join (A, B, C, D) with a `WHERE` clause on B and D. The optimizer estimates one join's output cardinality at 1,000 tuples; at runtime, it actually produces 100,000 — two orders of magnitude off. The question for the lecture: *if the database knew the true cardinality while executing, could it change the join ordering, the join algorithm, or the access method below the join to get closer to optimal?* This motivates the general technique: **adaptive query optimization (AQO)**, synonymous in the literature with **adaptive query processing** — using data observed *during* execution, not just pre-computed statistics, to decide (or re-decide) the right plan. Mechanically this can mean throwing away the whole plan and starting over, or modifying only a sub-plan at specific materialization points.

### 3. Piggybacking statistics collection on normal execution (6:49–9:29)
A scan operator evaluating a predicate is, mechanically, doing much of the same work `ANALYZE` does (a sequential pass over the data to build statistical models). Rather than treating predicate evaluation and statistics collection as separate activities, a system can piggyback: update histograms/selectivity estimates *while* the scan is already running for a different reason. The resulting corrected information can be used two ways — to help the **current** query's own plan, or merged back into the **global catalog** to help **future** queries. This distinction organizes the rest of the lecture into three broad categories: (1) techniques that improve **future invocations**, (2) techniques that fix the **current invocation**, and (3) techniques that bake alternative strategies directly into the plan at **pivot points** so no re-optimization round-trip is needed at all.

### 4. Category 1, technique A — Reversion-based plan correction (9:29–16:17)
The simplest form of AQO: the database maintains an execution history table (what plan was generated, its estimated cost, and the actual observed cost/metrics) — a feature present in commercial systems like DB2, Oracle, and SQL Server. Using the running example: a cached plan (sequential scans + hash joins, estimated cost 1,000, matching actual cost) works fine until a DBA adds indexes on columns used in the `WHERE` clause. The optimizer, re-invoked, now picks a different plan (index nested-loop joins, estimated cost 800 — cheaper on paper) but it actually runs at cost 1,200 — worse than the original. Because this regression is recorded in the execution history, the **next** invocation of the same query reverts to the plan that is empirically known to perform better, rather than trusting the new estimate. This is coarse-grained and "all or nothing" — it has been in SQL Server and (per the lecture) Oracle since roughly 2012-2013.

### 5. Category 1, technique B — Plan Stitching (16:17–30:04)
Introduced as a refinement of reversion, drawn from a Microsoft research paper the course assigns (Pavlo verbally attributes it to SIGMOD during the lecture; the published paper, "Plan Stitch: Harnessing the Best of Many Plans" by Ding, Das, Wu, Chaudhuri, and Narasayya, is actually **VLDB 2018** — see the editorial correction below). Instead of reverting wholesale to one old plan, Plan Stitch identifies **logically equivalent sub-plans** across multiple previously-executed plans (not necessarily from the same query invocation) and recombines their cheapest pieces into a new "stitched" plan that can beat every individual historical plan.
- **Equivalence detection**: relies on relational-algebra rules (e.g., inner joins are commutative, so `A ⋈ B ⋈ C` and `C ⋈ B ⋈ A` are recognized as equivalent). Determining logical equivalence of arbitrary sub-plans in general is **undecidable** — no algorithm is guaranteed correct in all cases — so the system falls back on heuristics (e.g., sub-plans touching different tables can never be equivalent) plus the native SQL Server optimizer's own validity checks, trading search exhaustiveness for tractability.
- **Search-space encoding**: equivalent sub-plan alternatives are connected via a new, search-only **OR operator** (never used for actual execution) that marks "either of these paths below me is valid." Building this out for the worked A-B-C-D example produces a branching tree of alternative join orders/algorithms/access methods (hash join vs. nested-loop join; sequential scan vs. index scan) wherever two historical plans diverged but remained logically equivalent.
- **Search method**: a bottom-up dynamic-programming search — directly analogous to the System R-style, level-by-level DP search covered earlier in the arc — picks the cheapest path at each level using recorded per-operator runtime costs, then proceeds to the next level. Worked through the example: sequential scan on A feeds into a hash-join-vs-nested-loop OR node (hash wins); for the indexed access path on B, the presence of an index flips the winner to nested-loop. The reconstructed stitched plan in the worked numeric example totals cost 750 versus 1,000 for the best single historical plan — a concrete improvement from recombination alone.
- **Guarantees and caveats**: not guaranteed to find a better plan than the best one already seen, and not guaranteed to always produce a valid plan (heuristic equivalence detection can be wrong). The paper reportedly stitched 75-100% of all plans together across its evaluated workloads. Also useful when physical design changes invalidate a cached plan (e.g., an index gets dropped) — rather than discarding the whole plan, usable fragments can still be harvested for the stitched replacement.
- **Pavlo's engineering critique**: Plan Stitch runs as a *separate* search infrastructure alongside SQL Server's own Cascades-style top-down optimizer, rather than being integrated into the optimizer itself — he flags this duplication of search machinery as an awkward engineering choice, speculating it would be more elegant folded directly into the optimizer component. He also states he does not believe Microsoft runs Plan Stitch in production as described, calling it a research-paper-stage technique (external confirmation in the "community perspective" section below).

### 6. A related industry technique — Amazon Redshift's code-fragment caching (27:36–30:04)
Introduced as a conceptual cousin of plan stitching, but operating at the **codegen level** rather than the physical-plan level. Redshift (built on ParAccel) compiles physical query plans to C/C++ and invokes a real compiler (the lecture notes this is effectively forking something like GCC) to produce machine code — making compilation the dominant cost of the approach. To amortize this, Redshift caches compiled code fragments (e.g., a scan with predicate `b.val = ?`) and reuses the cached fragment across invocations of the *same* query **and across different queries, even different customers**, whenever they share the same access-method-and-predicate shape against a column-store table. This is framed as fragment-level stitching/reuse of compiled artifacts rather than logical sub-plans.

### 7. Category 1, technique C — IBM DB2's LEO (the Learning Optimizer) (30:04–31:10)
A feedback-loop system: the optimizer's cardinality estimates are recorded when a plan is generated; if, during execution, observed cardinalities diverge significantly from the estimate, that divergence is recorded; after the query completes and its result is returned to the caller, LEO updates its own cost-model statistics with the newly observed information — directly improving estimates for similar future queries. Pavlo notes LEO is **shipped in production DB2** today, making it one of the earliest commercial examples of applying AQO-style techniques (confirmed as dating to the early 2000s in the community-research section below).

### 8. Category 2 — Replanning the current invocation (31:10–33:00)
Having covered techniques that help *future* invocations, the lecture turns to fixing the *currently running* query. If observed execution behavior diverges substantially from the cost model's prediction mid-query, the system can: (a) abandon the remaining plan and generate a brand-new one from scratch (wasteful if near the end — "obviously if you're at the last operator then that's a bad idea, you just let it finish"), or (b) preserve already-completed, expensive work (e.g., a completed join) and ask the optimizer to re-plan only the remaining portion (e.g., the ordering of the other 99 joins in a 100-way join). Both routes go back to the optimizer, distinguishing this category from Category 1 (no optimizer round-trip needed) and Category 3 below (also no round-trip, but pre-planned).

### 9. Category 2, worked example — Apache Quickstep's look-ahead information passing (33:00–36:00)
Apache Quickstep (an embedded analytical engine from the University of Wisconsin, later an Apache incubator project that the lecture notes appears to have gone dormant/been removed from the incubator) implements **look-ahead information passing**, applicable specifically to **star schemas** (one fact table, multiple dimension tables — not arbitrary join graphs). Before scanning the fact table or building hash tables for the join, the engine scans the dimension tables and generates **Bloom filters** for each (a technique the lecture connects to prior coverage of Bloom filters in join algorithms, tracing to Vectorwise). These filters are passed to the fact-table side, where **sampling** is used to estimate each filter's actual selectivity *before* any hash-table probe is executed. If this sampling reveals that a dimension table assumed less selective is actually more selective, the engine **reorders** the join probes to do the more-selective (more tuple-eliminating) probe first — a decision made entirely before execution of the probes begins, using the already-built hash tables and filters as the source of truth rather than static statistics.

### 10. Category 3 — Plan pivot points: parametric optimization (36:00–38:04)
The final category: bake multiple candidate sub-plans into the query plan itself at specific points, connected by a synthetic **"choose plan"** operator containing conditional logic (not limited to two branches) that picks a path at runtime based on observed data characteristics — no optimizer round-trip at all. **Parametric optimization**, the first and oldest of two named techniques here, dates to **1989** and originates from the **Volcano project** (the same lineage as the Volcano iterator model and the Cascades-style optimizer architecture covered in prior lectures) — the lecture flags this early adaptive-optimization work as highly influential on everything that followed. Mechanically: for a pipeline where multiple algorithm choices would matter a lot (e.g., nested-loop join for small inputs vs. hash join for large inputs), the optimizer generates both sub-plans ahead of time; the choose-plan operator's condition inspects the actual cardinality of the operator below it at runtime and picks accordingly. The hard part, per Pavlo, is tuning the actual threshold in the condition — described as trial-and-error and hardware-dependent — but the technique's benefit is that no data already processed is discarded and no optimizer invocation is needed mid-query.

### 11. Category 3, technique 2 — Proactive reoptimization (38:42–41:09)
A more sophisticated combination of pivot-point switching (Section 10) and full replanning (Section 8): the optimizer generates switchable sub-plans as before, but additionally computes **bounding boxes** — explicit thresholds bounding how far the runtime-observed data can diverge from the planning-time assumptions before the choice is considered unreliable. During execution, statistics are collected as usual; if they stay within the bounding box, the system switches among the pre-generated plan paths exactly as in parametric optimization. If observed data falls **outside** the bounding box — the assumptions are "way out of whack" — the system falls back to full reoptimization, at which point it can additionally decide whether to **pin** (preserve) already-executed, expensive portions of the plan or discard everything and restart.

### 12. Industry adoption, the optimizer-as-a-service tension, and closing (41:09–42:32)
Pavlo frames AQO's overall appeal plainly: it does not require getting everything right at the very beginning, because the system can self-correct while running — deferring the deeper "why do cost models get this wrong" discussion explicitly to the next lecture on cost models. He stresses that an optimizer and execution engine built independently of each other cannot support AQO well; the two must be co-designed, because the optimizer needs to know exactly which runtime switching/discarding strategies the execution engine can actually support. This is specifically why he suspects applying these techniques becomes "tricky" for **optimizer-as-a-service** architectures like **Orca** or **Calcite**, which are deliberately decoupled from any one execution engine. On commercial adoption: all major database vendors now support *some* form of AQO, mostly added within roughly the last three to four years relative to the lecture (DB2's LEO being a much earlier, early-2000s exception); Oracle, SQL Server, and (per the lecture) Teradata are named as supporting it. Pavlo states that, to his knowledge, **PostgreSQL and MySQL cannot do this** (see the community-perspective nuance on Postgres below), nor can any of the newer open-source systems built over the last decade. The lecture then closes, previewing that the next class covers cost models and "why they're so bad."

### 13. Editorial note on transcript quality — end-of-lecture music bleed-through
The auto-generated transcript's final ~40 seconds (roughly 42:32–43:11, after the substantive lecture content ends) consists of what appears to be unrelated song lyrics, almost certainly bleed-through from background/outro audio misrecognized as speech by YouTube's auto-captioning — the same artifact noted in this course's [[Lecture 8 - Query Scheduling and Coordination|Lecture 8]] note. It contains no instruction-like text directed at any reader or system and was not acted on; it is omitted from the summary above.

### 14. Editorial correction — Plan Stitch's actual venue
The lecture verbally attributes the Plan Stitch paper to "SIGMOD." A web search for the paper (Ding, Das, Wu, Chaudhuri, Narasayya, "Plan Stitch: Harnessing the Best of Many Plans") confirms it was published in **PVLDB (Proceedings of the VLDB Endowment) Volume 11, 2018** — i.e., **VLDB 2018**, not SIGMOD. This is noted here as a correction to a specific, checkable factual claim in the transcript, consistent with this note series' practice of flagging apparent misattributions rather than silently repeating them.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| Adaptive query optimization (AQO) / adaptive query processing | Using data observed during execution (not just pre-computed statistics) to decide or re-decide a query's plan; synonymous terms in the literature. |
| Three AQO categories (this lecture's framing) | (1) Improve future invocations (reversion, plan stitching, LEO); (2) replan the current invocation (full restart or partial replan); (3) pivot points baked into the plan at planning time (parametric optimization, proactive reoptimization). |
| Reversion-based plan correction | Store plan + cost history; if a newly generated plan performs worse than a prior one, revert to the historically better plan on the next invocation. Coarse, all-or-nothing. |
| Plan Stitch (Ding et al., VLDB 2018) | Combine logically-equivalent sub-plans from multiple historical plans into one new "stitched" plan, via an OR-operator search space and bottom-up DP, potentially beating any single historical plan. |
| Redshift code-fragment caching | Caches compiled (C/C++-to-machine-code) query fragments keyed by access pattern, reused across queries and customers sharing a column-store scan/predicate shape — amortizes expensive compilation. |
| IBM DB2 LEO | Production feedback-loop optimizer: compares estimated vs. actual cardinalities during execution and updates catalog statistics for future query optimizations. Shipped since the early 2000s. |
| Replanning the current invocation | On detecting large estimate-vs-observed divergence mid-query, either restart the whole plan or preserve completed expensive work and replan only the remainder — always round-trips back to the optimizer. |
| Apache Quickstep look-ahead information passing | Star-schema-only technique: build Bloom filters on dimension tables before probing the fact table, sample their real selectivity, and reorder probes accordingly — all before executing the probes. |
| Parametric optimization (Volcano project, 1989) | Pre-generate multiple candidate sub-plans and a synthetic "choose plan" operator with a runtime condition (e.g., on cardinality) that picks among them — no optimizer round-trip. |
| Proactive reoptimization | Parametric-optimization-style switching plus explicit "bounding boxes" on acceptable estimate divergence; falls back to full reoptimization (optionally pinning expensive completed work) if divergence exceeds the bounds. |
| Optimizer-as-a-service tension | Decoupled optimizer architectures (Orca, Calcite) make AQO harder because the optimizer and execution engine must be co-designed to know which runtime-switching strategies are actually supported. |

## Explain it simply (the Feynman test)
Think of planning a road trip using only a weather forecast and last year's traffic data. You pick the fastest-looking route before you even leave the driveway. **Reversion** is: if this new route turns out slower than the route you took last time under similar conditions, just go back to driving the old route next time. **Plan Stitching** is smarter: maybe this trip's first half (through the mountains) was genuinely faster on the new route, but the second half (through downtown) was faster on the old route — so you mentally splice together "new route for the mountains, old route for downtown" into a route neither trip actually drove, because you have enough history from different trips to know both halves separately. **LEO** is keeping a running diary of "the forecast said X, but it was actually Y" so your *future* forecasts get better, even if this specific trip is already over. **Replanning the current invocation** is pulling over mid-drive, admitting the GPS was wrong about traffic, and recalculating a new route for the rest of the trip — but not redoing the miles you've already driven. **Parametric optimization** is deciding *before* you leave: "if it's raining, take the highway; if it's dry, take the scenic route" — both routes are already mapped out, you just pick at the fork based on what you actually observe when you get there. **Proactive reoptimization** adds: "...and if conditions are *way* weirder than either forecast assumed — like a surprise blizzard — throw out both pre-planned routes and call for a brand-new recalculation."

## First-principles breakdown
**Claim**: a query optimizer should be allowed to revise its plan using information gathered during execution, not just information available before execution starts.

**Decomposition into more basic truths**:
1. *Pre-execution cost estimates are structurally bounded in accuracy.* A cost model's cardinality estimates are derived from histograms and samples computed at some point in the past (the last `ANALYZE`), not from the data as it exists right now, and definitely not from how a specific join's selectivity will actually behave once applied. No amount of effort invested purely in the pre-execution estimation step can close a gap caused by data that has since changed, or by inherent estimation error compounding across multiple joins — this is a ceiling on *any* purely static optimizer, not a solvable bug.
2. *Execution itself generates exactly the information the estimate was trying to approximate.* The moment a predicate is actually evaluated against real tuples, the true selectivity is known with certainty for that execution — not estimated. This is "free" information in the sense that the work (the scan) was happening anyway; AQO's central move is refusing to discard that information once the scan is otherwise done with it.
3. *Different granularities of "revise" trade search cost for plan quality, and no single granularity dominates.* Reversion costs almost nothing to apply but only ever chooses among whole plans already tried. Plan Stitch does real search (bottom-up DP over an OR-encoded space) to recombine sub-plans, costing more computation for potentially better plans. Parametric optimization and proactive reoptimization push the cost to planning time (build multiple sub-plans up front) to make the runtime decision near-free. Full replanning pays the optimizer's full cost again, but can escape a plan shape that no amount of sub-plan recombination could fix. The right choice is a function of how cheap re-search is relative to how wrong the original plan might be — this lecture's three "categories" are really three points on that one cost-vs-flexibility tradeoff curve, not three unrelated techniques.
4. *Co-design between optimizer and execution engine is not optional once you adopt any of this.* A pivot-point operator, a pinned partial result, or a mid-flight replan all require the execution engine to expose hooks (checkpointable state, discardable intermediate results, multiple compiled code paths) that a purely "execution engine built independently of the optimizer" would have no reason to provide. This is why the lecture singles out optimizer-as-a-service architectures (Orca, Calcite) as a specific friction point: decoupling is exactly the architectural choice that AQO's co-design requirement cuts against.

**What's empirically grounded vs. anecdotal**: LEO's status as a shipped, production DB2 feature and Plan Stitch's status as a published, benchmarked (if not confirmed production-shipped) Microsoft Research result are both independently verifiable (see Sources below). The claim that PostgreSQL and MySQL have no AQO capability is the instructor's own informal knowledge as stated in the lecture ("to the best of my knowledge") and is nuanced, not contradicted, by a real but non-core community extension — see the community-perspective section. The claim that Microsoft does not run Plan Stitch "in production like this" is explicitly flagged by the instructor himself as his own belief, not an asserted fact.

**Where the rebuild reveals a boundary condition**: Apache Quickstep's look-ahead information passing works specifically *because* it restricts itself to star schemas — a fact table plus dimension tables, where Bloom filters built cheaply on the (typically much smaller) dimension side can usefully predict fact-side selectivity before any expensive probe runs. The lecture is explicit that this does not generalize to arbitrary join graphs or tree-shaped schemas; this is the one technique in the lecture whose applicability is bounded by schema shape rather than by a general cost-vs-flexibility tradeoff.

## Visual representation
```mermaid
flowchart TD
    Q[Query arrives] --> OPT[Optimizer generates plan\nusing pre-execution cardinality estimates]
    OPT --> EXEC[Execution begins]
    EXEC --> OBS{Observed behavior\nvs. estimate?}
    OBS -- "matches estimate" --> DONE[Query completes normally]

    OBS -- "diverges: fix FUTURE queries" --> C1
    subgraph C1["Category 1 — benefit future invocations"]
        direction LR
        REV[Reversion:\nrevert to best historical plan]
        STITCH[Plan Stitch:\ncombine sub-plans via OR-encoded\nbottom-up DP search]
        LEO[LEO:\nupdate catalog stats\nfrom observed cardinalities]
    end

    OBS -- "diverges: fix CURRENT query" --> C2
    subgraph C2["Category 2 — replan current invocation"]
        direction LR
        FULL[Full restart:\ndiscard plan, re-optimize]
        PARTIAL[Partial replan:\npin completed work,\nreplan remainder]
        QS[Quickstep look-ahead:\nBloom filter + sampling\nreorders probes pre-execution]
    end

    OPT -- "planned in ADVANCE, no round-trip" --> C3
    subgraph C3["Category 3 — plan pivot points"]
        direction LR
        PARAM["Parametric optimization (1989):\nchoose-plan operator,\nruntime condition"]
        PROACT["Proactive reoptimization:\nsame + bounding boxes;\nfalls back to full reoptimize\nif divergence exceeds bounds"]
    end

    C1 -.-> NEXT[Next invocation of this\nor a similar query]
    C2 --> DONE
    C3 --> DONE
```

## Worked example — built directly in your vault
The lecture's clearest concrete, implementable mechanic is **reversion-based plan correction** (Section 4): maintain an execution history of (plan, estimated cost, actual cost) per query signature, and on a new invocation, compare the newly optimizer-generated plan's estimate against the best *actual* historical cost for an equivalent query — reverting to the historical plan if the new one would regress performance. This is small enough to simulate faithfully without a real query engine or optimizer.

`Examples/Lecture15-reversion_based_correction.py` implements:
1. A tiny in-memory **execution history store** keyed by query signature, recording every (plan_name, estimated_cost, actual_cost) ever seen.
2. A `choose_plan()` function reproducing the lecture's exact worked numbers: an original plan (hash joins, estimated 1000, actual 1000) and a new plan generated after an index is added (index nested-loop joins, estimated 800 — cheaper on paper — but actual 1200, a real regression).
3. The reversion decision rule: if the newly-optimizer-chosen plan's *actual* cost (once run, or looked up from history if already run before) would exceed the best actual cost already on record for this query, revert to the historical plan instead of adopting the new one.

```python
"""
Lecture 15 — Reversion-based plan correction demo, reproducing the lecture's
own worked numbers: hash-join plan (est=1000, actual=1000) vs. a newer
index-nested-loop-join plan that looks cheaper on paper (est=800) but
regresses in practice (actual=1200) after a DBA adds indexes.

shortcut: "running" a plan here just means looking up a pre-recorded actual
cost rather than executing anything real — there's no real optimizer, cost
model, or execution engine. This isolates only the revert/no-revert decision
rule itself. Upgrade: wire this into a toy cost model (e.g. the morsel
scheduler demo in Lecture 8's Examples/) if you want the estimate itself to
be computed rather than hand-supplied.
"""
from dataclasses import dataclass, field


@dataclass
class PlanRecord:
    name: str
    estimated_cost: float
    actual_cost: float


@dataclass
class ExecutionHistory:
    """Keyed by query signature; keeps every plan ever run for that query."""
    records: dict[str, list[PlanRecord]] = field(default_factory=dict)

    def record(self, query_sig: str, plan: PlanRecord) -> None:
        self.records.setdefault(query_sig, []).append(plan)

    def best_actual(self, query_sig: str) -> PlanRecord | None:
        history = self.records.get(query_sig, [])
        if not history:
            return None
        return min(history, key=lambda p: p.actual_cost)


def choose_plan(history: ExecutionHistory, query_sig: str,
                 new_plan: PlanRecord) -> PlanRecord:
    """Reversion-based plan correction: adopt the new plan unless a
    historically-recorded plan for this query actually performed better."""
    best_known = history.best_actual(query_sig)
    history.record(query_sig, new_plan)
    if best_known is not None and best_known.actual_cost < new_plan.actual_cost:
        return best_known  # revert — the new plan would regress performance
    return new_plan


def self_check():
    history = ExecutionHistory()
    sig = "SELECT * FROM a,b,c,d WHERE b.v=? AND d.v=?"

    # Invocation 1: original plan, hash joins — matches its own estimate.
    original = PlanRecord("hash_join_plan", estimated_cost=1000, actual_cost=1000)
    history.record(sig, original)

    # Invocation 2: DBA adds indexes on b.v and d.v; optimizer picks a new,
    # apparently-cheaper plan — but it regresses in practice.
    new_plan = PlanRecord("index_nl_join_plan", estimated_cost=800, actual_cost=1200)
    chosen = choose_plan(history, sig, new_plan)

    print(f"Original plan actual cost:  {original.actual_cost}")
    print(f"New plan estimated cost:    {new_plan.estimated_cost} (looked cheaper)")
    print(f"New plan actual cost:       {new_plan.actual_cost} (regression!)")
    print(f"Chosen plan after reversion check: {chosen.name} (cost {chosen.actual_cost})")

    assert chosen.name == "hash_join_plan", (
        "Expected reversion logic to revert to the historically better plan "
        "when the new plan's actual cost regresses — check choose_plan()."
    )
    print("Self-check passed: reverted to the historically better plan.")


if __name__ == "__main__":
    self_check()
```

Run it with `python3 Examples/Lecture15-reversion_based_correction.py`. Expected output confirms the function reproduces the lecture's exact scenario: despite the new index-nested-loop plan's lower *estimated* cost (800 vs. 1000), its *actual* cost (1200) is worse than the historical hash-join plan's actual cost (1000), so `choose_plan()` reverts to the hash-join plan for the next invocation — exactly the behavior Section 4 describes.

## Real-world implementation guide
1. **Instrument execution to record estimated-vs-actual at the operator level before attempting any AQO technique.** Every technique in this lecture (reversion, plan stitching, LEO, replanning, proactive reoptimization) depends on first having per-operator actual cardinality/cost data available at runtime — this is the common prerequisite, not an optional extra.
2. **Start with reversion before attempting plan stitching or full adaptive replanning.** It is the cheapest technique to implement (a lookup against execution history) and catches the single most damaging failure mode (a plan regression after a physical-design or statistics change) with minimal engineering risk.
3. **If you build sub-plan recombination (plan-stitch-style), budget for heuristics, not a complete equivalence checker** — the lecture is explicit that general sub-plan equivalence is undecidable, so any real implementation needs a bounded, conservative set of relational-algebra-driven rules plus validity checks from the existing optimizer, not an attempt at full generality.
4. **Treat optimizer/execution-engine co-design as a prerequisite, not an afterthought, for any pivot-point or mid-execution replanning technique** — a choose-plan operator, a pinned partial result, or a discardable intermediate result all require execution-engine hooks that must be designed in from the start; retrofitting this onto an execution engine built without them is exactly the friction the lecture flags for optimizer-as-a-service architectures (Orca, Calcite).
5. **For star-schema-shaped analytical workloads specifically, evaluate look-ahead Bloom-filter sampling (Quickstep-style) before investing in more general AQO machinery** — it is cheap (reuses filters already useful for join execution) and directly addresses the common case of guessing dimension-table join order wrong.
6. **Pick bounding-box-style thresholds (proactive reoptimization) empirically, and expect hardware dependence** — the lecture is explicit that tuning when to trust a pivot-point decision versus fall back to full reoptimization is trial-and-error, not a formula; don't assume a threshold tuned on one deployment's hardware transfers to another.

## What the source doesn't tell you — community perspective
- **Plan Stitch's actual publication venue is VLDB, not SIGMOD, and it reports a much larger result than the lecture's own small worked numbers.** The lecture verbally credits "SIGMOD" and shows an illustrative 1000→750 improvement; the real paper — Ding, Das, Wu, Chaudhuri, Narasayya, "Plan Stitch: Harnessing the Best of Many Plans," published in **PVLDB Vol. 11 (VLDB 2018)** — reports that, on TPC-DS and three real-world customer workloads, Plan Stitch reduced execution cost by **up to two orders of magnitude** compared to simple reversion-to-cheapest-historical-plan. A contemporaneous practitioner write-up (Brent Ozar's "Research Paper Week" blog) independently confirms Plan Stitch was implemented "in C# as a component on top of Microsoft SQL Server without requiring any changes to the engine" — i.e., as an external add-on, not a core engine modification — which corroborates Pavlo's own in-lecture skepticism that it runs as shipped production functionality today. Sources: [Plan Stitch paper, PVLDB Vol. 11 (PDF)](https://vldb.org/pvldb/vol11/p1123-ding.pdf); [Brent Ozar — Research Paper Week: Plan Stitch](https://www.brentozar.com/archive/2019/08/research-paper-week-plan-stitch-harnessing-the-best-of-many-plans/).
- **The lecture's claim that PostgreSQL "simply can't do this" is true of PostgreSQL core, but there is a real, non-trivial community extension that adds exactly this capability.** `postgrespro/aqo` on GitHub is an actively maintained patch-plus-extension (supporting PostgreSQL 9.6 through current master branches as of this fetch) that is explicitly described as "the extension of standard PostgreSQL cost-based query optimizer" whose "basic principle is to use query execution statistics for improving cardinality estimation" — i.e., a community-built AQO layer for exactly the system the lecture names as incapable of this. It requires patching and rebuilding PostgreSQL from source (not a drop-in extension), which explains why it hasn't changed the lecture's "PostgreSQL can't do this" framing for mainstream/managed Postgres deployments. Source: [postgrespro/aqo — GitHub](https://github.com/postgrespro/aqo).
- **SQL Server's actual shipped adaptive-optimization feature family (Intelligent Query Processing) is a different, narrower set of techniques than Plan Stitch, and has grown substantially since this lecture was recorded.** Microsoft's own documentation describes "Adaptive Query Processing" (introduced SQL Server 2017 / Azure SQL DB compatibility level 140: batch-mode adaptive joins, memory grant feedback, interleaved execution for multi-statement table-valued functions) as the production-shipped AQO family — and the current "Intelligent Query Processing" documentation (as of SQL Server 2025 / compatibility level 170) adds further features like Parameter Sensitive Plan (PSP) optimization and Optional Parameter Plan Optimization (OPPO), which use a "Multiplan" infrastructure conceptually similar to this lecture's parametric-optimization idea (multiple cached plan variants, dispatched at runtime based on parameter values) — but none of these correspond directly to Plan Stitch's sub-plan recombination. Source: [Microsoft — Enhancing query performance with Adaptive Query Processing in SQL Server 2017](https://www.microsoft.com/en-us/sql-server/blog/2017/09/28/enhancing-query-performance-with-adaptive-query-processing-in-sql-server-2017/); [Microsoft Learn — Intelligent Query Processing](https://learn.microsoft.com/en-us/sql/relational-databases/performance/intelligent-query-processing?view=sql-server-ver17).

## Deeper commentary — how this applies to your setup specifically
No specific user project or system context is available for this note, so this stays general. The practically useful habit this lecture teaches, independent of whether you ever build a query optimizer, is a debugging reflex: when a production analytical query that previously ran fine suddenly regresses after a schema change, an index addition/removal, or a statistics refresh, the right first question is not "is something wrong with my hardware or my data" but "did my database's plan-caching/adaptive-optimization layer revert, stitch, or re-plan this query, and did it get that decision wrong?" Most managed analytical warehouses (Snowflake, BigQuery, Redshift, modern SQL Server/Azure SQL) now have *some* adaptive behavior under the hood per this lecture and the community-perspective section above, and most expose query-plan history or "query insights" tooling that will show you exactly which historical plan a regression reverted from or to — treating AQO as an observable, inspectable layer rather than an invisible black box is the transferable lesson here.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before building or evaluating any AQO technique, confirm your execution engine actually records per-operator estimated-vs-actual cardinality/cost — this is the shared prerequisite for every technique in this lecture.
- [ ] Implement reversion-based correction first, as the cheapest and lowest-risk AQO technique, before attempting plan stitching, replanning, or pivot-point approaches.
- [ ] If recombining sub-plans across historical executions, budget explicitly for heuristic (not complete) equivalence detection — the underlying problem is undecidable.
- [ ] If adopting an optimizer-as-a-service architecture (Orca-, Calcite-style), evaluate up front whether it can expose the execution-engine hooks any chosen AQO technique needs — don't assume decoupling is free.
- [ ] For star-schema workloads, evaluate Quickstep-style Bloom-filter look-ahead information passing before more general (and more expensive) AQO machinery.
- [ ] When diagnosing a sudden query regression in a managed analytical warehouse, check its query-plan history/insights tooling for evidence of an adaptive-optimization decision (reversion, plan switch, re-plan) before assuming a hardware or data-volume cause.

## Questions / things to decide for your own vault
- Should this vault cross-link the AQO techniques here (reversion, plan stitching, parametric optimization) to the next lecture's cost-model content once [[Lecture 16 - Cost Models]] (or whatever its eventual title is) exists, given Pavlo explicitly defers "why cost models are wrong" to that lecture?
- Worth a dedicated "adaptive systems" tag cluster linking this lecture's techniques to any future lecture covering Snowflake's or BigQuery's own runtime-adaptive behavior, once those lectures' notes exist?

## Practice
- Exercises: [[Lecture 15 - Exercises]] / Answers: [[Lecture 15 - Exercises - Answers]]
- Quiz: [[Lecture 15 - Quiz]] / Answers: [[Lecture 15 - Quiz - Answers]]
- First-Principles Assignments: [[Lecture 15 - First-Principles Assignments]] / Answers: [[Lecture 15 - First-Principles Assignments - Answers]]

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec15` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/)
- [Plan Stitch: Harnessing the Best of Many Plans — PVLDB Vol. 11 (VLDB 2018, PDF)](https://vldb.org/pvldb/vol11/p1123-ding.pdf)
- [Brent Ozar — Research Paper Week: Plan Stitch: Harnessing the Best of Many Plans](https://www.brentozar.com/archive/2019/08/research-paper-week-plan-stitch-harnessing-the-best-of-many-plans/)
- [postgrespro/aqo — Adaptive Query Optimization for PostgreSQL (GitHub)](https://github.com/postgrespro/aqo)
- [Microsoft — Enhancing query performance with Adaptive Query Processing in SQL Server 2017](https://www.microsoft.com/en-us/sql-server/blog/2017/09/28/enhancing-query-performance-with-adaptive-query-processing-in-sql-server-2017/)
- [Microsoft Learn — Intelligent Query Processing (SQL Server)](https://learn.microsoft.com/en-us/sql/relational-databases/performance/intelligent-query-processing?view=sql-server-ver17)
- [LEO — DB2's LEarning Optimizer (Stillger, Lohman, Markl, Raman — original paper, PDF)](https://scispace.com/pdf/leo-db2-s-learning-optimizer-3a4f16wxks.pdf)

## Footnotes
No separate endnotes — all external references are listed in Sources above with inline attribution in the "community perspective" section.

## Claude's pick — what I'd flag as most important
- The three-category framing (Section 3: future invocations / current invocation / pivot points) is the single most useful organizing idea in this lecture — nearly every real-world AQO feature you'll encounter in any production database maps cleanly onto exactly one of these three buckets, and recognizing which bucket a feature is in tells you immediately what its cost/flexibility tradeoff looks like.
- Plan Stitch's workaround for undecidable sub-plan equivalence (Section 5) is worth remembering beyond this lecture — "the general problem is provably unsolvable, so fall back to conservative heuristics plus an existing validity-checker you already trust" is a reusable engineering pattern for any system facing an undecidable or NP-hard subproblem, not just query optimization.
- The optimizer/execution-engine co-design point (Section 12) is the lecture's most quietly important architectural claim — it directly explains *why* optimizer-as-a-service systems like Orca and Calcite, despite their other advantages, face real structural friction adopting AQO techniques, and it's a transferable lesson for any system considering decoupling a decision-making component from the component that must execute those decisions.

## Related
- Previous: [[Lecture 14 - Query Optimizer Implementation 2]]
- Next: [[Lecture 17 - Google BigQuery and Dremel]] — the course's public playlist has no Lecture 16 (confirmed by multiple viewer comments on this lecture's own source video); the numbering gap is in the original material, not an error in this note series.
- MOC: not yet built — this course's MOC note does not exist yet in this vault as of this unit's creation.
- Links note: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
