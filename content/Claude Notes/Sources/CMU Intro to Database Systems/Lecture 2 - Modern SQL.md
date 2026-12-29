---
title: "Lecture 2 — Modern SQL ✸ dbt Database Talk"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 2
tags: [book-notes, databases, sql, dbt, course-notes]
status: done
---

# Lecture 2 — Modern SQL ✸ dbt Database Talk

> [!cite] Source reference
> *CMU 15-445/645: Intro to Database Systems (Fall 2025)*, Lecture 2: "Modern SQL." Instructor: **Andy Pavlo**, Carnegie Mellon University (https://www.cs.cmu.edu/~pavlo/). Guest "Database Flash Talk" (starting ~1:05:54): **Drew Banin**, co-founder of **dbt Labs**, on dbt (data build tool) (https://www.getdbt.com/). Video: [#02 - Modern SQL ✸ dbt Database Talk — YouTube](https://www.youtube.com/watch?v=O5gU9NQjCAs&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=2), published 28 Aug 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Fetched (transcript extracted) 2026-12-28. Full runtime 1:17:42. This note is built from the lecture's full transcript, not a secondhand summary. **This is a flagged "Database Talk" lecture: roughly the last 12 minutes are an industry guest talk by dbt Labs, not Pavlo's own material.**

> [!summary] One-line takeaway
> SQL is a 50-year-old standard that every real database vendor implements slightly differently (strings, dates, concatenation, regex), and the "modern" layer on top of basic SQL — grouping sets, lateral joins, CTEs, window functions — exists precisely to let you pack more logic into one declarative query instead of making the database and application go back and forth; dbt then takes that same raw SQL and turns it into version-controlled, testable, lineage-tracked data pipelines on top of a data warehouse.

## Why this matters
This is lecture 2 of 25. Lecture 1 established the relational model and relational algebra as the *theoretical* foundation; this lecture is the practical query-language layer on top of it — the thing you will actually type for the rest of your career. Pavlo is explicit that SQL is the single most important thing in this course to walk away knowing, because (per his own cited annual survey) students rank SQL the #1 language they need professionally, ahead of Python and Java. The lecture also seeds two threads that recur all semester: (1) "SQL standard says X, but no system implements X exactly" — a live, repeated demo across six real systems (Postgres, MySQL, SQLite, DuckDB, ClickHouse, Firebolt, SQL Server) — and (2) that query execution internals (how nested queries get converted to joins, how CTEs get materialized) are deferred to later lectures on query optimization and execution. The dbt talk is included because dbt sits one layer above raw SQL and is, per both Pavlo and Banin, one of the most widely used tools in the entire modern data stack — directly motivated by the "giant mess" of hand-written, undocumented ETL pipelines that forms once an organization has more than one database.

## Direct quotes from the source
> [!quote] On why SQL persists despite being old and imperfect (7:29–8:13)
> "Certainly has its uh rough spots. Uh but every attempt to try to replace it in the last 50 60 years has failed... It was here before you're born. It'll be here after we die."

> [!quote] On why nobody implements the standard exactly (33:18–33:52)
> "there's no system in the world that I'm aware of that implements exactly the SQL 92 standard as as as written. They're always going to be slightly off."

> [!quote] On the origin of SQL's quirks (34:44–35:00)
> Recounting asking MySQL's creator why MySQL diverges so much from the standard: "because we just did — it was the 90s. I don't know. This is what he said... it's oftentimes it's many times it's like some guy sitting there like, 'Oh, I'll do it this way.' And then everyone's like, 'All right, good.'"

> [!quote] On the design philosophy behind modern SQL features like grouping sets (18:46–19:11)
> "we can be nice to [the database] and actually produce queries for it that it has a better time reasoning about and crunching on" — i.e., packing more semantic intent into one query so the engine can optimize across it, instead of running many round trips.

> [!quote] Drew Banin (dbt) on the problem dbt exists to solve (1:07:57–1:08:49)
> "there's a giant mess here. There's no semblance of data lineage... no documentation... no semblance of a deployment process... no sense of QA... you get duplicated business logic for each of your different use cases."

> [!quote] Drew Banin on what dbt actually is, distilled (1:13:19–1:13:30)
> "If you take anything away, it's transform data into [a] data warehouse and do it like a software engineer would write code."

## The chapter in full (so you never need to go back to the source)

### 1. Recap and framing (0:00–2:06)
Quick logistics (Pavlo traveling, Project 0 due Sept 7, Homework 1 released same day) followed by a one-sentence recap of Lecture 1: the relational model is the superior way to represent data, relational algebra is the formal toolkit for manipulating it. Today's lecture reframes SQL as a *higher-level* query language built on top of relational algebra — relational algebra itself will resurface later in the course when query execution/optimization is covered, because the optimizer's job is essentially to translate SQL back down into algebra-like operator trees.

### 2. History of SQL (2:06–7:25)
Ted Codd's 1970 relational model paper said nothing about implementation or query syntax. IBM picked it up (despite making money on the pre-relational IMS system) and prototyped in England, first producing a clunky, keyboardless language called **SQUARE** that nobody used. The team moved to IBM San Jose and built **System R**, a hugely influential prototype ("IBM invented a bunch of that crap in the 1970s" — many ideas covered later in the course trace back to it). Donald Chamberlin and Raymond Boyce created **SEQUEL** (Structured English Query Language) in 1972; renamed **SQL** after a trademark dispute when IBM commercialized it in the 1980s (hence old-timers and "MySQL" pronounced "my-sequel"). IBM's commercial lineage: System/38 (defunct), SQL/DS (maintenance mode), **DB2** (1983, still powers much real-world banking infrastructure today). Oracle, founded by Larry Ellison, copied IBM's approach early and became the dominant commercial competitor. Berkeley's Ingres had its own language, Quel, but lost out once DB2 made SQL the de facto standard — ANSI standard in 1986, ISO international standard in 1987. SQL keeps evolving: the most recent revision (SQL:2023, per the lecture "March 2023") added **property graph queries** (competing with Neo4j/Dgraph-style graph databases) and multidimensional arrays. Pavlo's framing: SQL survives specifically *because* it's extensible — each decade's "hot" paradigm (XML, JSON, now graph/AI) gets absorbed into the standard rather than replacing it. The baseline bar for "a system supports SQL" is **SQL-92** conformance: select/insert/update/delete, create table/index, basic transactions.

### 3. Is SQL going away? (7:25–11:27)
Pavlo addresses the live "LLMs will replace SQL" narrative directly: people claiming natural language or LLM-generated code will replace SQL have said this every decade for 50–60 years and have always been wrong. The closest real contender to *extending* rather than replacing SQL is Google's **Pipe SQL syntax**. His prediction: LLMs may become a *first draft* generator for SQL (similar to how high-level languages compile to assembly) but everyone will still need to understand the SQL that comes out, because you must be able to verify/debug it. Trivia: the SELECT-before-FROM clause ordering (vs. IBM's original FROM-first proposal) won out because a 1970s University of Arizona State user study preferred it — an arbitrary historical artifact now baked permanently into the language.

### 4. SQL's three sub-languages, and sets vs. bags (11:27–14:11)
SQL = **DML** (Data Manipulation Language: select/insert/update/delete), **DDL** (Data Definition Language: create table/index/view), **DCL** (Data Control Language: permissions/grants). Critically, although the relational *model* is set-based (Lecture 1's unions/intersections), **SQL itself operates on bags, not sets** — unordered collections that *allow duplicates* by default, because de-duplication costs extra work; use `DISTINCT` to force set semantics when you need them. Lists (ordered, duplicates allowed) are a third category SQL also supports via `ORDER BY`.

### 5. Aggregations (14:11–17:21)
Aggregation functions (COUNT, AVG, MIN, MAX, SUM, and vendor extras like standard deviation/geometric mean) collapse multiple tuples' values into one scalar, and can appear (mostly) only in the projection/SELECT list. `COUNT(*)`, `COUNT(1)`, `COUNT(login)` are all equivalent for counting matched rows — the argument is irrelevant to COUNT's semantics; it just counts. A classic trap: mixing a non-aggregated column (e.g., `course_id`) with an aggregate (`AVG(gpa)`) in the same SELECT with no GROUP BY is **invalid** in most systems (throws an error) — though SQLite and older MySQL silently allowed it, returning an arbitrary value for the unaggregated column. The fix is GROUP BY.

### 6. Grouping data: GROUP BY and grouping sets (17:21–20:42)
`GROUP BY course_id` partitions/clusters the data during the scan so the aggregate is computed per-group rather than globally; the engine may implement this via hashing or by sorting first (execution details deferred to later in the semester). Beyond simple GROUP BY, SQL supports **grouping sets** (plus the related ROLLUP and CUBE, mentioned but not covered in depth): a single query specifies multiple GROUP BY combinations at once (e.g., group by course+grade, group by course alone, and an overall total), and the engine computes all of them in one scan rather than requiring a UNION of several separate queries. Missing group columns in a given grouping-set row surface as NULL. The recurring design principle underneath all of this: **minimize round trips between application and database** by expressing more intent in a single declarative query.

### 7. Filtering groups: HAVING (20:42–24:10)
You cannot filter on an aggregate's result inside `WHERE`, because at WHERE-evaluation time (conceptually, during the scan) the aggregate hasn't been computed yet. `HAVING` exists specifically to filter *after* aggregation. A portability wrinkle: some systems (e.g., Postgres, per a student exchange) refuse to let HAVING reference a SELECT-list alias (like `AS avg_gpa`) and require you to repeat the full aggregate expression in the HAVING clause, because SQL execution order is technically FROM → WHERE → GROUP BY → HAVING → SELECT, so the alias doesn't exist yet when HAVING runs.

### 8. String data types and the first live cross-system divergence demo (24:10–29:31)
Standard SQL strings are **case-sensitive** and single-quoted. Demoed live across Postgres, MySQL, SQLite, and DuckDB: MySQL is uniquely **case-insensitive** for string comparisons by default and accepts both single and double quotes for string literals; Postgres treats double quotes as **identifier escaping** (for column/table names with spaces or forced case), not string literals, and SQLite/DuckDB follow that identifier convention too. A related live demo: Postgres silently lowercases unquoted table/column names, so `CREATE TABLE XXX` is queryable as `xxx`, but `"XXX"` (quoted) preserves case — a case-sensitivity trap several students were visibly unaware of.

### 9. Pattern matching, regex, and concatenation divergence (29:31–33:18)
Standard `LIKE`/`ILIKE` wildcards: `%` matches any substring (including empty), `_` matches exactly one character — deliberately different from familiar regex syntax. For full regex, the SQL standard specifies `SIMILAR TO` (supported by Postgres, DuckDB) but many systems instead implement their own non-standard regex operators. String concatenation diverges hard: SQL standard uses `||`, SQL Server uses `+`, and recent MySQL requires an explicit `CONCAT()` function (no operator support at all) — "painful... but not the end of the world."

### 10. Dates and times: the lecture's running cross-vendor gauntlet (33:18–45:51)
Pavlo calls this "my favorite demo to game every year": computing the number of days between two hardcoded dates (Aug 27 → Jan 1, 2025; correct answer 238) live across seven systems, and every single one behaves differently:
- **MySQL**: `NOW()` works; lacks `CURRENT_TIMESTAMP` as a *keyword* (has it as a function). Naive date subtraction via string-cast-to-int yields **726** — a nonsense value, because MySQL casts the date as an unsigned integer by concatenating year+month+day digits rather than computing a true calendar difference. The correct tool is `DATEDIFF()`.
- **SQLite**: no `NOW()` function at all, but has the `CURRENT_TIMESTAMP` keyword; lacks `DATEDIFF`; naive Postgres-style subtraction returns **0**. The working fix: convert both dates to **Julian day numbers** (days since 4713 BC) or to Unix epoch seconds and divide out, both requiring explicit integer casts.
- **Postgres**: has `CURRENT_TIMESTAMP` keyword but not as function-call syntax, no `DATEDIFF`; the idiomatic fix is casting strings to dates with `CAST(x AS date)` or Postgres's own shorthand `'2025-01-01'::date`, then subtracting dates directly — which *does* give the correct answer (238) via plain subtraction.
- **DuckDB** and **Firebolt**: both literally copy Postgres's grammar, so the Postgres-style date-cast-and-subtract idiom works identically and correctly on both.
- **ClickHouse**: has `now()` (lowercase-only — case-sensitive, `NOW()` fails) and a `today()` function (also lowercase-only); the Postgres-style subtraction works and gives the right answer.
- **SQL Server**: requires appending `GO` after every statement (a T-SQL client quirk from the 1980s); has `GETDATE()` (no other system in the demo has this specific name) and a working `DATEDIFF()` that correctly returns 238.
The meta-lesson, stated explicitly: "a really simple thing like let's calculate dates and things go wrong" — date/time handling is the single worst area of cross-vendor SQL portability covered in the lecture.

### 11. Query result control: ORDER BY, LIMIT, SELECT INTO (45:51–47:22)
Since the relational model (and SQL) is fundamentally unordered, `ORDER BY` is required any time row order matters. `LIMIT`/`OFFSET`/`FETCH` restrict and paginate result size (with tie-breaking behavior being implementation-defined); `LIMIT` itself is **not** part of the SQL standard despite being supported by DuckDB and Postgres — MySQL also supports `LIMIT`, while SQL Server instead uses its own `TOP n` syntax at the front of the SELECT list. `SELECT ... INTO new_table` lets a query's output become a new (optionally temporary, in Postgres) table for further querying without an application round trip — again, the "put everything in one request" principle.

### 12. Nested / subqueries (47:22–55:26)
A SELECT can nest another SELECT ("inner"/"nested" query) almost anywhere — WHERE, the projection list, FROM, and even (inadvisably) GROUP BY/HAVING in some systems. Naively executed, a nested query inside WHERE looks like a double for-loop (re-running the inner query once per outer row) — early MySQL actually did this, and it's provably wasteful since the inner result often doesn't change per outer row. The standard optimization target is **rewriting a correlated/nested subquery into a join**, which engines can execute far more efficiently — but not every system manages this (Postgres is called out as "actually very bad at it" for some subquery shapes). Pavlo name-drops **Umbra**, a German research database (commercialized as **CedarDB**) built by Thomas Neumann's group, as the state of the art for automatically rewriting nearly any nested query into efficient execution; DuckDB implements an earlier version of the same unnesting technique because it drew directly on Umbra's published papers. Worked examples covered live: finding students enrolled in course 445 via `WHERE sid IN (subquery)` (set-membership semantics: `IN` ≈ `= ANY`, with `ALL`/`ANY`/`SOME` variants available); finding the student with the highest ID among enrolled students via a `MAX()` subquery; and finding courses with zero enrolled students via a **correlated subquery** (the inner query references the outer query's current row) — correlated subqueries are harder to rewrite as joins, and only some systems (SQL Server, DuckDB, CedarDB/Umbra) handle this well.

### 13. Lateral joins (55:26–58:50)
A lateral join lets a query reference a *sibling* query at the same nesting level (not just an ancestor), which breaks the usual "declarative, order-independent" SQL mental model — with LATERAL you must think about execution order, because later lateral subqueries can reference the output of earlier ones (conceptually like nested for-loops, or forward references between locally-scoped Python expressions, as Pavlo illustrates with a toy example). Demonstrated building a per-course report (enrollment count, then average GPA computed in a second lateral subquery referencing the same course) that runs correctly and identically across DuckDB, MySQL, Postgres, and Firebolt. Microsoft's T-SQL implements the same semantics under a *different* name, `CROSS APPLY`, apparently because Microsoft's team was unaware the standard `LATERAL` keyword already existed — another example of vendor-specific terminology drift for an identical concept.

### 14. Common Table Expressions / CTEs (58:50–1:01:45)
CTEs (the `WITH name AS (...) SELECT ...` form) let you name and materialize a temporary, in-query result set once (column types inferred automatically) and then reference it, possibly multiple times, in the main query — functioning like an inline, disposable view or a macro. This is presented as strictly nicer syntax than deeply nested subqueries for the same logic, because CTEs are declared up front and then referenced, rather than embedded inline, keeping large queries more readable. Re-solving the earlier "highest-ID enrolled student" problem via a CTE-plus-join is shown as equivalent to the nested-query version but cleaner. A student asks whether CTEs can be parameterized; Pavlo says no within plain SQL, though procedural languages (stored procedures, PL/SQL) can be mechanically compiled down into CTE-like structures — out of scope for the course.

### 15. Window functions (1:01:45–1:04:32)
Window functions solve a gap aggregation can't: producing **one output row per input row** while still computing something aggregate-like across a defined "window" of rows (e.g., a moving average over time-series/stock data) — unlike GROUP BY, which collapses many rows into one. Syntax: a function (either a normal aggregate like AVG/MIN/MAX/COUNT, or a window-specific function like `ROW_NUMBER()` or `RANK()`) followed by an `OVER (...)` clause. `PARTITION BY` inside `OVER` behaves like GROUP BY for windowing purposes (restarting `ROW_NUMBER()` at 1 for each partition); `ORDER BY` inside `OVER` additionally defines a sort order within each partition for ranking/ordering-sensitive computations.

### 16. Wrap-up and homework (1:04:32–1:05:38)
Pavlo cites an annual student survey ranking SQL #1, Python #2, Java #3 among "languages you most need to know" — framing this lecture plus Homework 1 (DuckDB-based data analysis, auto-graded via Gradescope) as the foundation for that. Explicit endorsement of using an LLM to help write SQL for the homework, paired with an explicit warning that you still must understand the generated SQL yourself, because exams will test it directly.

### 17. dbt Database Talk — Drew Banin, dbt Labs (1:05:38–1:16:51)
Guest speaker **Drew Banin**, co-founder of dbt Labs, delivers a compressed version of dbt's internal new-hire onboarding talk. Framing: dbt is explicitly **not** a database or data warehouse — it's a transformation/orchestration layer that runs SQL *against* a data warehouse (Snowflake, BigQuery, Redshift, Databricks are named as its biggest integration targets) on the customer's behalf.

**The problem dbt solves**: a typical modern data org extracts/loads (EL) data from many sources (transactional Postgres/MySQL, ad platforms, payments, finance, telemetry, support) into a central warehouse, producing hundreds or thousands of raw tables, often duplicated or stale, loaded by different teams. Downstream consumers (BI dashboards, data science notebooks, ML/AI pipelines, operational automations like cart-abandonment emails) then query this mess directly. The resulting failure modes, named explicitly by Banin: no data lineage (you can't trace what feeds a given dashboard), no documentation, no deployment process (people edit production directly), no QA, and **duplicated business logic** — the same definition of "customer" recomputed differently across many dashboards, causing silent inconsistencies.

**dbt's model**: draw a conceptual line through the warehouse — raw/loaded data on one side, and a set of version-controlled SQL "models" (dbt's term for each transformation step) on the other, connected by a DAG of transformations. Each model is fundamentally **a SELECT statement** that dbt wraps in a `CREATE TABLE AS SELECT` (or view) to materialize it in the warehouse. dbt's templating language, **Jinja**, layers on top of plain SQL to let you: declare dependency edges between models (`{{ ref('source_table') }}`-style references, shown as `stage_github_stars` depending on a raw `github_stargazers` source), write for-loops over tables, and union tables with divergent schemas. The worked example: a staging model `stg_github_stars` that selects from a raw source, renames columns, filters invalid/soft-deleted rows, and uses a window function to de-duplicate by most-recent timestamp — i.e., dbt models are just regular SQL (including the window-function technique covered earlier in the same lecture) plus Jinja templating and dependency declarations.

**Resulting capabilities**: the dependency graph (DAG) is visualized so lineage is traceable end-to-end from raw sources through intermediate transformation tables to final "dimensional model" tables (e.g., `dim_stripe_customers`) exposed to BI/analysts — who get one clean, business-vocabulary table instead of having to join 40 raw source tables themselves. dbt supports **tests** (assertions like "invoice_id must be unique and non-null") that catch data-quality violations before they reach a dashboard ("find out that your [data is] broken before the CEO hears about it"), plus auto-generated documentation. Business logic lives in source-controlled SQL files, enabling an actual CI/review process instead of editing production directly.

**Q&A**: Banin confirms dbt has no execution engine of its own — all heavy computation is pushed down to the customer's warehouse (Snowflake/BigQuery/Redshift/Databricks), and a large share of all queries run on those warehouses originate from dbt. A student's "is this a lineage/data-catalog tool" question is answered: lineage visualization is a side benefit, but dbt's *primary* job is actually building/materializing those tables in dependency order.

Pavlo's closing framing for students with no real data-pipeline experience yet: everyone eventually ends up with "a bunch of Python scripts" gluing together ad hoc transformations, which becomes unmaintainable — dbt is the industry's answer to exactly that failure mode, which is why it's worth knowing about even before you've felt the pain yourself.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| SQL-92 conformance | The practical minimum bar for "a system supports SQL": basic DML/DDL/transactions | Baseline referenced throughout the semester |
| Bag semantics | SQL's default: unordered collection, duplicates allowed (vs. the relational model's sets) | Query execution/dedup lectures |
| GROUP BY / grouping sets | Partition rows before aggregating; grouping sets compute multiple GROUP BYs in one scan | Query optimization, OLAP lectures |
| HAVING | Filters rows *after* aggregation, since WHERE runs before aggregates exist | Query processing order lectures |
| Nested/correlated subquery | A SELECT embedded in another query; correlated ones reference the outer row | Query optimization (subquery unnesting), Lecture on query execution |
| Subquery-to-join rewrite | Optimizer technique converting (correlated) subqueries into joins for speed | Query optimization lecture |
| LATERAL / CROSS APPLY | A join letting one subquery reference a sibling subquery's output at the same level | Query execution |
| CTE (WITH clause) | Named, inline, disposable intermediate result, referenceable like a temp view | Query optimization, and dbt's "model" abstraction |
| Window function (OVER, PARTITION BY) | Per-row aggregate-like computation without collapsing rows, unlike GROUP BY | Analytics/OLAP-focused lectures |
| Umbra / CedarDB | Research system (TUM) that generalizes subquery unnesting/decorrelation | Query optimization lecture, guest-lecture material |
| dbt model | A version-controlled SQL SELECT, materialized as a table/view, with Jinja-declared dependencies | Not covered again directly in 15-445, but foundational for data-engineering context |

## Explain it simply (the Feynman test)
Imagine SQL as a shared recipe-naming convention that every restaurant chain agreed to follow 50 years ago — "if you want to serve pasta, call the dish on the menu `SELECT * FROM pasta`." But every chain's kitchen actually cooks it slightly differently: one chain's "al dente" means something different from another's, one restaurant lets you order in lowercase, another doesn't, and if you ask "how many days since New Year's," one kitchen hands you a correct answer and another hands you a nonsense number because their calculator mashes digits together instead of actually subtracting dates. That's the vendor-divergence demo: the "recipe name" (the SQL standard) is shared, but the "kitchen" (the actual database engine) always improvises.

**GROUP BY and grouping sets, simply**: imagine sorting a huge pile of laundry. GROUP BY is like separating the pile into labeled baskets (one per color) before you count socks in each basket. Grouping sets is being asked to also simultaneously produce "total socks per color," "total socks per size," AND "total socks overall" — and instead of sorting the pile three separate times, a clever assistant sorts it *once* and hands you all three tallies at the end.

**CTEs vs. nested queries, simply**: a nested query is like writing a recipe where a sub-recipe ("first make the sauce: mix X, Y, Z") is crammed in parentheses in the middle of the main recipe's ingredient list — technically readable, but cluttered. A CTE is writing "Step 0: make the sauce (see below)" at the top, then referring back to "the sauce" by name later — same result, much easier to read.

**dbt, simply**: imagine a company's data warehouse is a giant shared kitchen pantry where everyone — marketing, finance, support — dumps raw ingredients (unprocessed data) with no labels and no recipe book. Everyone who wants dinner (a report) has to personally rummage through the pantry and invent their own recipe from scratch, and three different cooks end up disagreeing about what a "finished meal" (e.g., "an active customer") even means. dbt is the shared, version-controlled recipe book: write the recipe for "customer" once in SQL, dbt cooks it and puts the finished dish on a labeled shelf, and everyone downstream just grabs the same dish instead of re-cooking it their own slightly-wrong way.

## First-principles breakdown

**Claim examined**: "SQL is a standard, so a query should behave identically on any SQL database."

1. **Plain restatement**: because SQL has an ANSI/ISO standard (SQL-92, SQL:2023, etc.), the same syntax should produce the same result everywhere a vendor claims "SQL support."
2. **Decomposition into ground truths**: (a) the SQL standard is a *specification document*, not executable code — nothing enforces it beyond vendors' voluntary compliance testing; (b) each vendor's engine predates, or was built independently of, large parts of later standard revisions, and changing existing behavior risks breaking every customer's existing application (backward-compatibility pressure dominates standards-compliance pressure); (c) the standard itself under-specifies many practical behaviors (e.g., it doesn't mandate a `DATEDIFF` function at all), leaving vendors to invent ad hoc, divergent solutions to the same real-world need.
3. **Empirical vs. narrative**: the lecture's own date-arithmetic demo is direct empirical evidence against the "SQL is portable" narrative — seven real, widely-used production systems (not toy/historical ones) give seven different answers or require seven different idioms for a one-line, unambiguous calendar computation. This isn't a rare edge case; it's one of the most basic operations an application would need. The MySQL creator's own (paraphrased) explanation — "because we just did it, it was the 90s" — is direct testimony that *not even the vendors* treat standards-conformance as their top design priority.
4. **Rebuilt plainly**: SQL functions as a shared *vocabulary and mental model* (select/project/join/aggregate), not a shared, swappable *implementation*. Treat each vendor's SQL dialect the way you'd treat a regional dialect of a shared language: mutually intelligible at the conceptual level, but with real, non-trivial differences in exact grammar that will break naive copy-paste between systems — especially in strings, dates, and non-standard extensions (LIMIT/TOP, concatenation operators, regex syntax).
5. **Boundary this reveals**: portability claims about SQL should always be scoped to a conformance *level* (e.g., "SQL-92 entry level DML is portable enough for basic CRUD") rather than treated as a blanket guarantee. The farther a feature is from that SQL-92 core (date functions, window-function edge cases, proprietary extensions like grouping sets or lateral-join spelling) the less you should assume portability without testing on the actual target system.

**Claim examined #2**: "CTEs and nested subqueries are interchangeable — pick whichever."

- **Ground truth**: the relational model, and SQL by extension, is declarative — you specify *what* result you want, and the engine decides *how* to compute it, in principle regardless of how you phrased the logically-equivalent query.
- **Chain**: in practice, the lecture shows this declarative ideal breaking down twice — once when `HAVING` can't see a `SELECT`-list alias because of real evaluation order (FROM→WHERE→GROUP BY→HAVING→SELECT), and again with `LATERAL`, which explicitly requires you to specify execution order because a later subquery depends on an earlier one's materialized output. CTEs sit closer to the "purely declarative, optimizer decides" end — the engine *may* compute the CTE once and reuse it, or may inline/rewrite it, and different engines (Postgres historically vs. DuckDB/CedarDB) differ sharply in how well they do this. Nested/correlated subqueries push the engine harder: some real systems (naive early MySQL) execute them as literal nested loops, a correctness-preserving but performance-catastrophic strategy, unless the optimizer is sophisticated enough (per the Umbra/CedarDB research cited) to rewrite them into joins.
- **Boundary**: "pick whichever is more readable" is reasonable advice *for correctness*, but not for *performance*, which is implementation-dependent and can vary by orders of magnitude across engines for logically identical queries — exactly the point Pavlo makes when he says Postgres is "actually very bad" at some subquery-to-join rewrites that other systems handle well.

## Visual representation

### SQL query logical evaluation order (why HAVING can't see a SELECT alias, why WHERE can't see an aggregate)
```mermaid
flowchart TD
    F[FROM / JOIN\nbuild the working row set] --> W[WHERE\nfilter individual rows]
    W --> G[GROUP BY\npartition rows into groups]
    G --> A[Aggregate functions computed\nper group]
    A --> H[HAVING\nfilter groups using aggregate results]
    H --> S[SELECT / projection\naliases created here]
    S --> O[ORDER BY]
    O --> L[LIMIT / OFFSET]

    style W fill:#333,color:#fff
    style H fill:#333,color:#fff
    style S fill:#333,color:#fff
```
This is why a non-aggregated, non-grouped column in SELECT is invalid, why WHERE cannot reference an aggregate, and why some engines reject a HAVING clause that references a SELECT alias: by the time SELECT's aliases exist, HAVING has already run.

### dbt's transformation pipeline (from Drew Banin's talk, ~1:08:56–1:13:19)
```mermaid
flowchart LR
    subgraph Sources["Data sources"]
        S1[Transactional DB\nPostgres/MySQL]
        S2[Ad platform data]
        S3[Payments / finance]
        S4[Telemetry / support]
    end

    Sources -->|Extract & Load, EL| RAW[(Raw tables\nwarehouse: Snowflake/BigQuery/Redshift)]

    RAW -->|dbt model: staging\nSELECT + rename + filter + dedupe| STG[Staging models\ne.g. stg_github_stars]
    STG -->|dbt model: intermediate\nbusiness logic in SQL + Jinja| INT[Intermediate models]
    INT -->|dbt model: mart| DIM[(Dimensional models\ne.g. dim_stripe_customers)]

    DIM --> BI[BI dashboards / notebooks]
    DIM --> ML[ML / AI pipelines]
    DIM --> OPS[Operational automations\ne.g. cart-abandonment email]

    DIM -.->|dbt tests: uniqueness,\nnot-null assertions| QA{Data quality\ngate}

    style RAW fill:#333,color:#fff
    style DIM fill:#333,color:#fff
```
Every arrow inside the warehouse is a SQL `SELECT` that dbt wraps in `CREATE TABLE/VIEW AS`; the only non-SQL layer is Jinja, used purely to declare dependency edges and add templating (loops, unions) around that SQL.

## Worked example
Built `Examples/Lecture2-modern-sql-tour.sql`: a runnable DuckDB script (matching the lecture's university database: `student`, `course`, `enrolled`) that walks through, in order, every major construct from the lecture — aggregation, GROUP BY, grouping sets, HAVING, a plain nested subquery, a correlated subquery, a lateral join, a CTE, and a window function with `PARTITION BY`/`ORDER BY` — each annotated with a comment naming which section of the lecture it demonstrates. DuckDB was chosen because it's both the system used for Homework 1 and the system that (per the lecture) most closely mirrors Postgres's grammar, so these queries are a reasonable first approximation of Postgres behavior too.

## Real-world implementation guide
This lecture is directly actionable — it's exactly the toolkit used daily in backend/data engineering work.
1. Before writing a multi-round-trip pipeline (query → pull into app code → compute → query again), ask whether a single query using grouping sets, a CTE, or a window function could express the same logic — per Pavlo's repeated "minimize round trips" principle, pushing computation into one query is usually both faster and more maintainable.
2. When porting SQL between systems (e.g., Oracle to Postgres, or adding DuckDB test fixtures for an app that runs on Snowflake), budget explicit time for date/time functions, LIMIT/TOP syntax, string concatenation, and regex — this lecture's demo shows these are the highest-friction portability points, not join syntax or basic DML.
3. If your org has more than one person writing ad hoc SQL against a shared warehouse, treat Drew Banin's "giant mess" description as a diagnostic checklist for your own data stack, not just an abstract warning.

Checklist for this week:
- [ ] Run the worked example (`Examples/Lecture2-modern-sql-tour.sql`) in DuckDB and confirm you can explain, in your own words, why the HAVING clause example needs the aggregate repeated (or doesn't, depending on your DuckDB version) rather than referencing the SELECT alias.
- [ ] Pick one query you've written at work in the last year that used a correlated subquery or multiple round trips to the database, and rewrite it using a CTE or window function.
- [ ] If you've never used dbt, skim dbt Labs' own "what is dbt" docs (https://docs.getdbt.com/docs/introduction) and map Drew Banin's whiteboard diagram onto it.

## What the source doesn't tell you — community perspective
- **dbt itself is now facing real competition on the exact pain points Banin glossed over.** dbt treats SQL models largely as templated strings, so many errors only surface at runtime; **SQLMesh** (built on the `SQLGlot` SQL parser) offers compile-time validation, column-level lineage, and lighter-weight dev environments that don't require full rebuilds — a direct response to slow CI and untrusted incremental models in dbt-based pipelines. ([SQLMesh vs dbt comparison, Hikmah Technologies](https://hikmahtechnologies.com/blog/sqlmesh-vs-dbt/)). Notably, dbt Labs' owner Fivetran acquired Tobiko Data (SQLMesh's maker) in 2025, so the two "competing" tools now share a parent company — a wrinkle not mentioned in the lecture's upbeat framing of dbt's dominance. dbt's countermove, a Rust-based parser called "dbt Fusion" with static analysis and column-level lineage, is reportedly narrowing this gap.
- **"No system fully conforms to the SQL standard" is not just Pavlo's opinion — it's documented by the vendors themselves.** PostgreSQL's own manual states plainly that no database fully conforms to the SQL standard, and that historically most "standard-conforming" products only reached the weakest ("Entry") of SQL-92's three conformance tiers ([PostgreSQL docs, Appendix D: SQL Conformance](https://www.postgresql.org/docs/current/features.html)). A long-running community discussion on this adds the economic argument implicit in the lecture's MySQL anecdote: most major vendors' engines predate the relevant standard revisions, and full conformance would mean breaking backward compatibility for existing customers — a cost most vendors simply won't pay ([Stack Overflow: "Why does no database fully support ANSI/ISO SQL standards?"](https://stackoverflow.com/questions/784900/why-does-no-database-fully-support-ansi-or-iso-sql-standards)).
- **Umbra's successor, CedarDB, backs up Pavlo's "it can rewrite basically any nested query" claim with concrete numbers.** CedarDB (the 2024 commercial spinout of the TU Munich Umbra research project, led by Thomas Neumann) performs full subquery decorrelation and adaptive runtime re-optimization; a widely cited investor writeup reports a deeply nested query taking over 26 minutes on Postgres 16 completing in 1.3 seconds under CedarDB's optimizer ([Amplify Partners: "The Fastest Database You've Never Heard Of"](https://amplifypartners.com/blog-posts/the-fastest-database-youve-never-heard-of); [CedarDB technology docs](https://cedardb.com/docs/technology/)) — a striking, concrete illustration of why Pavlo singles this research group out by name.

## Deeper commentary — how this applies to your setup specifically
Coming from a Java/Spring/Oracle/MongoDB background, several pieces of this lecture map directly onto friction you've likely already hit without naming it this way. Oracle's PL/SQL procedural layer is exactly the kind of "procedural code compiled down to something CTE-like" that Pavlo gestures at when a student asks about parameterizing CTEs — Oracle already solved that problem decades ago with stored procedures, at the cost of vendor lock-in. The MongoDB side of your background is the mirror image of this entire lecture: MongoDB's aggregation pipeline is essentially a non-SQL, JSON-native answer to the same GROUP BY/aggregation/window-function needs covered here, which is useful context for *why* SQL absorbed JSON support into the standard rather than losing ground to document stores entirely. Most directly actionable: if your organization runs Spring Batch or hand-rolled ETL jobs moving data into a warehouse or reporting database, the "giant mess" Drew Banin describes (duplicated business logic, no lineage, no tests, edits made directly in production) is very plausibly already present in your own pipelines in miniature — even a lightweight adoption of dbt-style practices (version-controlled transformation SQL, a few uniqueness/not-null assertions, a visualized dependency graph) could be introduced into an existing Spring-based data pipeline without replacing the pipeline itself, as a first step toward the lineage/QA guarantees this talk describes.

## In your own words


## Practical / actionable takeaways
- [ ] Memorize the logical SQL evaluation order (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT) — it resolves nearly every "why can't I reference this alias/aggregate here" confusion encountered in this lecture.
- [ ] Before your next cross-database migration or multi-system project, write a short "date/time, string, and LIMIT syntax" cheat-sheet for the specific two systems involved, based on this lecture's cross-vendor demo as a template.
- [ ] Try rewriting at least one correlated subquery you've written previously as a CTE or a join, and compare the query plans (`EXPLAIN`) if your database exposes one.
- [ ] If you work with any ELT pipeline today, write down which of Drew Banin's five named failure modes (no lineage, no docs, no deploy process, no QA, duplicated business logic) your current setup actually has.

## Questions / things to decide
- Whether to build a toy dbt project against DuckDB (dbt supports a DuckDB adapter) as a hands-on follow-up to this lecture's talk, even though 15-445 itself never revisits dbt directly.
- Whether your own vault should track a running "cross-vendor SQL gotchas" note that grows every time a future lecture's live demos surface another vendor-specific divergence (dates were today's; something else will surface later).

## Practice
- Exercises: [[Lecture 2 - Exercises]] · Answers: [[Lecture 2 - Exercises - Answers]]
- Quiz: [[Lecture 2 - Quiz]] · Answers: [[Lecture 2 - Quiz - Answers]]
- First-principles assignments: [[Lecture 2 - First-Principles Assignments]] · Answers: [[Lecture 2 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture2`

## Sources
- [SQLMesh vs dbt: what it fixes, and what it costs — Hikmah Technologies](https://hikmahtechnologies.com/blog/sqlmesh-vs-dbt/)
- [PostgreSQL docs — Appendix D. SQL Conformance](https://www.postgresql.org/docs/current/features.html)
- [Why does no database fully support ANSI/ISO SQL standards? — Stack Overflow](https://stackoverflow.com/questions/784900/why-does-no-database-fully-support-ansi-or-iso-sql-standards)
- [The Technology behind CedarDB](https://cedardb.com/docs/technology/)
- [The Fastest Database You've Never Heard Of — Amplify Partners](https://amplifypartners.com/blog-posts/the-fastest-database-youve-never-heard-of)
- [CMU 15-445/645 course site](https://15445.courses.cs.cmu.edu/fall2025/)
- [dbt (data build tool)](https://www.getdbt.com/)

## Footnotes
[^1]: Transcript timestamp ~2:09–5:52 for the full history of SQUARE → SEQUEL → SQL and IBM's System R / DB2 lineage.
[^2]: Transcript timestamp ~33:18–45:51 for the complete cross-vendor date-arithmetic demo (MySQL's 726-day bug, SQLite's Julian-day workaround, SQL Server's `GETDATE()`/`GO` quirks).
[^3]: Transcript timestamp ~49:48–50:49 for the Umbra/CedarDB subquery-rewriting discussion.
[^4]: Transcript timestamp ~1:06:19–1:16:46 for the complete Drew Banin / dbt Labs guest talk and Q&A.

## Claude's pick — what I'd flag as most important
- The live, repeated "SQL standard says X, every vendor does something else" demo (strings, concatenation, and especially dates) is the single most practically useful part of this lecture — it's a direct warning against assuming SQL portability in real cross-database work.
- The logical evaluation order (FROM→WHERE→GROUP BY→HAVING→SELECT→ORDER BY→LIMIT) quietly explains four separate "gotchas" raised in this lecture (HAVING/alias, WHERE/aggregate, etc.) and is worth memorizing as a single mental model rather than four separate rules.
- Drew Banin's five named failure modes of SQL-sprawl (no lineage, no docs, no deploy process, no QA, duplicated business logic) are a genuinely reusable diagnostic checklist for evaluating *any* data pipeline, dbt or not.

## Related
- Previous: [[Lecture 1 - Relational Model and Algebra]]
- Next: [[Lecture 3 - Database Storage Files Pages Tuples]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
