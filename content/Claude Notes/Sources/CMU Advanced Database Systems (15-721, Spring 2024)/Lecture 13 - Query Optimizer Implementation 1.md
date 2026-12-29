---
title: "Lecture 13 — Query Optimizer Implementation 1"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 13
tags: [book-notes, database-systems, query-optimization, course-notes]
status: done
---

# Lecture 13 — Query Optimizer Implementation 1

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #13: "Query Optimizer Implementation 1." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #13 - Query Optimizer Implementation 1](https://www.youtube.com/watch?v=DwX0X8CyBSg), CMU Database Group channel, published 2 years ago, 5.6k+ views, 1:23:31 runtime. Slides/Notes: linked from [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/) (the course site did not respond when checked in this session — likely needs a non-public network; not independently re-verified here). Fetched (full transcript extracted via YouTube's own auto-generated transcript, including chapter markers) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary. The lecture itself runs out of time before finishing its coverage of the Cascades framework and explicitly says it will "pick up again" at the start of [[Lecture 14 - Query Optimizer Implementation 2]] — this note covers exactly what was said in *this* lecture and does not borrow content from Lecture 14 to fill the gap.

> [!summary] One-line takeaway
> Because finding the truly optimal query plan is NP-complete (join ordering alone is NP-hard), every real query optimizer is a search problem under a time budget — and the history of query optimizer implementations is a steady progression from "hand-coded if/else heuristics" (Ingres, early Oracle) through "cost-based but structurally rigid" (System R's bottom-up dynamic programming) to "optimizer generators" that compile a declarative rule DSL into the search engine itself (Starburst's stratified search, Cascades's unified top-down search with memoization) — each step trading more implementation complexity for the ability to reason jointly about logical rewrites, physical algorithm choice, and physical properties (like sort order) that the previous approach had to bolt on as an afterthought.

## Why this matters
[[Lecture 0 - Course Overview and Logistics|Lecture 0]] named the query optimizer as the one semester-project component students build *collaboratively* rather than competitively (via the in-house OPD prototype, a DataFusion fork) — explicitly because, as Pavlo puts it here, "we can build the fastest engine but if our query plans are terrible then it's all wasted." This lecture is the direct technical foundation for that component, and the first of an explicit three-lecture arc: this lecture and [[Lecture 14 - Query Optimizer Implementation 2]] cover *how to implement* an optimizer (rules, search, rewriting), after which the course moves to cost models and cardinality estimation, and then to adaptive/dynamic query optimization (replanning mid-execution). It also closes the loop on [[Lecture 12 - Database Networking Protocols]], which was the last lecture of "core execution techniques" (vectorization, JIT, scheduling, networking) before the course pivots to this optimizer arc and then to reading papers about production systems for the rest of the semester.

## Direct quotes from the source
> [!quote] On why the optimizer is the hardest part of the system
> "we can build the fastest engine but if our query plans are are terrible then it's all it's all wasted... this is this this is the hardest piece... for people that are actually working on the query Optimizer here uh the new project you at this point you guys probably know more than I do."

> [!quote] On why "optimizer" is a misleading name
> "the whole problem of figuring out what's the optimal query plan is MP complete... and so that means that despite the name Optimizer we're never almost never going to really find the true optimal plan."

> [!quote] On the joke that sums up the field's difficulty
> "joke for query optimization is like if... you want to work on query optimizers and you can't hack it and doesn't work out then the backup plan could be rocket science — because query optimization is considered harder than rocket science; of course, databases don't blow things up in the air, so maybe that's debatable."

> [!quote] On why Oracle's early approach was marketing dressed as engineering
> "[Oracle] couldn't do cost based search so... the join order was whatever the order that the tables appeared in the actual SQL string, and they called that — or Larry Ellison would call that — a semantic Optimizer. So, good marketing."

> [!quote] On why nobody can actually implement the original Cascades paper
> "the reason why I don't have you read the original Cascades paper is that it's actually not that great... you can't actually take this paper and actually implement it. The best you could do is this thing from a master's thesis from 1998 at Portland State, where the first 30 pages tell you actually what Cascades is doing way better than the original paper does."

## The chapter in full (so you never need to go back to the source)

### 1. Framing: five approaches, in order of complexity (0:00–2:56)
Pavlo opens by placing this squarely as the hardest, most important part of a DBMS — and admits it's the part of databases he personally knows least about, telling the class "at this point you guys probably know more than I do" about query optimizers (a reference to students' OPD coursework). He recaps [[Lecture 12 - Database Networking Protocols|Lecture 12]]'s punchline (row-oriented protocols are fine for point lookups, columnar/Arrow-style transfer wins for bulk export) before laying out the next two weeks: this lecture and the next cover *how to implement* an optimizer — rule definition, search strategy, a little query rewriting — cost models proper are deferred to the following week, alongside the dynamic-programming join-ordering approach used by Hyper and Umbra ("the Germans"), and then adaptive query optimization (replanning mid-execution). Five optimizer-implementation approaches exist, in increasing order of complexity: (1) heuristic-based, (2) System R-style cost-based bottom-up search, (3) stratified search, (4) unified search (Cascades), (5) randomized search. Pavlo flags up front that randomized search is the one most likely to be cut for time ("nobody actually does this except Postgres, and Postgres only does it if you have [many] tables in your join") — the middle three (System R, stratified, unified) are the lecture's real focus, with stratified and unified described as "essentially equivalent" in spirit. (True to this framing, randomized search is in fact never reached in this lecture — see Section 24.)

### 2. Query optimizer objectives: logical vs. physical plans, and "cost" as a relative fiction (2:57–6:56)
The query optimizer (also called the query planner, or — in older systems/by "old people" — the query compiler, a 1970s term drawing the analogy of SQL-to-execution-plan being like a high-level language (C) compiling to machine code) must produce a **correct** physical plan with the **lowest estimated cost**. "Correct" is emphasized: a fast plan that returns the wrong rows is worthless (the lecture explicitly brackets off approximate query processing as out of scope here). "Cost" is in scare quotes because it's a relative, internal, system-specific metric (tuples read, CPU instructions, network traffic) almost never mapped to a real-world unit like wall-clock runtime — DB2 is cited as one of the few enterprise systems that will actually estimate expected runtime, but most systems (Postgres's EXPLAIN ANALYZE, SQLite, etc.) output a cost number that's meaningless outside that one system. The **logical plan** is the high-level relational-algebra-ish description of *what* to do (scan this table, join these two) without specifying *how* (which algorithm, which access method); the **physical plan** specifies the actual algorithm and depends on physical realities like whether data is sorted or how it's compressed on disk. The mapping is not 1:1: a logical join plus a logical ORDER BY can collapse into a single physical sort-merge join, but the reverse direction (physical back to logical) essentially never happens because it explodes the search space for no benefit. Earlier optimizers (Ingres, Oracle) sometimes skip the logical/physical distinction entirely and go straight from SQL text to physical plan; Starburst and Cascades maintain a clean separation.

### 3. Why this is NP-complete, and why the name "optimizer" is aspirational (6:57–10:44... continuing the opening framing)
Picking the optimal *join order* alone is proven NP-hard; the full plan-selection problem is NP-complete. The practical consequence: real optimizers almost never find the provably optimal plan except in trivial cases (`SELECT 1;` gets short-circuited by many systems without even reaching the optimizer; a single indexed point lookup is optimal because there's exactly one sane way to do it). The moment joins enter the picture, exhaustive search becomes infeasible, so every real system both (a) prunes the search space using heuristics it can't formally prove are safe, and (b) relies on a cost *model* — an estimate, not a measurement, of what a candidate plan would actually cost — because actually running every candidate plan to find out its true cost would be far too expensive. The cost model itself is imperfect: Pavlo previews next week's reading (from "the Germans") showing cardinality estimates degrade badly after as few as two joins, systematically underestimating tuple counts and steering the optimizer toward the wrong plan.

### 4. Heuristic-based optimization: what every system builds first (10:45–15:52)
For a brand-new database system built from scratch (not an established one), the heuristic-based optimizer is "probably what most almost everyone builds first," because it's just a sequence of if/else clauses pattern-matching the query plan and applying a known-good transformation — no cost model, no statistics, just codified human domain knowledge about what's generally a good idea. Pavlo calls out **MongoDB** as a real, still-shipping example of something *adjacent* to this (as of the lecture, pending double-checking): rather than true cost-based search, MongoDB generates multiple candidate plans, runs them competitively, and caches whichever one returns first; it reuses that cached winner for roughly the next 20 occurrences of a similar query before re-competing the plans. Pavlo is explicit this is "cleverly simplistic" rather than something to mock outright — it works specifically because OLTP-style workloads (e.g. "look up Andy's record," "look up Kyle's record") repeat the *same* query shape with different parameters, so a plan that won once will likely win again. The most obvious heuristic rules: apply the most selective/restrictive filter first (minimize wasted work downstream), and — for join ordering, if the system is lucky enough to have rough cardinality estimates available — swap join inputs so the smaller input comes first. Pavlo notes Oracle's very first implementation did *not* even do this cardinality-aware swap (see Section 6). Two of the three major US relational systems built in the 1970s (Ingres and Oracle) used purely heuristic optimization for a long time — Ingres until the mid-1980s, Oracle until the mid-1990s — while the third, IBM's System R lineage, went cost-based from the start (Section 7). (Two other contemporaneous relational systems are name-checked but not detailed: Sweden's **Mimer SQL** and Germany's **Adabas** — Pavlo says he doesn't know their internals.) A classroom aside confirms Michael Stonebraker built Ingres and later Postgres (literally "post-Ingres"); Ingres itself, per Pavlo, began as a grant-funded GIS ("interactive graphics") application before generalizing — consistent with Ingres's real documented name, **IN**teractive **G**raphics **RE**trieval **S**ystem.

### 5. Logical transformations: the heuristic rulebook, worked through an example (15:53–19:46)
Using a three-way join (artist–appears–album, looking up all artists on a given mixtape/album), Pavlo walks through the canonical heuristic rewrite sequence, each step applicable without any cost model:
1. **Split conjunctive predicates** — break a single filter on an `AND` expression into separate chained filter operators.
2. **Predicate pushdown** — push each filter as far down the plan tree as possible, ideally right above the table access it filters, so unneeded rows are discarded before any join processes them.
3. **Cartesian product elimination** — recognize an equality predicate sitting directly above a cross product and convert the pair into an inner/equi-join, which is always cheaper.
4. **Projection pushdown** — push projections down below join operators too, so only the columns actually needed downstream are carried between operators, minimizing data copied from one operator to the next.
These four or five steps are framed as **logical-to-logical** transformations that require no knowledge of *how* joins/scans will physically execute, and they are always a strict improvement over the naive canonical form produced by direct SQL→relational-algebra translation. A class question raises a genuine edge case: if a predicate's evaluation is itself very computationally expensive, pushing it down (and therefore evaluating it against more rows) could in principle be a net loss — Pavlo agrees this is real, but points out you cannot know whether it is a net loss *without a cost model and statistics*, which a pure heuristic system by definition does not have.

### 6. Ingres's historical approach: rewriting SQL into single-value queries (19:47–25:28)
Pavlo presents this as "delightfully stupid" in the sense of "never do this today, but clever given 1970s constraints." Ingres's first version (c. 1973-75) **could not execute joins at all** — the example queries in contemporary papers are all simple point lookups (e.g. employee/department salary lookups). To handle a query with joins and an ORDER BY, Ingres rewrote the single SQL query into a sequence of **single-value queries** (one tuple, one table, at a time): it would run the first sub-query, materialize its one-row result into a temp table, substitute that concrete value into the next rewritten sub-query, run that, materialize into another temp table, and so on — iterating this process as a for-loop over however many rows a given stage produced. The genuinely clever part: because the optimizer/planner runs **fresh, per single-value query**, a given lookup could, in principle, take a different execution path than another lookup of the "same" query shape with different parameters — an early, accidental example of *adaptive* query optimization (a topic the course returns to explicitly the following week), even though this was far too slow to use as a general strategy. This "is to be" (heuristic) optimization style is the easiest to implement and debug (pure pattern matching, no cost estimation, no state), and for trivially simple queries nothing beats it on speed — but it degrades into "a nightmare to expand" once nested subqueries or nontrivial join ordering enter the picture, since there's no principled way to compare alternatives beyond hardcoded "magic constants."

### 7. Oracle's "semantic optimizer": good marketing for a heuristic (25:29–26:31)
Citing a passage from an unofficial biography of Larry Ellison (which quotes Stonebraker describing the 1980s Ingres/Oracle rivalry), Pavlo relays that Oracle's early optimizer, unable to do cost-based search, simply used the **order tables appeared in the SQL string** as the join order — and branded this as a "semantic optimizer" rather than admitting it was a heuristic fallback. IBM and Oracle both modernized toward cost-based approaches by the 1990s.

### 8. System R: the first cost-based optimizer (26:32–28:19)
Concurrently with Ingres/Oracle's heuristic approach, IBM Research built **System R**, producing the **first cost-based query optimizer**. The architecture: a heuristic stage identical in spirit to Section 5's logical rewrites, followed by **plan enumeration** that transforms logical operators into physical operators while trying to find the lowest-cost combination (Pavlo briefly misspeaks this as "physical to logical," self-corrects to "logical to physical"). This requires an actual cost model — estimates of what each candidate operator will produce/cost — and, notably, System R restricts its search to **left-deep join trees only**, excluding bushy or (by the lecture's account) effectively-redundant right-deep trees, specifically to keep the search space tractable on 1970s hardware. Pavlo flags that many systems *still* make this same restriction today as an inherited historical assumption, even though bushy plans are sometimes genuinely better and are structurally unreachable under a left-deep-only search. System R's design directly underlies IBM DB2 (the first commercial relational DB, early 1980s) and — per Pavlo — the open-source trio of Postgres, MySQL, and SQLite all do "something that looks and smells like" System R's approach today.

### 9. Plan enumeration: generative/bottom-up vs. transformative/top-down (28:20–30:20)
Two broad enumeration strategies exist, and Pavlo draws an explicit parallel to the earlier partitioned-vs-non-partitioned hash join debate from earlier in the semester — neither is objectively "right," but each has structural tradeoffs:
- **Generative (bottom-up)**: start with *no* physical operators in the plan, and iteratively assemble/inject operators upward until you reach the final output at the root — doing cost-based selection at each step as you build upward. System R and Starburst both work this way.
- **Transformative (top-down)**: start with the *goal* (the final output shape you want) and work downward, pruning and adding operators that will ultimately feed the root. Cascades uses this approach.
Both are, underneath, doing a form of **dynamic programming** — they differ in the order plans are constructed and in exactly how costing/pruning decisions get made along the way, which has real implications for what scope of the plan a given transformation can "see" when it fires.

### 10. System R's bottom-up plan enumeration, worked through the example (30:21–37:59)
System R breaks a query into **blocks** — units that could be a pipeline breaker or a nested subquery, i.e., some logical sub-plan of the overall query. Within a block, for each table touched, System R **independently** picks the best access path first (sequential scan vs. index scan — e.g., sequential scans for `artist`/`appears`, but an index-based lookup for `album` because an index exists on its name column) — this decision is made *before* join ordering is considered at all. It then enumerates all possible join orderings/algorithms as a full combinatorial product, immediately discarding any combination requiring a cartesian product (since one is almost never chosen anyway). The remaining combinations are explored bottom-up: starting from the unjoined base tables (each already assigned its access method), System R computes, level by level, all ways to join up to the next partial result, keeps only the lowest-cost option at each node, and proceeds upward — by the time it reaches the root (the fully joined output), a simple backward trace through the retained cheapest choices yields the chosen plan. **Three real limitations surfaced through class Q&A**: (a) this bottom-up DP approach is, per Pavlo, *only* practical for join ordering — other transformations (predicate pushdown, etc.) are either applied earlier as heuristic preprocessing, or as later touch-up passes (see Section 11), because inserting a new operator mid-search here would mean "going back" into an already-explored structure, which doesn't fit the bottom-up assembly model cleanly; (b) aggregation is handled by treating it as its own query block stacked above the join block, choosable independently (typically hash-based); (c) because access method is chosen *before* join ordering, System R cannot discover that a different access method (e.g. an index enabling a nested-loop join instead of a hash join) would have been better for a *different* join order than the one the independent per-table choice assumed — a structural disconnect the lecture explicitly says stratified and unified search both fix, by considering access methods and join order together.

### 11. The missing piece: physical properties, worked through sort order (38:00–42:44)
A genuine correctness-adjacent gap in the original System R dynamic-programming search: it has **no native notion of physical properties** (e.g., whether output is sorted) during the search itself. If the query needs output sorted by `artist_id` (an ORDER BY), a hash join — chosen purely because it was cheapest by the DP search — doesn't produce sorted output, while a *sort-merge join*, even if nominally more expensive in isolation, might have produced the needed sort order "for free." System R's actual fix is described as "sort of an afterthought": it keeps track of **two best plans** side by side — the cheapest plan overall, and (separately) the cheapest plan that happens to satisfy the needed physical property — then, at the very end, compares the cost of (cheapest-unsorted-plan + an explicit sort operator appended) against the cost of the separately-tracked cheapest-plan-that's-already-sorted, and picks whichever total is lower. This generalizes: Postgres is confirmed, per Pavlo reading its own source, to follow a similar pattern — pick join order via heuristics/cost-based DP first, then go back afterward and apply additional **physical-to-physical** transformations as a cleanup pass. The class also surfaces, and the lecture confirms, that this System-R-style search has no mechanism for the *rules themselves* to be aware of or propagate information about the data's physical properties as they're applied — that capability is specifically what the later stratified/unified approaches add.

### 12. Search termination strategies (42:45–46:56)
Because the search space is NP-complete and could in principle run forever, every system needs a termination rule, and several real strategies are described:
1. **Wall-clock timeout** — simplest; used by Postgres and others; caps optimizer runtime at a fixed duration regardless of plan quality reached.
2. **Cost-improvement threshold** — stop once additional search time yields diminishing returns (e.g., under ~10% improvement over a prior candidate); still needs a wall-clock backstop since "better" might never be found at all.
3. **Dynamically estimated budget based on query complexity** (e.g., allot more search time to a 20-table join than a 2-table one) — flagged as genuinely hard, since estimating how long a query *should* take to plan requires roughly the same information the plan itself is trying to determine.
4. **Exhaustion-based** — simply stop once there is nothing left to examine (no further permutations for a given sub-plan/group), a natural fit for Cascades's group-based structure (Section 22).
5. **Microsoft's transformation-count metric** — rather than any time-based metric, count the number of *transformations actually applied* and stop once a calibrated threshold is hit; Pavlo calls this "really clever" and "obvious after they say it," because it's **hardware-independent** (a cellphone and a high-end server converge on the same query plan, since the stopping condition isn't tied to wall-clock speed) and empirically tunable against real workloads. A class question asks whether cheap vs. expensive transformations are weighted differently in this count; Pavlo says he doesn't know and doesn't believe Microsoft's own public material specifies this.
The pros/cons split cleanly: this family of approaches (mostly meaning System-R-style bottom-up search) works well in practice and is what most production systems resemble, but by construction it cannot holistically examine every possible structural choice at once — e.g., restricting to left-deep trees can silently exclude the true optimal (bushy) plan, a cost paid deliberately to keep the search tractable.

### 13. Optimizer generators: from hand-written if/else to a compiled rule DSL (46:57–49:46)
Both heuristic rule engines and System-R-style search are, in real systems like Postgres, literally written as long chains of procedural if/else logic (Pavlo: reading Postgres's own planner/subplanner code, "it is like I do these checks, then I check these things, then I check these things"). This is hard to write correctly, error-prone, duplicates logic across similar checks, and makes it easy for one new rule to silently violate an assumption another rule relies on. The fix the field converged on in the late 1980s/early 1990s: **optimizer generators** — instead of hand-coding the pattern-check-and-transform logic directly, declare patterns and transformation rules in a high-level DSL, then have tooling *generate* the actual search-and-transform code from that declaration (explicitly analogous to the JIT/codegen approach the course covered for query execution). This decouples the team building the search engine from the team defining the rules, and centralizes all rules in one place for easier extension. The two flagship projects: **IBM Starburst** (still underlying parts of DB2 today) and **Exodus** → **Volcano** → **Cascades** (all three built by the same author, Goetz Graefe, with Cascades being his last and most refined iteration).

### 14. Stratified search vs. unified search: the real dividing line (50:03–54:01)
- **Stratified search**: apply a battery of heuristic (non-cost-based) transformations first — rules you *always* want applied, defined in the same DSL as everything else but fired unconditionally and early — then run a separate cost-based search afterward. Starburst/DB2 do this; so, per Pavlo, does Microsoft's actual implementation of Cascades in SQL Server, despite Cascades being conceived as a *unified* framework.
- **Unified search**: fold logical-to-logical and logical-to-physical transformations into **one** cost-based search stage, with no separate unconditional pre-pass. This is Cascades's design intent, and is inherently top-down.
Pavlo is explicit the deeper axis he actually cares about is **top-down vs. bottom-up**, not whether rules happen to live in one DSL or two — "the lines get blurry" repeatedly in real systems. A specific case raised by a student: is **Apache Calcite** stratified or unified? Calcite claims to be Volcano-based, but Pavlo says on inspection it "looks like Cascades," and he *thinks* (without having read the code recently) it does stratified search — applying always-wanted rules first, then a cost-based pass — but states this as a genuine uncertainty rather than a confirmed fact. A related clarifying Q&A: no, the DSL rules still don't let you write the transformation's actual logic in the DSL itself in practice — "nobody actually does that" — the transformation rule's *pattern-matching* can live in the DSL, but the rule body is still ordinary procedural code (C++ or whatever the host system is written in) that can "escape" the DSL when needed.

### 15. Starburst's two-stage design, and relational calculus (54:02–58:55)
Starburst (IBM, late 1980s) is presented as the first real stratified-search system. Stage 1 ("rewrite"): decompose the SQL query into blocks (as in System R), but — distinctively — **convert the query plan into relational calculus**, not relational algebra; this is a more expressive, mathematical form (existential quantifiers etc.) that maps less directly to executable code but, per Pavlo, allows certain classes of rewrites more naturally. A battery of rewrites is applied in this calculus form, which is then converted *back* into a logical plan (Starburst's own term: "query graph model"). Stage 2: a System-R-style bottom-up dynamic-programming search over join ordering, same as before. DB2 (at least the lineage descended from the Linux/Unix/Windows codebase — Pavlo notes DB2 actually comprises roughly four *entirely separate* codebases: z/OS, the original AS/400-era one from the 1970s, Linux/Unix/Windows, and a fourth Pavlo can't recall) still uses something built on Starburst's optimizer today; the LUW codebase specifically traces back to IBM's earlier **OS/2 Database Manager**, into which IBM later integrated the Starburst optimizer — Pavlo cites a well-regarded blog post by **James Hamilton** (who worked on both DB2 and later SQL Server, and went on to be a major figure in AWS infrastructure) documenting this history, linked from the lecture slides. A class question asks what practical advantage relational calculus offers over operating directly on physical/logical operators; Pavlo answers honestly that he doesn't know for certain, speculating it may simply be "a higher form that you can apply additional optimizations on." He also notes — citing IBM follow-up papers rather than the lecture's assigned reading — that Starburst's own engineers reportedly struggled writing transformation rules in its DSL, plausibly because reasoning in relational calculus is unnatural for most engineers.

### 16. Cascades: framing, and why the original paper is a bad primary source (59:38–1:03:56)
With roughly the last 20 minutes of the lecture, Pavlo turns to Cascades (explicitly warning the class they'll "pick up again" next class). Unified search means logical-to-logical and logical-to-physical transformations happen within one search stage; the central implementation challenge is that this generates an enormous number of transformations, so **memoization** becomes essential to avoid redundant recomputation. Before Cascades proper, Pavlo recaps **Volcano** (same author, Goetz Graefe): Volcano is "legendary" for defining the iterator (Volcano) execution model and the exchange operator for parallelism — but it *also* shipped its own optimizer generator doing top-down search, which, per Pavlo, essentially nobody uses today in practice (Calcite claims to be based on it, with the same caveat as Section 14). Cascades is explicitly flagged as a paper Pavlo does **not** assign to read because "it's actually not that great" and is effectively unimplementable as written — he instead directs students to the first ~30 pages of a **1998 Portland State master's thesis**, which he says explains what Cascades actually does far more usably than Graefe's own paper.

### 17. Volcano's top-down search, worked through branch-and-bound (1:00:00–1:03:26)
A top-down walkthrough: starting from the desired root output, transformation rules are applied to generate candidate physical/logical nodes top-down, with cost estimated incrementally as the search descends and sums back up toward the root. Two concrete pruning mechanisms are shown: (a) **physical-property enforcement** — if a branch requires sorted output and a candidate sub-plan (e.g. one rooted in a hash join) provably cannot deliver that property, the branch is cut immediately without further expansion; (b) **cost-based branch-and-bound** — if the cumulative cost of a partially-expanded branch already exceeds the best complete cost found so far (e.g., comparing a quicksort-plus-hash-join combination's running total against the cheapest fully-evaluated path found elsewhere), that branch is abandoned. Pavlo is explicit this is "classic branch and bound search, nothing fancy."

### 18. Cascades's four key ideas, building on Volcano's gaps (1:03:57–1:09:40)
Cascades keeps Volcano's top-down-with-branch-chaining structure but adds mechanisms specifically to avoid Volcano's full eager expansion (which "balloons" memory/compute for any non-trivial query):
1. **Optimization tasks as self-contained data structures** — each is effectively a struct/object bundling: the pattern to match, the transformation to apply on a match, the physical properties the rule guarantees or requires, and a priority.
2. **Priority-driven, incremental expansion** — rather than eagerly generating every possible child at once (as Volcano effectively does), Cascades introduces **placeholders** standing in for not-yet-examined parts of the search tree, expanded later and in a controllable order; the original paper (and the Portland State thesis) describe this priority as potentially **dynamic** — adapting mid-search based on what the plan is starting to look like — though Microsoft's real SQL Server implementation hardcodes priorities rather than adjusting them on the fly.
3. **Expression-tree optimization reused for WHERE-clause predicates** — CockroachDB (not Microsoft, per Pavlo) applies the *same* rule/search machinery it uses for the operator tree to optimize predicate expression trees too (e.g., recognizing `1 = 2` and rewriting it to the constant `false`), rather than maintaining a separate, bespoke expression-simplification pass.
4. **Selective history retention** — some transformations (like the `1=2 → false` example) are "always correct to apply" and you deliberately *don't* keep a record of having applied them, specifically to avoid uncontrolled growth of the search history/memo space.

### 19. Cascades terminology: expressions, groups, and multi-expressions (1:08:54–1:11:56)
A notational note up front: in Cascades, "expression" does **not** mean a WHERE-clause predicate (its everyday database meaning) — it means **an operation within the query plan**. A **logical expression** is something like "join A, B, and C" without committing to an order or algorithm; a **physical expression** is a fully-specified combination, e.g. "hash-join a sequential scan of table X against an index probe into table Y." The framework exploits standard relational-algebra **equivalence rules** (e.g., join commutativity: `A ⋈ B ≡ B ⋈ A`) to know which permutations are safe to explore. A **group** is the complete set of logical *and* physical expressions (plus required physical properties) that all produce some equivalent output — e.g., every way of expressing "the join of A, B, and C," both as different logical orderings and as every physical implementation derivable from them. A **multi-expression** is a *placeholder*: a node that says "something below me belongs here, but I haven't yet determined its internal detail" — e.g., "join AB with C" without yet specifying how AB itself is computed. Multi-expressions are the direct mechanism for reducing redundant exploration: in a bottom-up search, nothing can be a placeholder because you must fully materialize the bottom before building upward; in Cascades's top-down search, you can reason about and prune at a placeholder level without having fully expanded everything beneath it yet.

### 20. Transformation rules, implementation rules, and a worked pattern example (1:12:29–1:15:46)
In Cascades's own vocabulary: a **transformation rule** maps logical-to-logical (e.g. left-deep join rotated into right-deep); an **implementation rule** maps logical-to-physical (e.g. an equi-join converted into a concrete sort-merge join or hash join). Each rule has a **pattern** (the structure it looks for) and a **substitution** (the structure it produces). A worked example: a pattern matching two equi-joins forming a right-deep join tree, where each leaf is simply "some group" (an unspecified placeholder — could be a scan, could be another join, doesn't matter at the pattern level). A plan matching this pattern can be rewritten either by a transformation rule (rotate left-deep to right-deep, staying logical) or an implementation rule (commit the equi-joins to specific physical join algorithms). A class question immediately surfaces the obvious hazard: applying a logical-to-logical rotation rule that has an inverse (rotate right-deep back to left-deep) risks an **infinite loop** — flipping the same plan back and forth forever. The fix is the **memo table**: it records which transformations have already been explored (with their known costs) at each group, so the search recognizes "I've already been here" and avoids reapplying an already-seen transformation indefinitely.

### 21. The memo table, worked through a full example (1:15:47–1:20:19)
Pavlo works a complete join(A, B, C) example to show the memo table's actual bookkeeping. Starting at the root group (join A, B, C with no required physical property, for simplicity), a transformation produces the multi-expression "join (A,B) with C" — a placeholder with an unresolved left side. Descending into the "join A,B" placeholder, it further resolves into a placeholder structure "join A with B," which forces a descent into each base table's group: `A` can only be retrieved via the logical "get A" operator, which an implementation rule converts into either a sequential scan or an index scan on A; say sequential scan wins on cost (recorded in the memo as: multi-expression "A" → best physical plan = sequential scan, cost 10). The same process for B yields, say, sequential scan again, recorded similarly in the memo. Bouncing back up, a transformation rule now considers the commuted order ("join B with A" instead of "join A with B") — but because the memo **already holds the best-known cost for the A and B sub-groups**, the search does **not** need to re-descend into either; it just looks the answer up. Physical implementation rules are then applied to the now-resolved join of A and B — say a hash join wins, with total cost = cost(A) + cost(B) + join cost itself (Pavlo's illustrative numbers: 10 + 10 + ... = 80), recorded in the memo as the best physical plan for that multi-expression. The same process then repeats one level up to join the result with C, and the search can be cut off once any branch's cumulative cost exceeds the best complete cost found so far (Pavlo's example uses 125 as the cutoff bound) — branch-and-bound pruning, same principle as Section 17, now operating over the memo-backed group structure.

### 22. Loose ends, honestly flagged as open questions (1:20:20–1:21:38)
Several points are raised by students and answered candidly, without being fully resolved in-lecture:
- **What happens if a cost estimate turns out to be wrong at runtime** (e.g. an index access turns out far cheaper than the estimate assumed)? Per Pavlo, **most systems do nothing** — the already-chosen plan simply keeps running; next week's adaptive-query-optimization material covers systems that insert hooks into the plan to trigger mid-execution replanning, and some IBM systems feed runtime-observed statistics back so that the *next* occurrence of a similar query benefits from updated estimates — but this is a feedback loop across queries, not a mid-query correction.
- **How long should the memo state be retained?** In general, per Pavlo, the entire memo is thrown away once a query finishes optimizing, specifically because it's large — which is why he says he doesn't want the class's own optimizer project to try to persist it, but he flags this as a genuinely open design question ("how long should that be maintained for?").
- **The worked example omits the WHERE-clause predicate attached to each access path** — in a real implementation, predicates differ across occurrences of what looks like "the same" sub-plan, so a production memo/cache would need to key on the predicate too if it wants to reuse cached cost information safely across different queries.

### 23. Closing and pointer to real-world talks (1:21:39–1:22:53)
Pavlo acknowledges running over time again (a recurring pattern he's noted self-deprecatingly across the semester) and previews that next class resumes Cascades from here, covers randomized search (Postgres's genetic join-ordering algorithm, GEQO — which Pavlo says he's unsure he'll even bother teaching, since "nobody actually really uses it" and he describes Postgres's own implementation as "broken"), and then moves into how German research groups (Hyper, Umbra) handle subquery unnesting and hypergraph-based dynamic programming for join ordering. He recommends a YouTube playlist he curated of real vendor query-optimizer talks, singling out Microsoft's SQL Server talk as the single best one (alongside Hyper/Umbra's join-ordering approach, in his opinion the strongest real-world material on the topic), and Rebecca ("Becca") Taft's CockroachDB talk as the second-best, specifically because CockroachDB's real implementation does some things (like reusing the same search engine for WHERE-clause expression optimization, Section 18) that Microsoft's does not.

> **Editorial note on transcript quality and corrections.** The auto-generated transcript contains numerous ASR mis-transcriptions of proper nouns, corrected in this note's prose based on well-documented, verifiable database history: "Kiki melon University" → Carnegie Mellon University; "angress"/"Ingress" → **Ingres** (the actual historical system name, confirmed as INteractive Graphics REtrieval System); "mimer SQL" is itself likely correct (a real, if obscure, Swedish RDBMS); "adab boss" → **Adabas** (Software AG's German mainframe DBMS); "calite" → **Apache Calcite**; "cockroach GB"/"cooch GB" → **CockroachDB**; "os2"/"a900" → **OS/2** and the **AS/400**. The transcript's final ~30 seconds (from roughly 1:23:06 onward, after a "[Music]" marker) consists of unrelated song lyrics, almost certainly outro-music bleed-through misrecognized as speech — the same artifact flagged in [[Lecture 8 - Query Scheduling and Coordination]]'s and [[Lecture 12 - Database Networking Protocols]]'s transcripts. It contains no instruction-like text and was not acted on; it is omitted from the summary above. No text resembling an instruction directed "at the AI" was found anywhere in the transcript.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| Logical plan | High-level relational-algebra-style description of *what* to do (scan, join) — no algorithm specified. |
| Physical plan | Concrete algorithm + access method choice; depends on real data properties (sort order, compression). |
| Cost model | An internal, system-specific, usually unitless *estimate* used to compare candidate plans — not a measured real-world cost. |
| NP-completeness of query optimization | Join ordering alone is NP-hard; full plan selection is NP-complete — true optimality is essentially never achieved except in trivial cases. |
| Heuristic-based optimizer | If/else pattern-matching on the query plan, codifying human domain knowledge; no cost model. First thing most new systems build (Ingres, early Oracle, arguably MongoDB). |
| Predicate/projection pushdown, conjunctive-predicate splitting, cartesian-product elimination | The canonical logical-to-logical heuristic rewrite rules, applicable without a cost model. |
| Ingres's single-value-query rewriting | Historical (1970s) technique: decompose a multi-table query into a chain of single-tuple, single-table queries, re-planned and re-optimized on every iteration — an accidental ancestor of adaptive query optimization. |
| Oracle's "semantic optimizer" | Marketing term for a heuristic optimizer that used SQL-string table order as join order, lacking true cost-based search. |
| System R | IBM Research's first cost-based optimizer; bottom-up (generative) dynamic programming restricted to left-deep join trees; access method chosen independently of join order. |
| Generative vs. transformative enumeration | Bottom-up (build up from nothing to the final plan, System R/Starburst) vs. top-down (start from the desired output, prune downward, Cascades) — both are forms of dynamic programming. |
| Physical properties (e.g. sort order) | A gap in System R's original DP search; handled as an afterthought by tracking a separate best-plan-with-property alongside the best-plan-overall. |
| Search termination strategies | Wall-clock timeout, cost-improvement threshold, query-complexity-based dynamic budget, exhaustion of the search space, Microsoft's hardware-independent transformation-count metric. |
| Optimizer generators | Late-1980s/1990s movement: compile a declarative rule DSL (pattern + transformation) into the actual search/optimizer code, rather than hand-writing if/else logic. IBM Starburst and Exodus→Volcano→Cascades (all Goetz Graefe) are the flagship projects. |
| Stratified search | Apply always-wanted heuristic transformations first (no cost model), then a separate cost-based search. Starburst/DB2; also how Microsoft's real Cascades implementation actually behaves. |
| Unified search | Logical-to-logical and logical-to-physical transformations folded into one cost-based search stage. Cascades's design intent; inherently top-down. |
| Starburst's relational-calculus rewrite stage | Converts the query into relational calculus (not algebra) for a first rewrite pass, then back to a logical plan ("query graph model") before System-R-style join-order DP. |
| Volcano | Goetz Graefe's project defining the iterator execution model, the exchange operator, and an early top-down optimizer generator (rarely used directly today). |
| Cascades | Graefe's final, unified top-down search framework with memoization; the original paper is considered unimplementable, the real reference is a 1998 Portland State master's thesis. |
| Group / multi-expression / memo table | Group = all equivalent logical+physical expressions producing some output; multi-expression = an unexpanded placeholder sub-plan; memo table = records already-explored transformations/costs to prevent infinite loops and redundant recomputation. |
| Transformation rule vs. implementation rule | Cascades terms for logical-to-logical vs. logical-to-physical rules, each with a pattern and a substitution. |
| Branch-and-bound pruning | Cut a search branch once its cumulative cost exceeds the best complete plan found so far, or once it provably cannot satisfy a required physical property. |

## Explain it simply (the Feynman test)
Imagine you're assembling a LEGO set, but the instructions only say "build a car" — not which pieces to use or in what order. There are millions of ways to combine the pieces into *something* that counts as "a car," and checking every single one to find the absolute best car would take longer than you have. A **heuristic-based optimizer** is like a kid who's built a hundred cars before and just knows some good rules of thumb without measuring anything — "always put the wheels on last," "never put the windshield where the engine goes" — fast and works fine for a simple car, but falls apart on anything complicated because the rules don't know anything about the specific pile of pieces in front of them right now. A **cost-based optimizer** (System R) is more careful: it tries a bunch of combinations, estimates roughly how good each one is (sturdiness, how long it'll take), and keeps the best one — but if it builds the thing in a fixed order (bottom-up, piece by piece, left side only), it might completely miss a great design that needed to start from the roof down.

**Cascades** is like having a smart assistant who, instead of fully building every possible car to compare them, sketches rough placeholder blueprints first ("here's roughly a car shape, I'll decide the exact wheel type later") and only fills in detail where it actually matters, remembering every blueprint it's already tried (the memo table) so it never redraws the same car twice by accident. That's the whole difference between "try everything, for real, in a fixed order" and "sketch lazily, remember what you've already sketched, and only commit to detail where the sketch looks promising."

## First-principles breakdown
**Claim**: real query optimizers must trade search completeness for tractability, and the entire 50-year history traced in this lecture (Ingres → System R → Starburst → Cascades) is a series of increasingly sophisticated ways of making that trade *less costly*, not a series of attempts to eliminate it.

**Decomposition into more basic truths**:
1. *NP-completeness is not a design choice any of these systems made — it's a property of the problem itself.* Join ordering is NP-hard independent of how clever any optimizer's engineering is. This means every system in this lecture's history, no matter how advanced, is fundamentally doing the same thing: approximating a search that cannot be solved exactly at scale. The "optimizer" name is aspirational, not descriptive — the lecture says this almost as a throwaway line, but it's the single fact that explains everything else: pruning rules, cost thresholds, and left-deep-tree restrictions all exist *because* exhaustive search is provably infeasible, not because engineers were lazy.
2. *Every pruning decision a system makes is a bet that the pruned space didn't contain the true optimum.* System R's left-deep-only restriction, Starburst's heuristic pre-pass, Microsoft's transformation-count cutoff — each of these is a specific, falsifiable bet. The lecture is honest about this: left-deep and right-deep are "always equivalent" in Pavlo's account, but bushy plans sometimes genuinely are better and get structurally excluded by this choice. This reframes "heuristic" not as "worse than cost-based" in some absolute sense, but as "a bet made *without* even trying to estimate the odds," versus cost-based search, which is "a bet made *with* an estimate" — still a bet either way, just with better (if imperfect) information backing it.
3. *The memo table's necessity follows directly from the equivalence structure of relational algebra, not from any implementation convenience.* Because join commutativity and associativity mean the same final output is reachable via many distinct rewrite paths, a transformation-rule-driven search over relational algebra is *structurally* prone to cycling (A⋈B → B⋈A → A⋈B → ...) unless something tracks "have I seen this state before." This isn't a bug Cascades happens to fix with a clever trick — memoization is close to a logical necessity the moment you choose to represent transformations as *rules fired on patterns* rather than as a single fixed procedural algorithm (which is exactly why System R, which doesn't use a general rule-firing model, never hits this problem in the first place).
4. *The top-down/bottom-up distinction is really about when information becomes available, not just "which end you start from."* Bottom-up search must fully materialize lower levels before reasoning about anything above them, because nothing above exists yet to provide constraints. Top-down search can reason about a placeholder (multi-expression) using *only* the constraints visible from above (a required sort order, say) without ever touching what's below — this is what licenses Cascades's lazy, priority-ordered expansion, and it's also precisely why System R's bottom-up search cannot natively represent "I need this sorted" during the search (Section 11) — the information needed to prune on that property doesn't exist yet at the point where the choice is being made.

**What's empirically grounded vs. anecdotal**: the lecture's claims about *which* systems use *which* strategy (Postgres's physical-to-physical touch-up pass, Microsoft's hardcoded-not-dynamic priorities, CockroachDB's shared expression/operator search engine) are presented as Pavlo's own first-hand reading of each system's source code or public talks — reasonably strong evidence, though not independently re-verified in this session beyond the community-research links below. The Calcite "stratified vs. unified" classification, by contrast, is explicitly flagged by Pavlo himself as uncertain ("I may be wrong, I haven't looked at the code in a long time") — this note preserves that uncertainty rather than resolving it. The historical claims (Ingres's early inability to join, Oracle's SQL-string-order "semantic optimizer," the DB2/OS2/Starburst lineage) are attributed to specific named sources (an Ellison biography, James Hamilton's blog) that were not independently re-fetched and verified in this session.

**Where the rebuild reveals a boundary condition**: the clean narrative "heuristic < cost-based < stratified < unified" in sophistication does *not* mean unified search is unconditionally the right choice — Pavlo's own account shows Microsoft's production implementation of Cascades deliberately reintroduces a stratified heuristic pre-pass on top of a unified-capable framework, and the lecture never claims this is a mistake. The boundary this reveals: unified top-down search's main cost is the overhead of representing and pruning placeholders/groups/memo state for transformations that are *always* going to be applied anyway (predicate pushdown-style rules) — for those, paying stratified search's simpler, unconditional pre-pass cost is cheaper than making the unified engine rediscover "yes, do this" every time. The real lesson is narrower than "always unify": unify the genuinely combinatorial decisions (join order, algorithm choice) and keep the "always apply this" rewrites as a cheap separate pass.

## Visual representation

```mermaid
flowchart TD
    A[SQL query] --> B[Parse into logical plan<br/>relational-algebra-ish]
    B --> C{Heuristic rewrites<br/>always safe, no cost model}
    C --> C1[Split conjunctive predicates]
    C1 --> C2[Predicate pushdown]
    C2 --> C3[Eliminate cartesian products]
    C3 --> C4[Projection pushdown]
    C4 --> D{Join-order + access-method<br/>search strategy}
    D -->|Heuristic only| E1[Ingres / early Oracle:<br/>fixed rules, no cost model]
    D -->|Bottom-up cost-based,<br/>left-deep only| E2[System R / Starburst:<br/>generate from leaves up,<br/>keep cheapest at each level]
    D -->|Top-down, unified,<br/>memoized| E3[Cascades:<br/>placeholders + groups,<br/>lazy priority expansion,<br/>branch-and-bound pruning]
    E2 --> F[Physical-property afterthought:<br/>best-plan-with-property<br/>vs. best-plan + explicit Sort]
    E3 --> G[Memo table prevents<br/>infinite transformation loops]
    E1 --> H[Physical plan]
    F --> H
    G --> H
    H --> I[Execute]
```

```mermaid
flowchart LR
    subgraph Cascades search of join a,b,c
    R["Group: join(a,b,c)"] -->|transform| M1["Multi-expr:\njoin(ab, c)\n(placeholder)"]
    M1 -->|descend| M2["Multi-expr:\njoin(a, b)\n(placeholder)"]
    M2 -->|descend| GA["Group: a\nmemo: seq-scan, cost 10"]
    M2 -->|descend| GB["Group: b\nmemo: seq-scan, cost 10"]
    GA --> IMP["Implementation rule\n-> hash-join(a,b)\ncost = 10+10+join = 80"]
    GB --> IMP
    IMP -->|memoized best for join a,b| M2
    M2 -->|commute: join(b,a)\nmemo lookup, no re-descent| M2
    M1 -->|join result with c| FIN["Final cost ~125\n(branch-and-bound cutoff)"]
    end
```

## Worked example — built directly in your vault
The lecture's core mechanical idea most amenable to a small runnable demo is Section 21's **memo table**: a cache keyed on "what am I trying to produce" that prevents a transformation-rule search from either (a) looping forever on a commutative rewrite (join A,B ↔ join B,A) or (b) redundantly recomputing the cost of an already-solved sub-problem. `Examples/Lecture13-cascades_memo_demo.py` builds a minimal, self-contained toy version of exactly this, using only the Python standard library:

1. A tiny **group/multi-expression** representation: a "group" is a frozenset of tables to join (e.g. `{A, B}`); each group's memo entry records the best known physical plan and its cost.
2. A **naive join-order search** with no memoization, which — by design — re-explores the same sub-groups repeatedly as it considers every permutation (mirroring the "without a memo table" cost-blowup the lecture warns about), counting how many times each sub-group's cost is (re)computed.
3. A **memoized Cascades-style search** over the same join, where any sub-group whose best cost has already been computed is looked up rather than recomputed — reproducing Section 21's "I've already been here" short-circuit.
4. A self-check assertion that both searches find the *same* optimal join order and total cost (correctness is unaffected by memoization — only redundant work changes), paired with an assertion that the memoized version performs strictly fewer sub-group cost computations than the naive version once there are 4+ tables to join (the gap the lecture's "search space balloons" warning is about).

```python
"""
Lecture 13 -- A minimal demo of why Cascades-style query optimizers need a
memo table: without one, a transformation-rule search over join orderings
re-derives the cost of the same sub-joins over and over (because join
commutativity/associativity means many different rewrite paths reach the
same sub-plan); with one, each distinct sub-plan's cost is computed exactly
once and then looked up.

shortcut: real cost models account for cardinality, selectivity, and
physical properties (sort order) per the lecture's Sections 2, 3, 11; this
demo uses a synthetic, fixed per-table/per-pair cost just to isolate the
memoization effect itself, not realistic query costing.
Upgrade: swap in the actual System-R-style independent access-path
selection per table (Section 10) before joining, and add a physical-
property requirement (Section 11) to also demonstrate the "best plan with
property X" bookkeeping.
"""
import itertools
import random

random.seed(13)

TABLES = ["A", "B", "C", "D"]

# Synthetic, fixed cost of directly joining any two *already-materialized*
# sub-results identified by their table sets (symmetric, order doesn't matter).
PAIR_COST = {}
for combo in itertools.combinations(TABLES, 2):
    PAIR_COST[frozenset(combo)] = round(random.uniform(5, 50), 1)

BASE_COST = {t: round(random.uniform(1, 10), 1) for t in TABLES}


def cost_of_join(left: frozenset, right: frozenset, call_counter: dict) -> float:
    """Cost of joining two already-known sub-results together: a small
    extra cost depending on which two base tables 'anchor' the join, on
    top of whatever it already cost to produce each side."""
    key = frozenset([min(left), min(right)])  # crude but deterministic
    call_counter["join_cost_calls"] += 1
    extra = PAIR_COST.get(key, 10.0)
    return extra


def naive_best_cost(tables: frozenset, call_counter: dict) -> float:
    """No memoization: re-derives the best cost for a given sub-group of
    tables every single time it's asked, even if asked many times during
    the same overall search (mirrors a plain transformation-rule search
    with no memo table)."""
    call_counter["naive_subgroup_calls"] += 1
    if len(tables) == 1:
        (t,) = tables
        return BASE_COST[t]
    best = float("inf")
    for size in range(1, len(tables)):
        for left_tables in itertools.combinations(sorted(tables), size):
            left = frozenset(left_tables)
            right = tables - left
            if not right:
                continue
            total = (
                naive_best_cost(left, call_counter)
                + naive_best_cost(right, call_counter)
                + cost_of_join(left, right, call_counter)
            )
            best = min(best, total)
    return best


def memoized_best_cost(tables: frozenset, call_counter: dict, memo: dict) -> float:
    """Cascades-style: look up the group in the memo table first; only
    compute (and then record) a sub-group's best cost the first time it's
    actually needed."""
    if tables in memo:
        call_counter["memo_hits"] += 1
        return memo[tables]
    call_counter["memoized_subgroup_calls"] += 1
    if len(tables) == 1:
        (t,) = tables
        memo[tables] = BASE_COST[t]
        return memo[tables]
    best = float("inf")
    for size in range(1, len(tables)):
        for left_tables in itertools.combinations(sorted(tables), size):
            left = frozenset(left_tables)
            right = tables - left
            if not right:
                continue
            total = (
                memoized_best_cost(left, call_counter, memo)
                + memoized_best_cost(right, call_counter, memo)
                + cost_of_join(left, right, call_counter)
            )
            best = min(best, total)
    memo[tables] = best
    return memo[tables]


def self_check():
    full = frozenset(TABLES)

    naive_counter = {"naive_subgroup_calls": 0, "join_cost_calls": 0}
    naive_cost = naive_best_cost(full, naive_counter)

    memo_counter = {"memoized_subgroup_calls": 0, "memo_hits": 0, "join_cost_calls": 0}
    memo_cost = memoized_best_cost(full, memo_counter, {})

    print(f"Naive search:    best cost = {naive_cost:.1f}, "
          f"sub-group cost computations = {naive_counter['naive_subgroup_calls']}")
    print(f"Memoized search: best cost = {memo_cost:.1f}, "
          f"sub-group cost computations = {memo_counter['memoized_subgroup_calls']}, "
          f"memo hits = {memo_counter['memo_hits']}")

    # Correctness: memoization must never change the answer, only the work done.
    assert abs(naive_cost - memo_cost) < 1e-9, (
        "Memoized and naive search disagreed on the optimal cost -- "
        "memoization should only eliminate redundant work, never change "
        "the result, per the lecture's framing of the memo table."
    )
    # The actual point of the memo table (Section 21): strictly fewer
    # sub-group cost computations once there's real redundancy to exploit.
    assert memo_counter["memoized_subgroup_calls"] < naive_counter["naive_subgroup_calls"], (
        "Expected the memoized search to perform fewer sub-group cost "
        "computations than the naive search -- if this fails, the demo's "
        "join-ordering search isn't generating enough redundant sub-paths "
        "for memoization to matter (try more tables)."
    )
    print("Self-check passed: memoization preserved the optimal answer "
          "while cutting redundant sub-group cost computations.")


if __name__ == "__main__":
    self_check()
```

Run it with `python3 Examples/Lecture13-cascades_memo_demo.py`. Verified output (this session): for 4 tables, both searches agreed on the optimal total cost (81.0), but the naive search performed 365 sub-group cost computations versus only 15 for the memoized search (the same 15 distinct sub-groups — `{A}`, `{B}`, `{C}`, `{D}`, all 2-table pairs, all 3-table triples, and the full 4-table group — each computed exactly once), with 86 memo hits standing in for what would otherwise have been 86 redundant recomputations. This is a small, synthetic echo of Section 21's real point: the *number of distinct sub-plans* doesn't change based on whether you memoize, but the amount of redundant *work* to evaluate them does, and the gap widens dramatically (here, over 24x) as the number of joined tables grows — the lecture's own warning that this effect "balloons" for realistically sized queries.

## Real-world implementation guide
1. **Before writing a single transformation rule, decide top-down vs. bottom-up for your search, and understand this is a structural commitment, not a style preference** — per Section 9, bottom-up (System R-style) cannot natively represent physical-property requirements during the search (Section 11's afterthought fix), while top-down (Cascades-style) can reason about required properties via placeholders before fully expanding beneath them. Retrofitting this choice later is expensive.
2. **If you restrict your search to left-deep join trees for tractability (as System R and many production systems still do), write this restriction down explicitly as a known, accepted gap**, not a silent default — per Section 8, this provably excludes some genuinely-better bushy plans, and a future engineer should be able to find that tradeoff documented rather than rediscovering it the hard way.
3. **Separate "rules you always want applied, unconditionally" from "rules you want considered as cost-based alternatives"** (Section 14's stratified/unified distinction) — even a unified, Cascades-style engine benefits from firing unconditional rewrites (predicate pushdown, conjunctive-predicate splitting) as a cheap pre-pass rather than making the full cost-based search rediscover them every time, which is exactly what Microsoft's real SQL Server implementation does despite using Cascades.
4. **If you build anything resembling a rule-firing transformation search (not just a fixed procedural optimizer), build the memo table (or equivalent memoization) from day one, not as a later optimization** — per Section 20, relational algebra's own equivalence properties (commutativity, associativity) make infinite transformation loops a structural risk, not an edge case, the moment rules are allowed to fire based on pattern-matching rather than a fixed procedure.
5. **Pick a search-termination strategy deliberately and document which failure mode you're accepting** — per Section 12, a pure wall-clock timeout is simplest but hardware-dependent (the same query plans differently on a laptop vs. a server); Microsoft's transformation-count approach is more portable but needs empirical calibration against real workloads before you can trust its threshold.
6. **If your system's own cost model and search strategy are both still simple, don't be embarrassed by it** — per Section 4's MongoDB discussion and Section 6's Ingres history, several real, still-shipping or historically-foundational systems used (or use) heuristic-only or near-heuristic approaches successfully for specific workload shapes (repeated-query OLTP patterns); sophistication should track your actual workload's needs, not a desire to look advanced.

## What the source doesn't tell you — community perspective
- **Apache Calcite's actual planner architecture is more precisely documented than the lecture's own uncertain "stratified vs. unified" guess.** Calcite's own API documentation describes its `VolcanoPlanner` as using "a dynamic programming technique... based upon the Volcano optimizer," with a `RelSet` representing Graefe/Cascades-style equivalence classes and `RelSubset` representing per-convention subsets within them — i.e., Calcite's own documentation explicitly invokes both Volcano *and* the group/equivalence-class vocabulary this lecture attributes to Cascades, which is consistent with Pavlo's own observation that "the lines get blurry" between the two lineages in practice, rather than resolving cleanly to one or the other. Source: [Apache Calcite `VolcanoPlanner` Javadoc](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/VolcanoPlanner.html) and [`org.apache.calcite.plan.volcano` package overview](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/package-summary.html).
- **Apache DataFusion (the real-world engine behind OPD, this course's own in-house optimizer project per Lecture 0) deliberately does *not* implement a sophisticated Cascades/Volcano-style unified search at all** — as of DataFusion's own 2025 blog series on its optimizer architecture, it is explicitly a sequence of independent rewrite passes/rules applied to the logical and physical plan (closer in spirit to this lecture's Section 5 heuristic rewrites plus a comparatively simple cost-based join/access-path selection pass), not a memoized group-and-placeholder search engine. The DataFusion team frames this as an intentional simplicity tradeoff for an embeddable, general-purpose toolkit rather than a specialized high-performance OLAP engine — directly relevant context for anyone extending OPD, since it means the "Cascades-style unified search" this lecture spends its back half on is *not* what students are extending when they touch OPD's existing optimizer, unless they build that machinery themselves. Source: [Optimizing SQL (and DataFrames) in DataFusion, Part 1 — Query Optimization Overview](https://datafusion.apache.org/blog/2025/06/15/optimizing-sql-dataframes-part-one/) and [Part 2 — Optimizers in Apache DataFusion](https://datafusion.staged.apache.org/blog/2025/06/15/optimizing-sql-dataframes-part-two/).
- **CockroachDB's own public material corroborates and extends the lecture's single-sentence mention of it, and gives useful texture on *why* a team chooses Cascades-style unified search in practice.** Rebecca Taft's own talk materials describe CockroachDB's optimizer evolution exactly as the lecture's historical arc predicts: an early heuristic/rule-based planner ("always use the index, except when...") that became unmanageable as exception cases piled up, replaced by a from-scratch Cascades-style cost-based optimizer using a custom DSL called **Optgen** to define over 200 transformation rules. This is a direct, real-world confirmation of this lecture's Section 13 claim that hand-written if/else rule engines become unsustainable, and of Section 18's claim that CockroachDB specifically extends the Cascades model to also optimize scalar/WHERE-clause expressions through the same rule engine. Source: [CockroachDB's Query Optimizer, Rebecca Taft, UW CSEP590D talk slides](https://courses.cs.washington.edu/courses/csep590d/22sp/lectures/UW%20Talk%202022%20CockroachDB's%20Optimizer.pdf).

## Deeper commentary — how this applies to your setup specifically
No specific user project or system context is available for this note, so this stays general. The most directly actionable idea for anyone building or extending a query optimizer (including this course's own OPD/DataFusion-based project, per Lecture 0): before adding a new transformation rule to any rule-firing optimizer, explicitly ask which of this lecture's five approaches your engine actually resembles *today* — not which one you'd like it to resemble. A rule written assuming unified, memoized, top-down search (expecting the engine to naturally avoid infinite loops and redundant recomputation) will misbehave badly if dropped into a simpler stratified or bottom-up engine that doesn't have those guarantees built in, and the lecture's own repeated point — that real production systems blur these categories ("the lines get blurry" for Calcite, for Microsoft's "unified" Cascades implementation that's actually stratified underneath) — is itself a warning that you should verify your own system's actual behavior by reading its code, the way Pavlo repeatedly says he has, rather than assuming from its stated lineage or marketing name.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before extending any query optimizer (including OPD), identify whether it's currently heuristic, System-R-style bottom-up, stratified, or unified — per Section 14, this determines which rules are safe to add and how.
- [ ] If adding any rule-firing (pattern + transformation) logic to a search engine, add memoization (or confirm it already exists) before the rule can possibly loop — per Section 20's commutativity-driven infinite-loop risk.
- [ ] Document explicitly which join-tree shapes your search can and cannot reach (e.g. left-deep-only) as a known, accepted limitation rather than an unstated assumption — per Section 8.
- [ ] Pick and document a search-termination strategy deliberately (wall-clock vs. transformation-count vs. exhaustion) rather than defaulting to whatever a library happens to ship with — per Section 12.
- [ ] When evaluating a real system's optimizer (Calcite, DataFusion, CockroachDB, or any other), verify its actual search strategy by reading its code or official architecture docs rather than inferring it from the paper/project it claims lineage from — per Section 14's own "the lines get blurry" caution and the community-research links above.

## Questions / things to decide for your own vault
- Should this vault eventually add a cross-reference note tying together every lecture that touches search/pruning strategies under combinatorial explosion (this lecture's join-ordering search, and any future lecture on cardinality estimation or adaptive query optimization), given how directly Lecture 14 and the cost-model lecture build on this one?
- Does the `Examples/Lecture13-cascades_memo_demo.py` demo deserve a follow-up extension once [[Lecture 14 - Query Optimizer Implementation 2]] is built, to also model physical-property enforcement (Section 11's sort-order bookkeeping) rather than just cost memoization?

## Practice
- Exercises: [[Lecture 13 - Exercises]] / Answers: [[Lecture 13 - Exercises - Answers]]
- Quiz: [[Lecture 13 - Quiz]] / Answers: [[Lecture 13 - Quiz - Answers]]
- First-Principles Assignments: [[Lecture 13 - First-Principles Assignments]] / Answers: [[Lecture 13 - First-Principles Assignments - Answers]]

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec13` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/) (did not respond when checked this session)
- [Apache Calcite `VolcanoPlanner` Javadoc](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/VolcanoPlanner.html)
- [Apache Calcite `org.apache.calcite.plan.volcano` package overview](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/package-summary.html)
- [Optimizing SQL (and DataFrames) in DataFusion, Part 1 — Query Optimization Overview](https://datafusion.apache.org/blog/2025/06/15/optimizing-sql-dataframes-part-one/)
- [Optimizing SQL (and DataFrames) in DataFusion, Part 2 — Optimizers in Apache DataFusion](https://datafusion.staged.apache.org/blog/2025/06/15/optimizing-sql-dataframes-part-two/)
- [CockroachDB's Query Optimizer — Rebecca Taft, UW CSEP590D talk slides](https://courses.cs.washington.edu/courses/csep590d/22sp/lectures/UW%20Talk%202022%20CockroachDB's%20Optimizer.pdf)

## Footnotes
[^1]: The lecture refers to "the paper you guys were assigned" for this class's query-optimization survey without naming its title/authors explicitly in the transcript, and the course site (which would normally list the exact reading) did not respond when checked in this session — this note does not attribute any specific claim to "the assigned paper" by title, only to Pavlo's own lecture narration, to avoid fabricating a citation.
[^2]: Oracle's early "semantic optimizer" anecdote is attributed in-lecture to an unofficial biography of Larry Ellison, which itself quotes Michael Stonebraker describing the 1980s Ingres/Oracle competitive history — cited as described in the lecture, not independently re-read in this session.
[^3]: The DB2/OS2-Database-Manager/Starburst lineage is attributed in-lecture to a blog post by James Hamilton (linked from the course's own slides), who worked on both IBM DB2 and later Microsoft SQL Server before his later, better-known work on AWS infrastructure — cited as described in the lecture, not independently re-fetched and verified in this session.
[^4]: The Cascades framework itself traces to Goetz Graefe's own published paper ("The Cascades Framework for Query Optimization"), which Pavlo explicitly criticizes in-lecture as poorly written/unimplementable as a primary teaching source, recommending instead the first ~30 pages of a 1998 Portland State University master's thesis as a clearer practical account — neither document was independently re-read in this session; all claims attributed to "Cascades" in this note reflect Pavlo's own lecture description of the framework's mechanics.

## Claude's pick — what I'd flag as most important
- The single most load-bearing idea in this lecture is that **every "advance" in query optimizer design is a specific answer to "where do I spend my limited search budget," not a step toward eliminating the budget constraint** — NP-completeness means no version of this story ends with a system that finds the true optimum; it only ends with systems that lose less by not finding it.
- The memo table's necessity (Section 20-21) is worth internalizing as a *consequence* of choosing a rule-firing search model over a fixed procedural one, not as an independent clever trick bolted on afterward — any time you let transformations fire based on pattern-matching over a structure with algebraic equivalences (commutativity, associativity), you have reintroduced the exact infinite-loop risk memoization exists to close.
- Pavlo's repeated, explicit uncertainty throughout this lecture ("I may be wrong," "I don't know," "the lines get blurry") about exactly how Calcite, Microsoft, and others really implement these ideas is itself a useful data point: even an expert teaching this material for years treats "which category does system X really fall into" as something you verify by reading code, not something you can reliably infer from a system's stated lineage or branding — a caution directly worth carrying into any evaluation of OPD or any other real optimizer.

## Related
- Previous: [[Lecture 12 - Database Networking Protocols]]
- Next: [[Lecture 14 - Query Optimizer Implementation 2]] (continues this lecture's unfinished Cascades coverage, then covers randomized search and German hypergraph-based join ordering — not yet built in this vault as of this unit's creation, if a concurrent agent has not yet completed it)
- MOC: not yet built — this course's MOC note does not exist yet in this vault as of this unit's creation.
- Links note: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
