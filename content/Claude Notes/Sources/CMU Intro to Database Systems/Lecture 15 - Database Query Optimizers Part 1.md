---
title: "Lecture 15 — Database Query Optimizers Part 1"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 15
tags: [book-notes, databases, query-optimization, course-notes, cmu-db]
status: done
---

# Lecture 15 — Database Query Optimizers Part 1

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 15: "Database Query Optimizers Part 1." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=b53huOGcsZ8&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=15), published 28 Oct 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:19:40. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A query optimizer is just a search problem — generate equivalent alternative plans using relational-algebra-guaranteed transformation rules, then use a cost model to pick among them — and the entire reason heuristic/rule-based optimization exists as a first stage is that some transformations (predicate/projection pushdown, cross-join elimination) are *always* correct and *always* cheaper, so they need no cost estimate at all, while join ordering is NP-hard and genuinely needs cost-based search.

## Why this matters
Lectures 1–14 built every physical piece of a database system (storage, buffer pool, indexes, execution engines) but stayed deliberately "hand-wavy" about how an actual query plan — the one with concrete physical operators like hash join or sort-merge join — gets produced from a SQL string. This lecture (and its sequel, Lecture 16) finally closes that loop: it explains the parse → bind → logical plan → optimize → physical plan pipeline, the two broad families of optimizer design (rule-based/heuristic vs. cost-based), and the bottom-up search strategy (dynamic programming, à la IBM System R) that most production systems still use today. It also directly sets up next week's cost-model and statistics/cardinality-estimation lecture, which this lecture explicitly defers ("that's next class") at every turn.

## Direct quotes from the source
> [!quote] On the two-phase pipeline that produces a plan
> "we take that logical plan pass it into our optimizer and this is now responsible for looking at the schema to figure out what are the objects that this thing is trying to access... and then voila the [optimizer] says okay well... here's the best physical plan that I could find for this query" (6:19–7:02)

> [!quote] On the one invariant that can never be broken
> "it's absolutely critical that whatever our plan we generate is equivalent to whatever the original query was... it doesn't matter that we produce a really fast plan if it produces incorrect results" (17:49–18:12)

> [!quote] On why rule-based transformations don't need a cost model
> "all these transformations I just did here are doing logical to logical transformations. And I don't need a cost model to determine whether it's the right thing to do. We as database people... can define rules to say this is something I always want to do." (35:25–35:41)

> [!quote] On Oracle's 1980s "semantic optimizer" con
> "they would then claim that they had this beautiful semantic optimizer that just generated the join[order] based on the order in which the tables appeared in the query... nobody, it's a stupid thing you wouldn't actually want to build an operator this way, but they were able to sell that to people because it was the 80s" (38:33–49:32)

> [!quote] On why SQL Server counts rules applied, not wall-clock time, to decide when to stop searching
> "different hardware may have different wall clock time or actually same hardware but now the system is being overloaded... this guarantees that no matter how stressed out the system actually is, you're always guaranteed to produce the same plan for the same query given the same input constraints" (53:24–54:01)

> [!quote] On Postgres's planner missing a trivially-equivalent rewrite
> "order by value plus zero. As a human, you know any integer plus zero is the same value... Postgres sees that, says 'oh, I can't do this because this can't match.' It's trying to do like a string match on the name of the column, and if it sees any expression... it just doesn't pick the index." (59:01–1:02:17)

## The chapter in full (so you never need to go back to the source)

### 1. The pipeline: parse → bind → logical plan → optimize → physical plan (2:35–7:08)
An application sends a SQL string to the database. The pipeline that turns that string into something executable has five stages. **(1) Parse**: a classic compiler-style tokenizer/parser turns the SQL string into an **abstract syntax tree (AST)** — a tree of raw string identifiers (table names, column names, function names) with no semantic meaning yet. **(2) Bind**: a **binder** resolves every string identifier in the AST against the **catalog**, mapping names to internal object IDs (Postgres calls these `oid`s) — this is also where "table doesn't exist" errors get thrown. Pavlo calls binders "super complicated" in practice (nested queries, self-joins, duplicate names), but treats it as solved, off-the-shelf engineering for this course. **(3) Logical plan**: once every name is bound, you have a plan that states *what* the query wants (scan table Foo, aggregate it, sort by some column) without saying *how* to do any of it. **(4) Optimize**: the logical plan goes into the **optimizer**, which consults the catalog (what indexes exist, are they clustered) and a **cost model** (statistics-driven or hard-coded) to judge which of many candidate plans is best. **(5) Physical plan**: the optimizer's output — a plan with concrete physical operators (hash join vs. sort-merge join, sequential scan vs. index scan) — is handed to the query/execution engine (Lectures 13–14) to actually run.

This lecture is entirely about stage 4's first two sub-components — **transformations** (how you enumerate alternative plans) and **search algorithms** (how you walk that enumeration) — explicitly deferring the **cost model** itself to the next lecture. Pavlo notes the optimizer doesn't strictly *need* a cost model (pure rule-based systems don't have one), but most techniques covered today do.

### 2. Worked motivating example: six plans for one join query (7:48–15:24)
Query: join `employee` (10,000 tuples / 1,000 pages) against `department` (500 tuples / 50 pages), filter to the "toy" department, return distinct names. The catalog supplies cardinalities, page counts, and available indexes (this is "the bare minimum you need" — schema plus index metadata). Pavlo walks the *same* query through six progressively smarter physical plans, each one a concrete illustration of a transformation rule:
1. **Naive literal translation of relational algebra** (cross join, then filter, then project, materializing every intermediate result to a temp file): **2,000,000 I/Os**. This is what you get if you translate the SQL/relational-algebra tree with zero optimization.
2. **Replace cross join with inner join** (match tuples while scanning instead of materializing the full cross product first): **54,000 I/Os**. This alone is presented as the single most important rule-based move: "never use MAP in your database... you should never do a cross join unless somebody asks you to do it."
3. **Swap nested-loop join for sort-merge join** (given 50 buffer pages): **7,000 I/Os** — fewer intermediate writes.
4. **Switch from the materialization execution model to the vectorized/pipelined model** (Lecture 13–14 concept: don't write-then-reread every intermediate result): **3,000 I/Os** — eliminates the write/read round-trip between operators entirely.
5. **Predicate pushdown + swap join side**: push the department-name filter down below the join, and put the now-smaller filtered `department` side first so you can do an **index lookup** on department name, followed by an **index nested-loop join**: **37 I/Os**. This also folds in projection pushdown (`artist.name` is the only column needed, so unneeded columns are dropped before the join, not after).

The point of the six-step walk isn't the specific numbers — it's that the *same* query, run through more and more transformation rules, drops from 2,000,000 I/Os to 37 without changing a single character of the original SQL. This is literally what every real system (Postgres, DuckDB, SQLite) does in roughly a millisecond, invisibly, every time you hit Enter.

### 3. The optimizer's goal and its three sub-problems (16:21–24:37)
Given a logical plan, the optimizer must produce alternatives — initially other logical plans, eventually a physical plan the engine can run — while *guaranteeing plan equivalence* to the original query at every step: a fast but wrong plan is worthless ("I might as well just return 1 or null"). An optimizer is three design decisions:
1. **Transformations** — how to convert logical→logical or logical→physical operators, i.e., how alternatives get *generated*.
2. **Search algorithm** — how to walk/prune the enumerated alternatives and decide what to examine next.
3. **Cost model** (next lecture) — how to judge whether one plan is cheaper than another, since actually *running* every candidate plan to find the truly best one is impossible (the search space is exponential — up to a billion plans for one query — and you can't afford to execute each candidate just to time it).

The core difficulty named explicitly: **picking the optimal join order is NP-hard**. Most real queries have zero or one join (the common case is easy); a long tail of dashboard-generated queries can have hundreds or (Pavlo's own anecdote) up to **1,500 joins** in one query — never hand-written, always generated by some BI tool. The solution space being exponential means the optimizer must aggressively prune, not exhaustively search. A good optimizer should, ideally, also handle queries with "bizarre" structure gracefully — a concern Pavlo explicitly ties to the LLM era, since LLM-generated SQL can be structurally odd in ways a human author rarely produces.

**Logical vs. physical plan, restated precisely**: a logical plan says *what* (join A and B); a physical plan says *how* (hash-join A and B, or sort-merge-join A and B). The mapping from logical to physical is **not 1:1** — a single logical join can expand into several physical candidates, or several logical operators can collapse into one physical operator. The optimizer also tracks **physical properties** of intermediate results as it transforms the plan — most importantly **sort order** (is this operator's output already sorted, and by what, since a sort-merge join, an `ORDER BY`, or an index-scan can all produce sortedness, and a later operator might be able to skip its own sort if it already has what it needs).

**Scope limitation stated explicitly**: this course only covers **single-query optimization** — each query is optimized as if it's alone on an island, ignoring what else might be running concurrently (concurrency's effect on cost is deferred to the cost-model lecture). Pavlo states no production system he's aware of does true multi-query optimization except **dbt**, which builds a DAG of queries and can optimize across them — contrasted against systems like MongoDB, which (per Pavlo) literally just runs several candidate plans once and caches whichever one returned first, a strategy he calls "simple... brain dead... sort of works" for simple queries but something that "falls apart" for complex ones.

### 4. Transformation rules: the relational-algebra-equivalence guarantee (25:08–32:58)
A **transformation rule** converts a query plan (or part of it) into an alternative — always starting from logical operators, converting either to other logical operators or to physical operators (direct physical-to-physical transformations are avoided because they "complicate things"). The entire reason transformation rules can be trusted blindly, without consulting a cost model, is that they're built on **relational algebra equivalencies**: because relational algebra (unlike raw SQL) has precisely defined semantics, specific operator rewrites are *provably* equivalent, so applying them can never change the query's result — only its cost.

**Named equivalence rules covered**:
- **Conjunctive predicate splitting**: a single filter with `P1 AND P2 AND ... AND PN` can always be decomposed into N separate, independently-movable filter operators — this is the enabling move for predicate pushdown, because once split, each predicate can be pushed to wherever in the tree it's cheapest to evaluate (e.g., reordering so a more selective/cheaper predicate runs first).
- **Selection is commutative with everything except outer joins** (outer joins are explicitly excluded from this lecture's scope, because NULL semantics make the commutativity break down — "do you match if there's no match on one side versus another? What produces the null?").
- **Compiler-style constant folding / propagation / transitivity**: `x = 3 AND y = x` can be rewritten to `x = 3 AND y = 3` (transitivity — now comparing against a register-resident constant instead of chasing a variable reference); `x = 1 + 1` can be pre-evaluated to `x = 2` once instead of recomputed per tuple; an expensive per-tuple function call (e.g., extracting a year from a date) can be evaluated once and its result reused across a billion tuples instead of recomputed per row — directly analogous to the constant-propagation material from the query-engine lectures.
- **Inner joins are commutative and associative** (again excluding outer joins): `R ⋈ S ≡ S ⋈ R`, and `(R ⋈ S) ⋈ T` can be reassociated into any join order producing the same logical result — this is exactly what licenses choosing which table is the "outer" vs. "inner" side of a physical join algorithm once you have cardinality statistics.
- **Cartesian products are never wanted** unless the query explicitly asks for one — the de facto golden rule of the whole lecture ("never use MAP in your database").

**Scale of the real rule set**: Microsoft's SQL Server reportedly has on the order of 480–500 distinct transformation rules — described as probably near the practical upper bound for how many a system would ever need, though Pavlo mentions an (at-the-time-unpublished) Microsoft paper using LLMs to *discover* new, previously-unknown-but-correct transformation rules, several of which turned out to be valid. A single rule application can change the operator count in either direction (one operator → many, as with predicate splitting; or many operators → one, as with collapsing a cross-join-plus-filter into a single inner join) — and in Pavlo's running example, each transformation is "one-way": once you convert a cross join to an inner join, you don't need to remember the plan you came from. Other transformation rules *do* require retaining history, to support backtracking out of unproductive search branches — foreshadowing the search-algorithm section.

### 5. Transformation rules applied end-to-end: the artist/album/appears example (33:25–38:02)
A single worked example chains several transformations top to bottom on a query finding every artist who appears on a specific tribute album: (1) split the conjunctive filter into three independent single-predicate filters; (2) **predicate pushdown** — move each predicate down to sit directly above the specific scan/join it actually constrains (the artist-ID join predicate goes right above the artist⨯appears cross product; the album-name predicate goes right above the album scan); (3) convert the now-isolated cross-product-plus-join-predicate pattern into a proper **inner join**; (4) **projection pushdown** — since only `artist.name` is needed in the final output, push a narrow projection down *before* the join rather than carrying every column of every table all the way to the top, discarding unneeded columns as early as possible. All four of these are pure **logical-to-logical** transformations, applied with zero cost-model consultation, because the database engineers who designed the rules already know these moves are always non-harmful.

### 6. Join-ordering hinting and historical digression: Oracle's "semantic optimizer" (38:02–41:15)
A student asks whether systems let you **hint** join order explicitly. Answer: it varies — Postgres by default has no hint syntax (an unofficial `pg_hint_plan` extension exists); MySQL and Oracle support native hints; SQL Server requires dumping and rewriting the query text. Pavlo is explicitly ambivalent about hints as a design choice: they *are* valuable when the optimizer provably makes a bad call you can see and fix, but they also "lock in" a plan based on a snapshot of the data's current statistical distribution — if the data shifts later, the hint can silently become wrong, and (worse) if whoever wrote the hint leaves the team, future maintainers are left debugging stale, undocumented assumptions baked into SQL comments.

This leads into a pointed historical anecdote: **1980s Oracle** famously used a "**semantic optimizer**" that chose join order purely by the literal order tables appeared in the `FROM` clause — i.e., zero actual optimization. Larry Ellison's own public framing (per an unofficial biography quoting Postgres/Ingres creator Michael Stonebraker) spun this limitation as a *feature* — "we preserve your semantic intent" — rather than admitting the optimizer was simply bad. Pavlo's blunt gloss: "nobody... it's a stupid thing you wouldn't actually want to build an operator this way, but they were able to sell that to people because it was the 80s."

### 7. Two families of optimizer: heuristic/rule-based vs. cost-based (16:26–17:08, 42:39–49:41)
The lecture frames **all** query optimization as falling into two broad families, which are not mutually exclusive (many real systems layer one atop the other):

**Heuristic / rule-based optimization**: apply the transformation rules from §4–5 *statically*, with no cost model at all, repeatedly, until you either run out of applicable rules, hit a time/iteration budget, or detect you're stuck in a loop. Decisions are hard-coded intuitions — e.g., "if there's an equality predicate on the primary key, always use the primary-key index"; "always push projections and predicates down"; "assume the FROM-clause order is the intended join order" (the Oracle approach, called out as the naive extreme). This is what **Ingres** (1970s, Postgres's direct ancestor) and **1970s–early-1990s Oracle** originally built, and — per Pavlo — what **MongoDB essentially still does today**, and what nearly every brand-new database project builds first (unless it's reusing Postgres internals or **Apache Calcite**, an off-the-shelf optimizer framework), because it's simple to implement and easy to debug (you can literally step through which if/else rule fired via a debugger). Its fatal weakness is that it relies on **"magic constants"** — hard-coded guesses like "an index scan is always N times faster than a sequential scan" — baked in without any actual knowledge of data distribution, hardware, or current load; this degrades badly the moment a query has more than ~2 joins, because the number of real interdependencies between predicates/joins/statistics outstrips what fixed rules can reason about.

**Cost-based search**: still apply the same transformation rules to *generate* candidates, but at every step consult a **cost model** to decide whether a generated alternative is actually better than the best plan found so far. If a candidate plan is worse, the search can prune that branch — or (an explicit gradient-descent analogy) tolerate a temporary cost increase if it's betting that path eventually leads somewhere cheaper on the far side of a "hill." This is strictly more sophisticated and is, historically, *older* than you'd expect: IBM's **System R** — the very first relational database — shipped with a cost-based optimizer back in the 1970s, even though most modern systems still implement the heuristic version first, because the rules from §4 are a necessary prerequisite scaffold for the cost-based search to build on top of ("you sort of need the rules first to do the cost-based [search]").

### 8. When does a cost-based search stop searching? (51:21–54:47)
Four stopping criteria, with the fourth singled out as the one real, principled systems actually use:
1. **Wall-clock timer** (e.g., stop after 500ms, return the best plan seen) — simple but **not reproducible**: the same query on the same hardware can get a worse plan if the machine happens to be under heavier concurrent load at optimization time, since fewer rules get evaluated per unit of wall-clock time when the CPU is contended.
2. **Cost-improvement threshold** — keep searching until you find a plan some fixed percentage (e.g., 10%) better than the best seen so far, or until improvement plateaus.
3. **Exhaustion** — if the search space is small enough (e.g., `SELECT * FROM foo`), you naturally run out of alternatives to consider before hitting any budget, and you know you have the true optimum "for free."
4. **Count transformation rules applied, not time elapsed** (what **SQL Server** actually does) — pick a fixed budget of *rule applications* (e.g., "hundreds of thousands") rather than a time budget. This guarantees **deterministic, reproducible plans for the same query** regardless of how loaded the machine is at optimization time, because the number of rule firings doesn't depend on CPU contention the way wall-clock time does. Postgres and MySQL, by contrast, don't have a discrete "transformation rule" concept to count at all — their optimizers are internally just long chains of hard-coded if/else logic, so stopping-criterion #4 isn't even available to them.

### 9. Access-method selection and the "SARGable" concept (54:47–57:09)
Even before touching joins, the optimizer must decide, for each base-table scan, which physical access method to use: a transformation rule converts a logical `scan(table)` into a physical **sequential scan**, **index scan**, or **multi-index scan**, by consulting the catalog for available indexes and matching them against the query's predicates. **Sequential scan is always a valid fallback** — possibly the slowest option, but always correct and always available, even with zero usable indexes.

The term **SARGable** ("Search-ARGument-able," 1980s database vocabulary) names exactly the condition under which a predicate can actually be pushed onto an index: if a predicate's shape matches what an available index can serve directly (an equality or simple range comparison on the indexed column, with no wrapping expression), the optimizer can rewrite the logical scan into a physical index-scan operator. Crucially — foreshadowing §10's live demo — **even a theoretically applicable index can still lose to a cost-model decision favoring a sequential scan**, because SARGability only establishes *eligibility*, not that using the index is actually cheaper.

### 10. Live demo: Postgres failing to pick an available index, and DuckDB's cost model surprising everyone (57:10–1:09:53)
Using a 10-million-row Postgres table with a primary key and a B+Tree index on a `value` column, `EXPLAIN` shows Postgres correctly chooses the `value` index for a plain range predicate (`value >= 123 AND value < 456`) and for `ORDER BY value LIMIT 20` (recognizing the index already produces the needed sort order). But the moment the query is rewritten as `ORDER BY value + 0 LIMIT 20` — an expression a human instantly recognizes as semantically identical to `ORDER BY value`, because adding zero changes nothing — **Postgres falls back to a full sequential scan and discards the available index**, even after `ANALYZE` has collected fresh statistics and the column is declared `NOT NULL`. The root cause, per Pavlo: Postgres's planner is doing a literal structural/string match against the indexed column expression, and the moment it sees *any* wrapping expression (`+ 0`, or presumably `* 1`, or any provably-no-op arithmetic), it gives up on using the index entirely — it has no partial-evaluation or symbolic-simplification step that would let it recognize `value + 0 ≡ value` before checking index applicability. Pavlo explicitly contrasts this with **SQL Server, which he says handles this exact rewrite correctly** (noting he couldn't get a live SQL Server demo running to show it directly).

The demo also surfaces a live, informal, boundary-condition detour on **numeric cast/truncation semantics across engines** (started by a side question about integer-overflow safety of constant-folded expressions): casting `4.2` to an integer produced different results across engines tested live (Postgres threw an error for one cast syntax attempt, DuckDB truncated `4.2→4` and rounded `4.8→5`) — Pavlo uses this to illustrate that even "obvious" constant-folding transformations are not purely mechanical; they must respect each engine's specific numeric-type coercion rules, which are themselves inconsistent across systems.

Separately, DuckDB's planner is shown picking a **sequential scan even when an index exists and would seem obviously applicable** for the `ORDER BY value LIMIT 20` query — not because it can't use indexes, but because its cost model judges that for this data size, a parallel sequential scan plus a hash-join-based top-N computation is *actually cheaper* than an index-driven approach, running in ~10ms vs. Postgres's ~1 second on the equivalent query. Pavlo's explicit moral: this isn't a fair architectural comparison (columnar/vectorized DuckDB vs. row-store Postgres), but it is a live, concrete demonstration that "SARGable + index exists" never *guarantees* an optimizer will use that index — the final call always runs through the cost model.

### 11. Bottom-up vs. top-down search, and System R's dynamic-programming algorithm (1:09:53–1:18:46)
Once an optimizer moves past single-table access-method selection into multi-relation join ordering, there are exactly **two search directions**:
- **Bottom-up (forward chaining)**: start from nothing — just the leaves (base-table scans) — and incrementally build the plan upward toward the final result, which naturally parallels "classical" AI planning terminology. Used by System R, DB2, MySQL, DuckDB, and Postgres.
- **Top-down (backward chaining)**: start from the final desired result and search *downward*, depth-first, toward the leaves, adding whatever operators are needed to eventually reach base-table scans. Used by Volcano and Cascades-style optimizers, and (per Pavlo, live Q&A at ~1:10:02–1:10:46) by SQL Server, which he calls the best real-world top-down implementation; he names Germany's **Umbra** research system (commercialized as **CedarDB**) as having the best bottom-up implementation, with **HyPer** (the earlier German system that DuckDB's planner design descends from, not directly from Umbra) as the historical predecessor technique DuckDB actually borrowed.

**System R's bottom-up dynamic-programming algorithm** — the first-ever cost-based query optimizer (IBM, 1970s) — works by **divide and conquer**: break the join problem into one "level" at a time.
1. **Level 1**: for each base table alone, enumerate every valid access method (sequential scan, any applicable index scan) and keep, for each table, only the single cheapest access path — the rest are discarded immediately, never revisited.
2. **Level 2**: for every valid pair of tables that can legally join (per the query's join predicates), enumerate every physical join algorithm (hash join, sort-merge join, nested-loop join) over every surviving level-1 access path, and again keep only the cheapest resulting plan per distinct pair of joined relations.
3. **Repeat level by level**, each time joining the surviving cheapest intermediate results with the next table, until the full join is assembled; the lowest-cost complete path from leaves to root is the chosen plan.

**System R's 1970s-era hardware-forced simplification, still relevant today**: because 1970s machines had almost no memory and weak single-core CPUs, System R deliberately restricted its search to **left-deep join trees only** — every join must attach one more base table to the growing result of the previous join, never joining two *intermediate* results together (a "bushy" tree) and never building the tree right-to-left. This throws away some truly-optimal plans in exchange for a dramatically smaller, more tractable search space; Pavlo notes Postgres still enforces this same left-deep-only restriction today, purely as an inherited search-space-reduction technique, not a correctness requirement. A student correctly observes that even with left-deep-only pruning, the dynamic-programming join-ordering problem remains **quadratic** in the number of tables (Pavlo confirms this directly) — a real but far smaller cost than the super-exponential full search space from §3's "billion plans" framing.

**A genuine limitation of the vanilla System R algorithm, named explicitly**: because it was designed before systems tracked *physical properties* like sort order, its dynamic-programming cost comparisons at each level can't natively account for the fact that a hash join scrambles tuple order while a sort-merge join preserves it — so a cheaper-by-raw-I/O plan might actually be worse once you account for needing an extra sort later to satisfy an `ORDER BY`. The historical fix embedded directly into the cost model: penalize any candidate plan whose output isn't already sorted the way a later operator (or the final query) needs, pushing physical-property bookkeeping into the cost function itself rather than as a separate tracked property. (This foreshadows the fuller physical-properties treatment Pavlo says is coming "next class," alongside top-down search and the cost model proper — the lecture runs out of time here and explicitly defers both.)

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| AST (abstract syntax tree) | Raw parsed structure of a SQL string before any names are resolved |
| Binder | Resolves string table/column/function names to internal catalog object IDs |
| Logical plan | States *what* a query wants (join A and B) without specifying *how* |
| Physical plan | Concrete, executable operators (hash join, index scan) that implement a logical plan |
| Transformation rule | Relational-algebra-guaranteed rewrite from one (set of) operator(s) to an equivalent alternative |
| Predicate pushdown | Move a filter as close as possible to the scan/join it actually constrains |
| Projection pushdown | Discard unneeded columns as early as possible in the plan, not just at the top |
| SARGable | "Search-argument-able" — a predicate's shape matches what an available index can directly serve |
| Heuristic / rule-based optimizer | Applies static transformation rules with no cost model; relies on hard-coded "magic constants" |
| Cost-based search | Applies transformation rules and consults a cost model at each step to prune/guide the search |
| Magic constant | A hard-coded, undata-driven assumption (e.g., "index scan is always 4x faster") used by rule-based optimizers |
| Semantic optimizer (Oracle, 1980s) | Chose join order purely by FROM-clause order — i.e., no real optimization at all |
| Bottom-up (forward chaining) | Build a plan from the leaves (base tables) upward to the final result; System R, DB2, MySQL, DuckDB, Postgres |
| Top-down (backward chaining) | Search from the final result downward to the leaves; Volcano, Cascades, SQL Server |
| System R dynamic programming | Level-by-level join enumeration, keeping only the cheapest plan per intermediate relation set at each level |
| Left-deep join tree | Every join attaches one more base table to the prior join's output — never joins two intermediate results |
| Bushy join tree | Joins two intermediate (non-base-table) results together — excluded by System R and (still) by Postgres |
| Rule-count stopping criterion | Stop search after N rule applications (not wall-clock time) for deterministic, load-independent plans |

## Explain it simply (the Feynman test)
Imagine you ask a travel agent: "get me from my house to the airport." You don't say *how* — that's the **logical plan**. The travel agent could say "drive your own car," "take a taxi," or "take the bus then walk" — each of those fully-specified choices is a **physical plan**.

Some decisions the travel agent makes without even thinking about cost, because they're *always* true: never route you through a street that's permanently closed (that's like **never doing a cross join**); if you're carrying luggage, hand you the suitcase as late as possible rather than making you carry it the whole trip (that's **projection pushdown** — don't carry data/columns you don't need yet); and if you mention early that you hate crowds, filter out any crowded route segment as soon as that information is available rather than discovering it later (that's **predicate pushdown**). These are **heuristic rules** — always safe, no need to measure anything.

But deciding *whether* to drive vs. take the bus genuinely depends on traffic right now, gas prices, and bus schedules — that needs an actual **cost model**, comparing real, current numbers. That's **cost-based optimization**, and it's why the travel agent (the optimizer) needs live information (the catalog's statistics) to make that call well — a travel agent who just always says "drive, because driving is usually faster" (a **magic constant**) will get it wrong exactly when traffic is unusually bad.

And the Postgres `ORDER BY value + 0` bug is like a GPS app that refuses to recognize "123 Main Street" and "123 Main St." as the same address just because the text doesn't match character-for-character — even though any human can see they mean the same destination, the system's literal string-matching logic breaks the optimization that should obviously apply.

## First-principles breakdown

**Claim examined**: "Rule-based (heuristic) transformations never need a cost model because they are relational-algebra-guaranteed equivalences, while join ordering fundamentally requires one."

1. **Plain restatement**: some plan rewrites (predicate/projection pushdown, cross-join elimination, constant folding) can be applied blindly because mathematics — not data, not hardware, not load — guarantees they never make the result wrong and (for the ones this lecture covers) never make the plan meaningfully worse. Join ordering cannot be decided this way.
2. **Ground truths this depends on**: (a) relational algebra has precisely defined equivalence laws (commutativity/associativity of inner join, decomposability of conjunctive predicates, selection's commutativity with everything but outer joins) that SQL itself, as a looser declarative language, does not guarantee in the same formal sense; (b) a rewrite that is *provably* equivalent under those laws, and that provably never increases I/O or computation (e.g., filtering earlier can only shrink what downstream operators see), needs no empirical comparison to justify applying it; (c) picking a join order, by contrast, has no such "always wins" rewrite — whether `R ⋈ S` then `⋈ T` beats `S ⋈ T` then `⋈ R` depends entirely on the actual sizes and selectivities involved, which is exactly the kind of fact only a cost model (fed by table/column statistics) can supply.
3. **Empirical vs. asserted**: the lecture's own six-step worked example (§2) is direct evidence for half of this claim — steps 1→2 (cross-join→inner-join) and the projection-pushdown step are applied with zero cost reasoning and unconditionally reduce I/O every single time, regardless of the specific data in `employee`/`department`. But step 5 (predicate pushdown *combined with* swapping which table is outer vs. inner) is subtly different: the direction of the swap depends on *which* table ends up smaller after filtering, which the lecture explicitly says requires selectivity statistics — "that's next class." This is the exact boundary between the two paradigms, shown inside one continuous example rather than asserted abstractly.
4. **Rebuilt plainly**: a transformation rule is "heuristic-safe" exactly when its correctness and improvement direction can be derived purely from the *shape* of the plan (its algebraic structure), with no reference to cardinalities, selectivities, or hardware speeds. The moment a decision's correctness-of-direction depends on *data-dependent magnitudes* rather than shape alone, you've left rule-based territory and entered cost-based territory, whether or not the system in question actually implements a cost model to handle it (Oracle's 1980s semantic optimizer notably tried to dodge this boundary entirely by using FROM-clause order as a proxy for human intent — which is why Pavlo calls it "a stupid thing").
5. **Boundary this reveals**: Postgres's `ORDER BY value + 0` bug (§10) is a failure *inside* the heuristic-safe category, not the cost-based one — recognizing that `value + 0 ≡ value` is a pure shape-level algebraic fact requiring zero statistics, yet Postgres's planner still misses it because its implementation does literal syntactic matching rather than true symbolic equivalence checking. This shows the heuristic/cost-based distinction is about what *kind* of reasoning a rewrite needs in principle — real systems can still fail to implement even the "free," statistics-free half of that reasoning correctly.

## Visual representation

### The five-stage pipeline from SQL text to a runnable physical plan
```mermaid
flowchart LR
    SQL["SQL query string\n(from application)"] --> Parse["Parse\n→ Abstract Syntax Tree\n(raw string identifiers)"]
    Parse --> Bind["Bind\n(consult catalog:\nname → object ID)"]
    Bind --> Logical["Logical plan\n(WHAT: join A,B;\naggregate; sort)"]
    Logical --> Optimize["Optimizer\n(transformations +\nsearch + cost model)"]
    Optimize --> Physical["Physical plan\n(HOW: hash join,\nindex scan, ...)"]
    Physical --> Exec["Query/execution engine\n(Lectures 13-14)"]

    style Optimize fill:#333,color:#fff
```
Today's lecture covers only the two left-hand boxes inside "Optimizer" — transformations and search; the cost model itself (the box that actually judges "better") is next lecture's topic.

### Predicate + projection pushdown, before and after (the artist/album/appears example, §5)
```mermaid
flowchart TB
    subgraph Before["BEFORE — naive plan from the binder"]
        direction TB
        B1["Project: artist.name"] --> B2["Filter: artistID=appears.artistID\nAND artistID=artist.artistID\nAND albumName='Mushu Tribute'"]
        B2 --> B3["Cross join ×3\n(artist, appears, album)"]
    end

    subgraph After["AFTER — rules applied"]
        direction TB
        A1["Project: artist.name\n(pushed down below join)"] --> A2["Inner join\n(artist ⋈ appears)"]
        A2 --> A3["Filter: artistID = appears.artistID\n(pushed above the join it constrains)"]
        A2 --> A4["Scan: album\nwith Filter: albumName='Mushu Tribute'\n(pushed right above album scan)"]
    end

    Before -->|"split conjunction →\npredicate pushdown →\ncross join to inner join →\nprojection pushdown"| After
```
Every arrow inside "AFTER" is a transformation applied with zero cost-model consultation — each one is provably safe and provably no-worse by relational algebra alone.

## Worked example — built directly in your vault
Built `Examples/Lecture15-pushdown-rewrite.py`: a runnable, from-scratch toy query-plan rewriter that represents a logical plan as a small tree of operator nodes (`Scan`, `Filter`, `CrossJoin`, `Project`) and implements exactly the rules traced in §4–§5 — (1) split a conjunctive `Filter` into independent single-predicate filters, (2) push each resulting filter down past any join it doesn't need (predicate pushdown), (3) collapse a `CrossJoin` with a directly-matching join-predicate `Filter` sitting on top of it into a single `InnerJoin` node, and (4) push a `Project` down past joins when the join's other input doesn't need the projected-away columns. It replays the lecture's own artist/appears/album example, printing the plan tree before and after each rule fires, and includes an `assert`-based self-check confirming the rewritten tree still scans the same three base relations and applies the same three predicates as the original (i.e., it's a structurally different but logically equivalent plan) — the same correctness guarantee §4 insists every transformation must preserve.

## Real-world implementation guide
You run production workloads against Oracle, MongoDB, and (per your background) Spring/JPA stacks — you'll never write an optimizer, but this lecture explains exactly what's happening every time `EXPLAIN` surprises you:

1. **When `EXPLAIN` shows a plan you didn't expect, ask which family failed you, not just "why."** If the plan is missing an *obviously* safe rewrite (like Postgres's `value + 0` miss in §10), that's a heuristic/rule-based gap — no statistics will fix it; only rewriting your own SQL to avoid the wrapping expression will. If the plan picked a technically-valid-but-slower-than-expected join order or access method, that's a cost-model problem (next lecture's territory) — check whether statistics are stale (`ANALYZE`/equivalent) before assuming the optimizer is simply "dumb."
2. **Treat any expression wrapped around an indexed column as a potential SARGability killer.** Per §9–§10, `WHERE value + 0 = ...`, `WHERE UPPER(col) = ...`, `WHERE CAST(col AS x) = ...` are all common real-world ways applications accidentally defeat an index that would otherwise apply directly — rewrite to compare the bare column whenever possible.
3. **Be deliberate, not reflexive, about query hints.** Per §6, hints are a legitimate escape hatch when you can concretely show the optimizer is wrong *right now* — but they silently stop adapting as your data's distribution shifts, and they become unowned, undocumented landmines the moment their author leaves the team. Document *why* a hint exists and what statistical assumption it's pinned to, so a future maintainer can tell when it's gone stale.
4. **Never write a Cartesian product (explicit or accidental via a missing join condition) and expect the optimizer to save you cheaply** — per §4 and the running example, this is the single costliest mistake a human can make in SQL, and while most optimizers will try to rewrite it into a real join if a usable predicate exists anywhere in the query, a genuinely conditionless cross join has no rewrite available at all.
5. **If you ever evaluate or build a new SQL-speaking system** (an internal tool, a DSL compiler, a connector), know that building a Calcite-based or Postgres-internals-based optimizer from day one is a legitimate, common shortcut (§7) — nearly every brand-new database in the last decade either reuses one of these two or starts with the simplest possible heuristic/rule-based design, exactly as this lecture frames it.

Checklist for this week:
- [ ] Pull `EXPLAIN` output for one real, slow query you own and classify the surprise (if any) as a rule-based gap or a likely cost-model/statistics gap, per item 1 above.
- [ ] Grep your own codebase or ORM-generated SQL for any indexed column wrapped in an expression (`col + 0`-style accidental wrapping is common after ORM-generated date/numeric casts) and confirm whether it still uses its index.
- [ ] Run `Examples/Lecture15-pushdown-rewrite.py` and add one more predicate to the input plan, confirming by hand which rule should fire before running it.

## What the source doesn't tell you — community perspective (2024–2026)
- **PostgreSQL's own documentation confirms the lecture's "mostly exhaustive search" framing has an explicit, named exception the lecture didn't mention: the Genetic Query Optimizer (GEQO).** Once a query joins at least `geqo_threshold` relations (default 12), Postgres abandons near-exhaustive dynamic programming and switches to a genetic algorithm that encodes candidate join orders as integer strings ("chromosomes"), evolves a population of them using the standard cost-estimation machinery as a fitness function, and returns the best-of-population rather than a guaranteed-optimal plan — explicitly trading optimality for tractable planning time on very large joins, directly validating this lecture's "1,500-join dashboard query" anecdote as a real scenario production Postgres has to handle differently from the common case. *(Source: [PostgreSQL docs — Genetic Query Optimization (GEQO)](https://www.postgresql.org/docs/current/geqo-pg-intro.html))*
- **Apache Calcite's planner architecture is the concrete, documented version of this lecture's "most new systems reuse an off-the-shelf optimizer" aside.** Calcite ships two built-in planner engines matching this lecture's two families almost exactly: an exhaustive rule-application engine (heuristic, apply rules until no more fire) and a cost-based `VolcanoPlanner` — a top-down, Volcano/Cascades-style dynamic-programming planner that tracks `RelSubset` equivalence classes and fires rules via a prioritized rule queue, pruning branches whose cost already exceeds the best complete plan found so far. Its documented design is a direct, inspectable instance of this lecture's §7 and §11 material, implemented as a reusable library any new SQL engine can embed rather than build from scratch. *(Source: [Apache Calcite — org.apache.calcite.plan.volcano package docs](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/package-summary.html))*
- **The lecture's left-deep-tree restriction (System R, §11) is still load-bearing in modern Postgres, not just historical trivia** — Postgres's own planner documentation confirms the regular (non-GEQO) planner performs a "near-exhaustive search" constrained by the same join-order assumptions System R pioneered in the 1970s, and separately documents concrete, real optimizations the lecture didn't cover at all (because they postdate System R by decades): automatic left-join-to-inner-join conversion when safe, left-join *removal* entirely when the inner side is provably unique and unused, and self-join elimination for a table joined to itself on its primary key — showing the transformation-rule concept from §4 is still actively growing in real engines well past the "~500 rules max" ceiling this lecture floats for SQL Server. *(Source: [PostgreSQL docs — Planner/Optimizer](https://www.postgresql.org/docs/14/planner-optimizer.html); [DeepWiki — Postgres Query Planner and JOIN Optimization](https://deepwiki.com/postgres/postgres/2.2.2-query-planner-and-optimizer))*

## Deeper commentary — how this applies to your setup specifically
Given your background running Spring/JPA against Oracle and MongoDB, the most transferable idea here is treating `EXPLAIN` output as *evidence about which optimizer family failed*, not just "slow query, add an index." The `value + 0` bug (§10) is a direct, checkable analog of a real JPA/Hibernate footgun: ORMs routinely wrap indexed date or numeric columns in implicit casts or functions when generating query criteria (date-truncation helpers, enum-to-string conversions, `BETWEEN` rewrites using arithmetic), and exactly like Postgres's literal structural match, many engines will silently stop considering an otherwise-perfect index the instant that wrapping appears — no amount of `ANALYZE`/statistics-gathering fixes this, because it's a rule-based (SARGability) failure, not a cost-model one, per the first-principles breakdown above. Separately, MongoDB's "just run a few candidate plans and cache whichever returns first" strategy (explicitly named in §3) is worth knowing by name the next time a MongoDB query's performance seems to mysteriously change across otherwise-identical runs — that's the plan cache getting invalidated and re-racing candidates, not random variance.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one slow query you own in production.
- [ ] Before Lecture 16 (Query Optimization Part 2 / cost models), be able to explain from memory why join ordering needs a cost model while predicate/projection pushdown never does (the first-principles breakdown above).
- [ ] Run `Examples/Lecture15-pushdown-rewrite.py` and extend it with one more filter predicate, confirming by hand which transformation should fire before running it, mirroring the lecture's own worked trace.

## Questions / things to decide for your own vault
- Whether to add a short standing note cataloguing every "SARGability-breaking" pattern you personally encounter across Oracle/MongoDB/Postgres at work, since this lecture only demonstrates one concrete instance (`col + 0`) and the real list (casts, function wraps, implicit type coercions) is almost certainly longer in your own stack.
- Whether to cross-link this note to a future Calcite- or Volcano/Cascades-focused note if one gets built later in this vault, since the community-perspective section above only skims the architecture rather than building it out in full.

## Practice
- Exercises: [[Lecture 15 - Exercises]] · Answers: [[Lecture 15 - Exercises - Answers]]
- Quiz: [[Lecture 15 - Quiz]] · Answers: [[Lecture 15 - Quiz - Answers]]
- First-principles assignments: [[Lecture 15 - First-Principles Assignments]] · Answers: [[Lecture 15 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture15` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [PostgreSQL docs — Genetic Query Optimization (GEQO)](https://www.postgresql.org/docs/current/geqo-pg-intro.html) — the genetic-algorithm fallback Postgres uses above `geqo_threshold` joins, extending this lecture's "exponential search space" framing
- [PostgreSQL docs — Planner/Optimizer](https://www.postgresql.org/docs/14/planner-optimizer.html) — confirms left-deep-tree search and near-exhaustive dynamic programming in real Postgres
- [Apache Calcite — org.apache.calcite.plan.volcano package docs](https://calcite.apache.org/javadocAggregate/org/apache/calcite/plan/volcano/package-summary.html) — the real, embeddable Volcano/Cascades-style cost-based planner referenced in §7/§11
- [DeepWiki — Postgres Query Planner and JOIN Optimization](https://deepwiki.com/postgres/postgres/2.2.2-query-planner-and-optimizer) — modern transformation rules (join elimination, self-join elimination) beyond System R's original rule set

## Footnotes
[^1]: Selinger, P. Griffiths, et al. "Access Path Selection in a Relational Database Management System." ACM SIGMOD, 1979 — the IBM System R paper describing the original bottom-up, dynamic-programming, left-deep-tree cost-based optimizer referenced throughout §11, at ~1:14:06–1:15:13.
[^2]: Graefe, Goetz; McKenna, William J. "The Volcano Optimizer Generator: Extensibility and Efficient Search." ICDE, 1993 — the top-down/backward-chaining optimizer framework named in §11 as the ancestor of Cascades and of SQL Server's planner, at ~1:10:46–1:13:11.

## Claude's pick — what I'd flag as most important
- The heuristic-vs-cost-based boundary (§4, §7, and the first-principles breakdown) is the single most reusable idea in this lecture: whether a rewrite needs statistics or not is a property of the rewrite's *shape*, not of how "smart" the optimizer implementing it happens to be.
- The six-step worked example (§2) is worth re-deriving by hand from memory — it's the clearest concrete proof in the entire lecture that incremental, individually-small rule applications can compound into a 54,000x I/O reduction (2,000,000 → 37) on the exact same query.
- The live Postgres `ORDER BY value + 0` failure (§10) is the single most concretely actionable warning in the lecture — it's a real, reproducible, nameable optimizer blind spot you can check for directly in your own production queries today, with zero database-internals knowledge required.

## Related
- Previous: [[Lecture 14 - Parallel Query Engine Architectures]]
- Next: [[Lecture 16 - Query Optimization Part 2]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
