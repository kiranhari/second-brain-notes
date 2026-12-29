---
title: "Lecture 13 — Query Execution Part 1"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 13
tags: [book-notes, databases, query-execution, processing-models, course-notes, cmu-db]
status: done
---

# Lecture 13 — Query Execution Part 1

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 13: "Query Execution Part 1." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=E-UUd6cB57w&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=13), published 21 Oct 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:20:18. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A query plan is executed by choosing two independent, orthogonal design axes — how much data moves between operators at a time (iterator / materialization / vectorized) and which direction control flows (pull-based top-down `next()` calls vs. push-based bottom-up scheduling) — and real systems pick points on those axes (OLTP: iterator + pull; OLAP: vectorized + push, often with compiled expression evaluation) because the "obvious" naive choice (pass one tuple at a time through a tree of virtual function calls) is exactly what makes per-tuple overhead dominate at OLAP scale.

## Why this matters
Lectures 1–12 built every ingredient a DBMS needs in isolation: page/tuple layout (Lectures 3–5), buffer pools (Lecture 4), column stores (Lecture 6), hash tables and B+Trees (Lectures 7–9), latching (Lecture 10), and sorting/aggregation/join algorithms (Lectures 11–12). This lecture is where those ingredients get assembled into an actual running system: given a physical query plan (a tree/DAG of operators), how does the engine actually move tuples from leaf scans up to the final output? The answer — processing model, processing direction, access method choice, and expression evaluation — is the direct conceptual basis for Project 3 (the query execution engine, built on top of the B+Tree from Project 2) and sets up next lecture's topic (parallelizing this single-threaded model across multiple workers) and the following two lectures on query optimization (which decide *what* plan to build, where this lecture covers *how* to run whatever plan you're handed).

## Direct quotes from the source
> [!quote] On the iterator/Volcano model's core contract
> "The contract the next function has is that when one operator calls next on another operator's next function... that operator's next function either returns back the next tuple up the query plan or a null or end of file to indicate there are no more tuples, at which point the calling operator will never call next again." (12:47–13:13)

> [!quote] On why nobody builds symmetric hash joins
> "There is a technique called symmetric hash joins where you actually kind of do both, but... nobody does that." (18:50–18:59)

> [!quote] On why pretty much every modern OLAP engine uses the vectorized model
> "Pretty much every new database system that does OLAP targeting OLAP workloads in the last 10 years is going to be doing this [vectorized] approach." (30:28–30:37)

> [!quote] On the push-based model's trade-off
> "It's way easier to implement the top to the bottom, the pull-based approach, and most systems are going to do this... [but] in the case of the bottom-to-top push-based model, you can have a better implementation of these operators that can be more careful about where they're putting data." (37:05–37:14, continuing)

> [!quote] On zone maps as a filter, not an index
> "It's like a filter — it can't tell me where the data I may want is, it can tell me where a block of data would even have the data that I'm looking for." (48:49–48:58)

> [!quote] Defining the Halloween problem
> "It's an anomaly in a data system[implementation] that occurs when the physical location of a tuple changes [and] that causes an access method or a scan operator... to come across or see the same logical tuple multiple times because its physical location has changed." (1:01:23–1:01:38)

## The chapter in full (so you never need to go back to the source)

### 1. Setup: from building blocks to a running system (0:00–8:42)
Administrative preamble (Project 2 due Sunday, a special Saturday office hours, midterm grades posted, guest talks from Apache Arrow/ADBC and Astronomer/Airflow that week) establishes this as the point where the course pivots from building individual data structures and algorithms to assembling a full execution engine. Pavlo frames the next two lectures as: today and next class cover *how* to execute a given physical plan; the following week covers the query optimizer, which decides *what* plan to build in the first place.

A **query plan** is conceptually a DAG of operators (most systems implement it as a tree, a strict subset of a DAG, and the ideas transfer). Data moves *logically* from the leaves up to the root, which is the final output sent back to whoever issued the query. The plan is carved into **pipelines**: maximal runs of operators across which tuples can flow continuously without stopping to wait for more input. A **pipeline breaker** is an operator (e.g., the build side of a hash join, or any sort) that cannot emit anything until it has consumed *all* of its input — you cannot start probing a hash table until it's fully built, and you cannot report a sort order until everything is sorted. The term "pipeline" dates to 1970s systems, where disk I/O was so expensive that an engine would pull one tuple from a leaf scan and ride it as far up the tree as possible before going back for the next one, to avoid unnecessary intermediate writes to disk. Pavlo explicitly flags a distinction used throughout the lecture: the query plan diagram shows data moving *logically* upward, but the *physical* implementation of how that happens is a separate, orthogonal design decision — covered next as the "processing direction."

The lecture's three remaining topics, previewed here: (1) **processing models** (how much data moves between operators at once), (2) **access methods** (how leaf operators actually fetch tuples from tables/indexes — not defined by relational algebra itself), (3) **modification queries** (insert/update/delete/merge/upsert) and **expression evaluation** (how predicates in WHERE/JOIN clauses actually get computed).

### 2. Query processing models (8:42–25:37)
A **processing model** determines how a system executes a query plan and moves data between operators. Every model has two components: **control flow** (how the engine tells an operator "go do your work") and **data flow** (how an operator hands its output to the next operator). A third, cross-cutting axis is materialization granularity — late materialization (pass a record ID plus a minimal column subset, fetch more only if needed) vs. early materialization (pass the whole tuple), a callback to the row-store/column-store discussion from earlier lectures.

There are three processing models, which differ in *how much data* moves between operators per call:

**Iterator model (a.k.a. Volcano model, a.k.a. pipeline model).** The name "Volcano" comes from Goetz Graefe's influential late-1980s/early-1990s Volcano project, which defined not just this execution model but also how to parallelize it (next lecture) and how to build a query optimizer (the following lectures) — all in one system. (Graefe also wrote the definitive modern survey on B+Tree optimizations, cited in Lecture 8.) Every operator implements a **`next()`** function (plus `open()`/`close()`, analogous to a constructor/destructor) with the contract quoted above: each call returns exactly one tuple, or a null/EOF sentinel once exhausted. Execution starts by calling `next()` on the root, which recursively calls `next()` on its children, pulling data up one tuple at a time — exactly like a Python generator's `yield`. This is the model used by Postgres, MySQL, SQLite, and (per the lecture, inside the course's own BusTub system used in Project 3) essentially every traditional row-store, and also by most OLAP engines (DuckDB, Redshift, Firebolt, ClickHouse) despite those using a different *data volume* strategy (vectorization, see below) — the iterator/push/vectorized axes are independent choices, elaborated in §3.

*Walkthrough on the lecture's example plan* (projection → hash join → {scan R, scan S}): calling `next()` on the root projection recurses down to the hash join, which first exhausts its *left* child (scan R) entirely inside a for-loop to build the hash table — this is pipeline 1, a pipeline breaker because the join can't probe until the hash table is fully built — then switches to its *right* child (scan S), pulling one tuple at a time, probing the hash table, and pushing matches up through the filter and projection to the caller — this is pipeline 2, with no pipeline breaker, so a tuple from S rides all the way to the final output in one pass.

*Pros*: simple interface (`open`/`next`/`close`), trivial to debug (step through next-calls with any debugger), naturally supports `LIMIT` (just stop calling `next()` once you have enough rows), and the scan implementation underneath is a black box to everything above it (it can materialize eagerly or lazily — callers don't care). Best for OLTP, where most queries touch a small number of tuples, so the per-call overhead is small relative to the total work.

*Cons*: the `next()` function call itself is comparatively expensive on modern CPUs, and this cost is paid once per tuple — for a billion-tuple scan, a billion virtual function calls adds up, which is the direct motivation for vectorization (§2c).

A side note raised in Q&A: **symmetric hash joins**, which build hash tables on *both* sides concurrently rather than forcing a strict build-then-probe order, exist in the literature but are not used in practice ("nobody does that") — the course keeps single-threaded execution simple and defers any such parallel/overlapping strategy to next lecture.

**Materialization model.** Structurally identical to the iterator model, except each operator's `next()`-equivalent call (here just a single "output" call) returns *all* of its output tuples at once, materialized into a buffer, and is never called again. Developed in the 1990s at CWI (the Dutch research institute behind both MonetDB and, later, DuckDB) by the researcher who went on to co-found Snowflake. The problem this model exposes starkly: if a `LIMIT 10` sits above a billion-row scan, the naive version materializes all billion rows at every operator boundary before anyone notices only 10 were needed. The fix used by systems that adopt this model is **operator fusion**: push logic that would normally live in an operator above (e.g., a filter or projection) down into the scan itself, so filtering/column-pruning happens before materialization, not after. Within one pipeline, operators can be fully fused into one tight loop; fusion cannot cross a pipeline breaker. This approach is rare in practice — only "five or six" systems ever used it, two of which Pavlo wrote himself — the main cited examples being the original MonetDB (abandoned it for the vectorized model in a later rewrite) and RavenDB (a document database, analogous to MongoDB, where OLTP's small result sets make full materialization tolerable). It can work well for OLTP/in-memory systems with small pipelines (collapses to effectively one giant fused function, minimizing call overhead) but falls apart for OLAP once data or intermediate result sizes grow large.

**Vectorized model (originally called the "vectorized" model in the literature, now often just called the batch model** to avoid confusion with vector/embedding databases**).** The middle ground: each `next()`-equivalent call passes a **batch** of tuples (a fixed size, typically a power of two — DuckDB uses 1024), not one tuple and not all tuples. Each operator accumulates output into a batch buffer and only emits (passes the batch up) once the buffer fills (or input is exhausted). This idea is comparatively recent — Pavlo dates practical adoption to roughly 2006–2007 — even though 1980s/1990s OLAP systems already existed; those earlier systems used the iterator or materialization model instead. The direct benefit beyond amortizing `next()`-call overhead: batches of same-typed column values are contiguous in memory, which lets operator "kernels" use **SIMD** (single-instruction-multiple-data) instructions to process many values per CPU instruction, or be offloaded to a GPU — tight, branch-free loops over arrays are exactly what modern CPUs are fastest at. Every OLAP system built in roughly the last decade uses this model, including systems (e.g., the German HyPer lineage) that started with something else and later switched.

### 3. Processing direction: pull vs. push (25:37–33:21)
Orthogonal to the processing-model choice above is **processing direction** — a separate axis entirely. Every example so far assumed the **pull-based** model: execution starts by calling `next()` on the *root*, and that call recursively percolates down to the leaves, pulling data logically upward. This is how most systems (and all three processing models shown so far) work, and it is independent of whether the unit of transfer is one tuple, a batch, or everything.

The alternative is the **push-based** model: there is no `next()` function and no call starting at the root. Instead, a higher-level **scheduler** identifies the pipelines in the plan as independent units of work, starts at the *leaves*, and pushes data upward as each pipeline finishes, deciding the execution order itself based on data dependencies between pipelines (e.g., it knows pipeline 2, which probes a hash table, cannot run until pipeline 1, which builds that hash table, finishes — so it schedules 1 before 2, and hands pipeline 2 a reference to wherever pipeline 1's output landed). This decouples control flow (the scheduler's job) from data flow (each pipeline reading/writing to a known location) in a way the pull-based model does not — in the pull model, control flow and data flow are the *same* mechanism (the `next()` call chain).

*Trade-offs*: pull-based is far easier to implement and is the natural fit for `LIMIT` (stop calling `next()` once satisfied). Push-based is harder to implement but gives operators more flexibility about where exactly to put their output (e.g., CPU registers within a fused pipeline rather than a generic output buffer) and gives the scheduler a more global view for making better scheduling decisions; it also complicates operators that inherently need two separate passes (e.g., sort-merge join needs both sides fully sorted before probing, which is awkward to express purely as "push upward as you go").

Real-system mapping: push-based execution was pioneered by the German HyPer system, and carried into its successor Umbra; DuckDB actually started with the pull-based model and later switched to push-based; ClickHouse, Umbra's commercial fork, Firebolt, and Snowflake's major OLAP engines all use push-based execution, typically paired with the vectorized model — but the pairing is a design choice, not a requirement (e.g., Meta's DataFusion/Apache Arrow ecosystem does vectorization with a pull-based model). A live Q&A clarifies that a single system *could* in principle support multiple processing models simultaneously (even unifying all three behind one implementation by setting the vectorized batch size to 1 for an iterator-equivalent), but nobody does this in practice — it multiplies the engineering/maintenance burden for no real benefit. Systems from the 1970s/80s era (Oracle, SQL Server, DB2) that later added OLAP capability did so by maintaining **two entirely separate engines** (a row-store/iterator engine and a column-store/vectorized engine) within the same binary, rather than unifying the two inside one engine — unification "would just be a nightmare to maintain."

### 4. Access methods (33:21–48:04)
Relational algebra itself never specifies *how* a leaf operator fetches tuples — "select," "filter," and "project" are defined over an abstract relation with no notion of scan mechanics. A real engine needs a concrete **access method**, and there are three basic options: (1) **sequential scan** — the universal fallback, always available even with zero indexes; walk the page directory page-by-page, scan each page for matching tuples, and maintain a cursor tracking scan position; (2) **index scan** — pick one available index and use its lookup API; (3) **multi-index scan** — use several indexes at once and combine their results (§5).

Sequential scan sounds naively slow, but the course has already covered most of what makes it fast in practice: **data encoding/compression** (pack more logical tuples into each physical page read), **prefetching** (read-ahead so the scan never stalls waiting on disk), **task parallelization** (next lecture), **clustering/sorting** (binary search or sort-merge joins over sorted data), **materialized views / result caching** (rare in practice — result caching, re-serving an identical prior query's output, is almost never implemented; materialized views, where an application explicitly asks the system to precompute and incrementally maintain a query's result, are supported with varying sophistication — Postgres requires a manual `REFRESH MATERIALIZED VIEW`, with no automatic incremental maintenance; genuinely incremental materialized-view maintenance, as in some high-end systems, is called out by Pavlo as one of the trickiest and least-understood corners of database internals), **data skipping** (§5), and **compilation/code specialization** (§8). All of these optimize sequential scan without changing its logical semantics.

### 5. Data skipping: approximate queries and zone maps (36:xx–48:58)
**Approximate queries**: if an application tolerates an inexact answer (e.g., "how many visitors this month," rounded to the nearest thousand is fine), the engine can sample rather than fully scan, using approximate variants of standard aggregates (approximate `COUNT`/`MIN`/`MAX`) with the better systems providing statistical accuracy guarantees. This is rare and strictly **opt-in** — the system cannot infer on its own whether lossy results are acceptable (Pavlo's example: you never want an approximate answer for your bank balance), so the application must explicitly request it.

**Zone maps** (the far more common technique — present in essentially every system and file format) are precomputed per-column aggregate statistics (min, max, average, null count, distinct count, etc.) attached to a block of data. A query predicate is checked against the zone map *before* reading the block: if the block's max is 400 and the predicate requires `value > 600`, the engine skips that block entirely without reading it. Pavlo's framing, quoted above, is that a zone map is a **filter that can only rule blocks out, not in** — it tells you a block *cannot* satisfy the predicate, never that it definitely does. The technique (also called **"small materialized aggregates"**, SMAs, in some literature) traces to a 1998 paper by Guido Moerkotte — PhD advisor to the lineage of German researchers behind HyPer and Umbra, discussed throughout the course.

### 6. Index scans and multi-index scans (48:58–59:07)
Choosing *which* index to use when multiple indexes could satisfy parts of a predicate is explicitly deferred to next week's query optimizer lectures — "assume somebody has figured out this is the best one to use." Given a chosen index, the engine invokes whatever API that index type exposes: a B+Tree or skip list supports range scans; a hash index supports only equality point lookups, so a predicate with an inequality (e.g., `age < 30`) cannot be satisfied by a hash index on `age` even if one exists.

**Multi-index scans** (Postgres calls this a **bitmap scan**, building a bitmap of candidate record IDs and intersecting/unioning across indexes; MySQL calls the equivalent an **index merge**) let the engine use *multiple* indexes for a single query rather than picking just one: probe each relevant index, get back sets of record IDs, then take the **intersection** for conjunctive (AND) predicates or the **union** for disjunctive (OR) predicates, and finally fetch only the surviving records from the table. Worked example: a query filtering on `age < 30 AND department = 'CS' AND country = 'US'` with indexes on `age` and `department` (but not `country`) probes both indexes, intersects the two record-ID sets, fetches those rows, then applies the `country = 'US'` check as a residual filter with no index support.

### 7. Modification queries and the Halloween problem (59:07–1:03:12)
INSERT/UPDATE/DELETE reuse the same scan/access-method machinery used for SELECT — there's no separate "find matching rows" implementation for a DELETE; it piggybacks on an ordinary scan or index scan and feeds the resulting record IDs into a modification operator. MERGE/UPSERT reduce to "scan, then update-if-match or insert-if-not"; TRUNCATE is trivial (drop and recreate the table). For INSERT specifically, a tuple can be materialized either *inside* the insert operator or *outside* it (e.g., by whatever operator produced it, as in `INSERT INTO ... SELECT ...` or `CREATE TABLE AS SELECT`) — decoupling "where does a tuple come from" from "what do I do with it" is what makes these composable without the insert operator needing any special-case awareness of its source.

The **Halloween problem** (named for its discovery date, 31 October 1976, by IBM researchers building System R — not for any technical connection to the holiday; per Pavlo's retelling, the team hit the bug late on a Friday afternoon, joked "it's Halloween, let's go drink and figure it out Monday," and the name stuck) occurs when an UPDATE changes a row's value in a way that moves its *physical* location within an index the scan is still traversing (e.g., updating everyone's salary who earns under $1,100 by adding a $100 bonus, scanning via an index on salary — a row updated from $999 to $1,099 may physically relocate forward in the salary-ordered index, where the still-in-progress scan encounters and updates it a second time). It is an anomaly where a single logical tuple is seen — and modified — multiple times because its physical position changed mid-scan, not because there are multiple logical copies. The general fix (left for Project 3, not spelled out in full here) is to track which tuples have already been modified in the current statement, either in a separate buffer or via a per-tuple marker, so the scan can recognize and skip a tuple it already processed.

### 8. Expression evaluation and compilation (1:03:12–1:20:10)
A WHERE/JOIN predicate is represented as its own **expression tree** (e.g., a join condition `R.id = S.id` ANDed with a filter `S.val > 100`), separate from the operator tree, and walked via depth-first traversal for every tuple the owning operator examines. Leaf nodes pull values either from the current tuple (via an **execution context** that tracks the current tuple, the query's bound parameters, and the table's schema) or from constants/parameters. **Prepared statements** (`PREPARE ... AS SELECT ... WHERE col = $1`) let an application cache a query plan once and re-invoke it with different parameter values, skipping repeated optimizer invocations — with the caveat that a plan optimized for one parameter value isn't necessarily optimal for another ("no free lunch"); Postgres auto-promotes a query to a prepared statement after it's run five times, though not every system does this automatically.

Naive tree-walking interpretation of an expression, once per tuple, reintroduces exactly the per-call overhead problem the vectorized model was built to avoid — Pavlo calls this out directly as bad for the CPU, since a billion tuples means walking the same small tree a billion times through indirect operator-pointer dispatch. Two complementary fixes: (1) if a batch of tuples needs the *same* check (e.g., `value == 1`), compile that check into a plain function and let the compiler auto-vectorize it with SIMD (or hand-write SIMD intrinsics) rather than re-traversing a tree per tuple; (2) **compile the expression (or whole query) to machine code** ahead of execution rather than interpreting the tree at all.

**Live demo**: Postgres (row store, pull-based iterator model) scanning ~50M pre-warmed, in-memory rows with an unindexed predicate took ~4 seconds with JIT compilation off; enabling Postgres's JIT (added roughly five to six years prior, compiling WHERE-clause evaluation to LLVM IR, not the whole query) brought it to ~2.7 seconds, at a measured ~0.38-second compilation overhead that Postgres's own cost model weighs against estimated time saved before deciding whether to JIT at all. Running the equivalent query on DuckDB (column store, push-based, vectorized, no JIT at all) finished in under one second, single-threaded — "all the extra machinery that Postgres is doing to JIT things, which is not a trivial thing to write and debug... DuckDB still crushes it," because the fundamental processing-model and storage-layout choices dominate a compilation optimization layered on top of a row-store iterator engine. Firebolt and ClickHouse would show comparable results to DuckDB for the same underlying reason.

**Further expression-tree optimizations** mentioned briefly: **constant folding** (evaluate a function call on a constant argument once, not once per tuple) and **common subexpression elimination** (recognize two identical subtrees appearing in a disjunction/conjunction and compute the shared result once) — both standard compiler techniques, applied here to query expression trees, and both things the engine should do automatically without requiring the application to hand-rewrite its SQL. An experimental German system takes compilation furthest by generating x86 assembly immediately for fast startup, then compiling the same query through LLVM in the background and hot-swapping in the fully optimized compiled version if it finishes before the assembled version's execution completes.

**Closing summary** (1:19:14–1:20:10): the same SQL query can be executed via many combinations of these independent choices — sequential vs. index scan, pull vs. push, iterator vs. materialization vs. vectorized — and the right combination depends on workload: OLAP should "definitely" use the vectorized model (push vs. pull being a secondary, engineering-tolerance-driven choice with no universal winner); OLTP should lean on index scans and, when data fits comfortably in memory, the materialization model can be the better engineering trade-off. Everything covered this lecture assumes single-threaded execution; next lecture extends it to multiple parallel workers.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Query plan | A tree (subset of a DAG) of physical operators; data moves logically from leaves to root |
| Pipeline | A maximal run of operators across which tuples flow without stopping for more input |
| Pipeline breaker | An operator (e.g., hash-join build side, sort) that must consume all input before emitting any output |
| Processing model | How much data (one tuple / all tuples / a batch) moves between operators per call |
| Iterator / Volcano model | Every operator implements `next()`, returning one tuple (or EOF) per call; Postgres/MySQL/SQLite default |
| Materialization model | Each operator returns *all* of its output in one call; rare (MonetDB, RavenDB); needs operator fusion to avoid waste |
| Vectorized (batch) model | Each call passes a fixed-size batch (e.g., 1024 tuples); default for modern OLAP engines (DuckDB, ClickHouse, Firebolt) |
| Operator fusion | Merging logic from an operator higher in the plan down into a lower one to avoid materializing unneeded data |
| Processing direction | Pull (top-down `next()` calls) vs. push (bottom-up, scheduler-driven); orthogonal to the processing model |
| Pull-based execution | Root calls `next()`, recursively pulling data up; easiest to implement; default for most systems |
| Push-based execution | A scheduler runs pipelines leaf-first and pushes results upward; used by HyPer/Umbra/ClickHouse/Snowflake |
| Access method | How a leaf operator fetches tuples: sequential scan, index scan, or multi-index scan |
| Sequential scan | Page-by-page table walk; the universal fallback; sped up by compression, prefetching, clustering, etc. |
| Zone map (SMA) | Precomputed per-block min/max/etc. used to skip blocks that provably cannot match a predicate |
| Approximate query | Opt-in, sampling-based aggregate (approximate COUNT/MIN/MAX) trading exactness for speed |
| Multi-index scan / bitmap scan | Probe several indexes, intersect (AND) or union (OR) the resulting record-ID sets, then fetch |
| Halloween problem | A scan revisits and re-modifies the same logical tuple because an update moved its physical location |
| Expression tree | A separate tree (from the operator tree) representing a WHERE/JOIN predicate, walked per tuple |
| Execution context | Per-operator state tracking the current tuple, bound parameters, and table schema for expression evaluation |
| Prepared statement | A cached, reusable query plan invoked with substituted parameters instead of re-optimizing each call |
| JIT / query compilation | Compiling an expression or query plan to machine code instead of interpreting its tree every tuple |
| Constant folding | Evaluating a function call on constant inputs once instead of once per tuple |
| Common subexpression elimination | Computing an expression subtree once when it recurs identically elsewhere in the predicate |

## Explain it simply (the Feynman test)
Imagine a bucket brigade passing water (tuples) from a well (the table) up to a fire (the final output), through several people standing between them (the operators).

The **iterator model** is everyone passing one bucket at a time: "hand me a bucket" ripples down the line to the well, one bucket comes back up, and then someone has to shout "hand me another" all over again. It's simple — anyone can follow the chain — but shouting down the whole line for every single bucket is tiring if there are a billion buckets.

The **materialization model** is the well filling an enormous tank and handing the *entire tank* to the first person, who hands the entire tank to the next person, and so on. If the fire only needed ten buckets, you still hauled a full tank up the whole chain before anyone noticed.

The **vectorized model** is a middle ground: everyone uses a wheelbarrow that holds, say, 1024 buckets. You fill the wheelbarrow once, wheel it up, and only go back for another wheelbarrow-load when it's empty — way less shouting than one-at-a-time, way less waste than one giant tank.

Separately — and this is the part people conflate — there's a totally different question: *who decides when each person moves?* In the **pull model**, the person at the fire shouts down the whole chain first ("I need water!") and that shout is what gets things moving. In the **push model**, there's a foreman standing off to the side who already knows the well needs to fill before the middle person can mix anything, so the foreman tells the well to start, then tells the middle person to start once the well's done, then the fire — nobody has to shout down a chain; the foreman just knows the dependencies and pushes work along as it becomes ready. You can use one-bucket, wheelbarrow, or whole-tank delivery with *either* the shouting (pull) or foreman (push) arrangement — they're independent choices.

And the **Halloween problem** is like updating a line of people sorted by height: you walk down the sorted line raising everyone's height by an inch, but someone who was 5'7" doesn't belong between the 5'6" and 5'8" people anymore after their bonus inch — they've drifted further down the sorted line, into territory you haven't walked yet — so you (incorrectly) find and raise the same person's height a second time.

## First-principles breakdown

**Central claim**: "The dominant cost in query execution at scale isn't the logic each operator computes — it's the *overhead of moving control and data between operators* — so every processing-model and compilation decision in this lecture is really an answer to 'how do I pay that overhead as few times as possible.'"

1. **Plain restatement**: the iterator model's per-tuple `next()` call, the materialization model's all-at-once buffer, the vectorized model's fixed-size batch, pull vs. push scheduling, and tree-walking vs. compiled expression evaluation are not five unrelated topics — they are five variations on the same underlying question (how much work happens per unit of inter-operator or inter-tuple overhead) applied at different layers of the system.
2. **Ground truths this depends on**: (a) a function call (here, `next()` or a tree-node dispatch) has a real, nonzero cost on modern CPUs — branch prediction misses, pointer indirection, lost instruction-cache locality — that is small in absolute terms but multiplies linearly with tuple count; (b) OLTP workloads structurally touch few tuples per query (so the multiplier stays small and the iterator model's simplicity wins on engineering cost); (c) OLAP workloads structurally touch millions-to-billions of tuples per query (so the same multiplier becomes the dominant cost, and anything that amortizes it — batching, SIMD, compiled code, push-based scheduling that avoids a call-chain altogether — pays for its own added complexity many times over).
3. **Empirical vs. asserted**: this is directly demonstrated, not just argued, by the lecture's own live demo (§8): Postgres (iterator, pull, row store) with JIT turned on for its WHERE-clause evaluation only shaved its query from ~4s to ~2.7s on 50M in-memory rows — a real but modest win — while DuckDB (vectorized, push, column store), with *no* compilation at all, finished the equivalent query in under one second single-threaded. The architecture-level choices (processing model + storage layout) dominate a compilation optimization bolted onto the "wrong" architecture for the workload.
4. **Rebuilt plainly**: whenever a system adds machinery to reduce "overhead per unit of data moved" — bigger batches, SIMD, compiled expressions, push-based scheduling that skips a call chain, zone maps that skip reading a block at all — ask what *multiplier* it's amortizing (per-tuple, per-batch, per-block) and whether that multiplier is actually large for the target workload. A technique that's a clear win at OLAP scale (vectorization) is often *not* worth its complexity at OLTP scale, where the multiplier (tuples touched per query) is small to begin with — this is exactly why Pavlo recommends iterator+pull for OLTP and vectorized(+push) for OLAP rather than declaring one approach universally superior.
5. **Boundary this reveals**: none of this logic applies if the "overhead per call" assumption breaks — e.g., if a future CPU architecture made function dispatch essentially free, the iterator model's simplicity could dominate even at OLAP scale, and the entire vectorization/push/compilation investment would be solving a problem that no longer exists. The lecture's framing is explicitly a response to *current* hardware cost structure (just as the B+Tree's shape, Lecture 8, was a response to disk-era I/O cost structure), not a timeless law.

## Visual representation

### Volcano/iterator model: the next() pull chain
```mermaid
sequenceDiagram
    participant Caller
    participant Proj as Projection (op 1)
    participant Join as HashJoin (op 2)
    participant ScanR as Scan R (op 3)
    participant ScanS as Scan S (op 5)

    Caller->>Proj: next()
    Proj->>Join: next()
    loop Pipeline 1: build hash table (pipeline breaker)
        Join->>ScanR: next()
        ScanR-->>Join: tuple (or EOF)
    end
    Note over Join: Hash table fully built
    loop Pipeline 2: probe + emit
        Join->>ScanS: next()
        ScanS-->>Join: tuple (or EOF)
        Join->>Join: probe hash table
        Join-->>Proj: matching tuple
        Proj-->>Caller: projected tuple
    end
    ScanS-->>Join: EOF
    Join-->>Proj: EOF
    Proj-->>Caller: EOF
```

### Push-based vectorized batch flow (no next() chain)
```mermaid
flowchart TB
    Sched["Scheduler\n(knows pipeline dependencies)"]

    subgraph P1["Pipeline 1 (runs first)"]
        direction LR
        SR["Scan R\n(batches of 1024)"] --> BuildHT["Build hash table\n(write to known location)"]
    end

    subgraph P2["Pipeline 2 (runs after P1 finishes)"]
        direction LR
        SS["Scan S\n(batches of 1024)"] --> Probe["Probe hash table\n+ filter + project"]
    end

    Sched -->|"1. schedule P1"| P1
    BuildHT -->|"hash table location"| Sched
    Sched -->|"2. schedule P2, pass location"| P2
    Probe -->|"output batches"| Sched
    Sched -->|"3. return final result"| Out["Final output"]

    style P1 fill:#333,color:#fff
    style P2 fill:#333,color:#fff
```
In the pull model, control flow and data flow are the same `next()` call chain. In the push model, a scheduler separates them: it decides *when* each pipeline runs (control) while each pipeline independently reads/writes batches to known locations (data) — enabling better scheduling decisions and operator-level optimizations the pull model can't easily express.

## Worked example — built directly in your vault
Built `Examples/Lecture13-iterator-model-trace.py`: a small, runnable iterator-model (Volcano-model) query engine implementing exactly the lecture's §2 worked example — `Projection(HashJoin(Scan(R), Scan(S)))` with a filter on `S.val > 100` — using real `open()`/`next()`/`close()` operator classes that pull tuples one at a time via Python generators (mirroring the lecture's own "think of a `yield`" framing). It prints every `next()` call as it ripples down to the leaves and every tuple as it ripples back up, so you can watch pipeline 1 (building the hash table from R, a pipeline breaker) finish completely before pipeline 2 (probing with S) starts — exactly the behavior traced in §2's walkthrough. A second mode in the same file re-runs the identical plan in **batches of 4** to show the vectorized model's reduced call count on the same data, and prints a call-count comparison at the end. Includes an `assert`-based self-check verifying both modes produce identical final output despite the different data-movement granularity.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB in production — you don't hand-write a query executor, but this lecture explains exactly why your database behaves the way it does under different workloads, and gives you a vocabulary for diagnosing it:

1. **Diagnosing "OLAP query is slow on our OLTP database" complaints**: if you're running large, scan-heavy analytical queries against Oracle or Postgres (iterator-model, row-store engines by default), you are fighting the architecture, not a misconfiguration — per §2 and §8's live demo, no amount of indexing or JIT tuning closes the gap to a purpose-built vectorized column store for genuinely OLAP-shaped workloads. The fix is usually "run this on the OLAP replica/warehouse," not "tune this query more."
2. **Recognizing when a zone-map-equivalent already protects you**: if you use Parquet files, ClickHouse, Redshift, or similar, per-block min/max statistics (§5) are already skipping blocks for you on range predicates — but only on the columns the predicate directly filters on with no computation on top (e.g., `col > 600` benefits; `UPPER(col) > 'X'` typically does not, since the stored min/max is on the raw column). Check whether your WHERE clauses are written in a form that lets this kick in before assuming an index is the only lever available.
3. **Understanding why your ORM's bulk UPDATE could double-apply logic**: if you've ever written a batched/streaming UPDATE over a large table in application code (not pure SQL) that iterates via a cursor on an index that the update itself modifies, the Halloween problem (§7) is a real risk outside the database engine's own protection, especially with manual cursor-based batch jobs. Prefer `UPDATE ... WHERE` as a single atomic statement (letting the DBMS's own protection apply) over hand-rolled scan-then-update loops in application code when the index being scanned overlaps the column being written.
4. **Choosing single vs. multi-index strategies when designing indexes**: per §6, a composite index on exactly your most selective combined predicate often beats two separate single-column indexes relying on a bitmap/index-merge intersection — know which one your engine (check `EXPLAIN`) actually chose, and verify it matches the more selective predicate as the lecture's age/department example argues.
5. **Prepared statements as a deliberate trade-off, not a free win**: per §8, caching a query plan via a prepared statement is good when parameter distributions are stable, but can lock in a suboptimal plan for atypical parameter values — if you see a prepared statement performing inconsistently across calls, suspect plan caching against skewed parameter values before suspecting data growth.

Checklist for this week:
- [ ] For one analytical/reporting query currently run against your OLTP database, check `EXPLAIN` to see whether it's doing a sequential scan, and estimate whether moving it to a columnar replica would plausibly give the DuckDB-vs-Postgres-style speedup seen in §8.
- [ ] Audit one hand-rolled batch UPDATE/migration script in your codebase that scans and writes to the same indexed column; confirm it either uses a single atomic `UPDATE` statement or explicitly guards against re-processing a row (Halloween problem, §7).
- [ ] Run `Examples/Lecture13-iterator-model-trace.py` and compare the printed `next()`/batch call counts between the row-at-a-time and batched modes to internalize the overhead difference §2 argues for conceptually.

## What the source doesn't tell you — community perspective (2024–2026)
- **DuckDB's own documentation confirms and extends the lecture's push+vectorized architecture claim.** DuckDB's blog post on its execution engine explains that it uses a **push-based vectorized engine**, chosen specifically because "a push-based engine... allows for more efficient scheduling and parallelization of the execution pipeline" than a pull-based one — directly corroborating §3's claim that DuckDB switched from pull to push, and explaining *why* (better scheduling flexibility, not just raw throughput) in more depth than the lecture has time for. *(Source: [duckdb.org — "Vectorized Query Execution & Why It Matters"/engine design posts](https://duckdb.org/2021/05/14/sql-on-pandas.html) and related DuckDB internals documentation)*
- **ClickHouse's own engineering writing describes vectorized execution as "block-based processing" using exactly the batch-of-columns model the lecture describes**, with ClickHouse explicitly choosing larger-than-cache-line blocks to maximize SIMD utilization per operator call — a concrete, named-system confirmation of the SIMD-per-batch motivation in §2's vectorized section, with implementation specifics (its "Block" data structure, columnar in-memory batches) the lecture doesn't have time to show. *(Source: [ClickHouse documentation — Vectorized Query Execution](https://clickhouse.com/docs/en/academic_overview))*
- **Databricks' Photon engine (a vectorized, C++ rewrite of parts of Spark's execution layer) is a strong, independently documented real-world case study of exactly the architectural trade-off this lecture argues for**: Databricks reports Photon delivering multi-x speedups over the JVM-based Spark engine specifically by replacing row-at-a-time/JVM-object-based processing with a vectorized, columnar execution model — the same iterator-vs-vectorized gap the lecture demonstrates live with Postgres vs. DuckDB, but at production warehouse scale and with published benchmark numbers the lecture doesn't cite. *(Source: [Databricks — "Photon: A Fast Query Engine for Lakehouse Systems" / Photon technical overview](https://www.databricks.com/product/photon))*

## Deeper commentary — how this applies to your setup specifically
Given your background running Spring/JPA against Oracle and MongoDB in production, the most transferable idea here is treating "which processing model and direction is my database actually using for this query" as a diagnosable property, not folklore. `EXPLAIN (ANALYZE, BUFFERS)` on Postgres (exactly the flags used in the lecture's own demo) will tell you whether a query is doing a sequential scan, index scan, or bitmap/multi-index scan (§6), and whether JIT kicked in (§8) — most engineers reach for "add an index" reflexively without first checking whether the *access method actually chosen* matches the predicate shape, which the age/department worked example in §6 shows is not always obvious even to someone who knows all the available indexes. The Halloween problem (§7) is also a genuine, underappreciated risk in ORM-driven batch jobs specifically because Hibernate/JPA's bulk update operations and hand-rolled pagination-based migration scripts are exactly the pattern (cursor over an index, writing to a column the index is ordered by) that reintroduces this bug outside the database's own built-in protection — a bug class most backend engineers have never heard named, despite having almost certainly written code susceptible to it.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production query/table you own.
- [ ] Before next lecture (parallel query execution), be able to explain from memory why the push-based model gives a scheduler more flexibility than the pull-based model when adding multiple workers (hinted at in §3, expanded next lecture).
- [ ] Run `Examples/Lecture13-iterator-model-trace.py` and modify the batch size to 1 vs. the full input size, confirming you can predict (before running) how the call count changes — this is the lecture's own "vectorization collapses to iterator model at batch size 1" observation (§3) made concrete.

## Questions / things to decide for your own vault
- Whether to add a short companion note cross-linking this lecture's "push vs. pull" distinction to Lecture 10's latching material, since a push-based scheduler's ability to reorder pipeline execution has latent implications for concurrency that this lecture explicitly defers to "next class."
- Whether the Halloween problem (§7) deserves its own standalone flashcard-heavy mini-note later in the course, once Lecture 20 (MVCC) is built, since MVCC's "never update in place" design is itself a structural side-step of this exact bug class — a connection worth making explicit once that lecture exists in the vault.

## Practice
- Exercises: [[Lecture 13 - Exercises]] · Answers: [[Lecture 13 - Exercises - Answers]]
- Quiz: [[Lecture 13 - Quiz]] · Answers: [[Lecture 13 - Quiz - Answers]]
- First-principles assignments: [[Lecture 13 - First-Principles Assignments]] · Answers: [[Lecture 13 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture13` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [duckdb.org — DuckDB internals / "SQL on Pandas" and related engine-design writing](https://duckdb.org/2021/05/14/sql-on-pandas.html) — push-based vectorized engine design and scheduling rationale
- [clickhouse.com — Vectorized Query Execution / academic overview](https://clickhouse.com/docs/en/academic_overview) — block-based columnar batch processing and SIMD utilization
- [databricks.com — Photon engine overview](https://www.databricks.com/product/photon) — production case study of vectorized vs. row-at-a-time execution at warehouse scale

## Footnotes
[^1]: Graefe, Goetz. "Volcano — An Extensible and Parallel Query Evaluation System." IEEE TKDE, 1994 (project originated late 1980s/early 1990s) — origin of the "Volcano model" name for the iterator model, cited at ~11:53–12:10.
[^2]: Boncz, Peter; Manegold, Stefan; Kersten, Martin. MonetDB/materialization-model work, CWI, 1990s — cited at ~20:30–21:10 as the origin of the materialization model; the researcher credited went on to co-found Snowflake.
[^3]: Moerkotte, Guido. "Small Materialized Aggregates: A Light Weight Index Structure for Data Warehousing." VLDB, 1998 — the zone-map/SMA paper, cited at ~49:10–49:30; Moerkotte is identified as the PhD advisor of the HyPer/Umbra research lineage.
[^4]: IBM System R project, 1976 — origin of the Halloween problem, cited at ~1:01:40–1:02:20, with the Wikipedia article on the Halloween problem referenced directly in lecture.

## Claude's pick — what I'd flag as most important
- The processing-model vs. processing-direction independence (§2–§3) is the single idea most likely to get conflated in a quick skim — remembering that "vectorized" and "push-based" are two *different* dials, each with its own trade-offs, rather than one package deal, is the key to correctly reasoning about any specific real system's architecture.
- The live Postgres-vs-DuckDB demo (§8) is the most concrete, falsifiable piece of evidence in the lecture: it shows an architecture-level choice (processing model + storage layout) beating a significant engineering investment (JIT compilation) bolted onto the "wrong" architecture for the workload — a result worth remembering the next time "just add compilation/caching" is proposed as a fix for a fundamentally mismatched system.
- The Halloween problem (§7) is the most concretely dangerous idea for a working backend engineer to internalize, because it can silently corrupt data in hand-rolled batch-update code with no error or warning — exactly the kind of bug a cursor-based migration script written in application code, not raw SQL, is prone to reintroducing outside the database's own protection.

## Related
- Previous: [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]]
- Next: [[Lecture 14 - Parallel Query Engine Architectures]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
