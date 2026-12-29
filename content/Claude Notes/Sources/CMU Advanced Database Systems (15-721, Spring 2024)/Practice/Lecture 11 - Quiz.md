---
title: "Lecture 11 - Quiz"
tags: [quiz, database-systems, udf, course-notes]
---

# Lecture 11 — Quiz

Multiple choice, three difficulty tiers. No answers here — see [[Lecture 11 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what fundamentally distinguishes a "SQL function" from a UDF written in an external procedural language like PL/pgSQL?
A. SQL functions cannot take any input arguments at all
B. A SQL function's body is itself SQL, so the database can splice it into the calling query like a macro, keeping it transparent to the optimizer
C. SQL functions can only be invoked from inside a WHERE clause, never a SELECT list
D. SQL functions always execute faster than any external-language UDF regardless of content

**M2.** What does the lecture identify as the historical motivating case for introducing user-defined types and UDFs in early Ingres?
A. A need to support recursive queries that the SQL standard did not yet define
B. Banks needing to compute interest using the Julian calendar, which Ingres had no built-in date type for
C. A requirement to support binary large objects for image storage
D. A customer needing case-insensitive string comparison before SQL standardized COLLATE

**M3.** What does the lecture's cited Microsoft terminology "RBAR" stand for, and what does it describe?
A. "Relational Block Access Routine" — a method for reading data pages sequentially
B. "Row-By-Agonizing-Row" — invoking an opaque UDF once per row of the outer query, serially
C. "Recursive Bottom-up Aggregate Resolution" — a technique for evaluating nested aggregates
D. "Rewrite-Based Apply Rule" — the rule used to flatten lateral joins

**M4.** Per the lecture, why can't the query optimizer estimate the selectivity of a predicate like `WHERE value = my_udf(123)` when the UDF is written in an external language?
A. The optimizer has no statistics module at all for any predicate type
B. Selectivity estimation is only possible for equality predicates, never function calls
C. The optimizer cannot see inside the external-language function body, so it has no basis for estimating what fraction of rows the result will match
D. The UDF's return type is always unknown until runtime, regardless of language

**M5.** What specific category of UDF behavior does the lecture say no static optimization technique (inlining, batching, or otherwise) can address?
A. UDFs that only take integer input parameters
B. UDFs that call other UDFs internally
C. UDFs that build and execute a SQL query string dynamically constructed at runtime
D. UDFs that return a table instead of a scalar value

**M6.** What is the core idea behind Froid's approach to UDF optimization, per the lecture?
A. Running the UDF on a separate thread pool to parallelize its invocations
B. Converting the entire UDF into a relational algebra / SQL expression and embedding it into the calling query before cost-based optimization
C. Pre-computing and caching every possible UDF output in a lookup table
D. Adding a dedicated cost model specifically for estimating UDF execution time

**M7.** What role do lateral joins (APPLY/CROSS APPLY) play in Froid's inlining process?
A. They allow a FROM-clause subquery to reference columns from a sibling subquery at the same nesting level, preserving the UDF's original statement dependency order
B. They are used exclusively to eliminate NULL values from UDF output
C. They convert the UDF's loops into recursive CTEs
D. They replace the need for a query optimizer entirely once applied

## Hard

**H1.** In the lecture's TPC-H Query 12 example, the query's runtime goes from 0.8 seconds to 13 hours after adding a trivial UDF, then down to 900 milliseconds after Froid inlining. What does the 900ms figure (versus the original 0.8s) best illustrate?
A. Froid's inlining process is strictly a performance regression compared to not having the UDF at all
B. Froid gets the query back to nearly its original performance, but not identical, because the UDF (even inlined) still adds some real computation the original query didn't have
C. The 900ms number is actually slower than the 13-hour version once accounting for compilation overhead
D. Froid can only approximately match, never exceed, hand-written SQL performance under any circumstances

**H2.** Why does the lecture say dead-code elimination and constant folding apply to an inlined UDF "for free," without any Froid-specific implementation effort?
A. Froid includes its own separate constant-folding engine built specifically for UDFs
B. Once the UDF is expressed as ordinary relational algebra/SQL, the query optimizer's pre-existing optimizations (which already apply to ordinary SQL) apply to it automatically — Froid's contribution is only the translation, not new optimizer logic
C. SQL Server disables these optimizations for regular queries but enables them only for inlined UDFs
D. The UDF's compiled bytecode already contains the folded constants before inlining occurs

**H3.** What does the lecture's classroom discussion conclude about handling a UDF where an `ELSE` clause is replaced by a second, independent `IF` checking the opposite condition, under Froid's region-based model?
A. This case cannot be handled by Froid's region/lateral-join mechanism at all and requires a different technique entirely
B. It is still expressible by having one region's CASE expression conditionally reference a prior region's column as a fallback value, generalizing the same region-linking mechanism
C. SQL Server silently produces an incorrect result in this specific case
D. This case requires rewriting the UDF manually before Froid can process it

**H4.** According to the lecture, why could SQL Server's Froid-based inlining only successfully inline a small fraction of UDFs in the ProcBench comparison, despite Froid itself shipping as a real SQL Server feature?
A. ProcBench UDFs use a programming language SQL Server's UDF engine doesn't support
B. SQL Server's optimizer uses hand-written, rule-based decorrelation designed around 2001 that was never updated to handle the complex lateral-join-heavy queries full UDF inlining generates
C. SQL Server deliberately limits inlining to UDFs under a fixed line-of-code threshold
D. ProcBench UDFs all use dynamic SQL, which Froid never supports under any circumstance

**H5.** What specific capability did a CMU 15-721 student project contribute directly to DuckDB, enabling DuckDB's strong ProcBench results in the lecture's comparison table?
A. DuckDB's original vectorized execution engine
B. Support for flattening/decorrelating arbitrarily nested lateral joins, upstreamed as a real pull request into DuckDB
C. DuckDB's morsel-driven parallel scheduler
D. A brand-new UDF programming language replacing PL/pgSQL in DuckDB

**H6.** Per the lecture, what is the core mechanical difference between Froid-style inlining and the batching approach when it comes to handling a UDF's internal variable dependencies?
A. Inlining uses lateral joins to chain dependent regions together; batching instead stores all "variables" as columns in a shared state table and updates them via a sequence of UPDATE statements across many rows at once
B. Inlining and batching use the exact same lateral-join mechanism, differing only in how many UDFs they can process per query
C. Batching requires no temporary data structures, while inlining always requires a persistent catalog table
D. Inlining operates only on UDFs with no input parameters, while batching operates only on UDFs with input parameters

## Very Hard

**V1.** A UDF is invoked exactly once per query (no input parameter iterated by an outer query), per ProcBench's categorization. Based on the lecture's own framing of why inlining/batching help, what should you expect about the benefit of applying either technique to this UDF?
A. Both techniques should still provide an enormous speedup, since the UDF's internal logic is still optimized
B. Neither technique offers meaningful benefit here, since the entire value of inlining/batching comes from removing the per-row invocation overhead and/or enabling parallelism/decorrelation across many invocations — with only one invocation, there's nothing to batch across and little opacity cost to remove
C. Batching provides a benefit but inlining does not, because batching works on single invocations by design
D. Inlining provides a benefit but batching does not, because inlining is a purely syntactic transformation

**V2.** The lecture shows that calling a UDF directly in Postgres outperformed the German group's recursive-CTE inlined rewrite for one small live demo. Which explanation does the lecture itself offer for this result, and what does that explanation imply about when inlining would be expected to win instead?
A. The lecture claims inlining is simply a flawed technique that rarely works in practice, implying it should rarely be used on any engine
B. The lecture attributes it to Postgres's optimizer not being sophisticated enough to extract benefit from the exposed structure, implying inlining's payoff emerges once invoked over large tables where per-row RBAR costs would otherwise dominate — not from the technique itself being unsound
C. The lecture attributes it to a bug in the German group's specific demo code that has since been fixed, implying the result is not generalizable at all
D. The lecture attributes it to recursive CTEs being disabled by default in the Postgres version shown, implying any properly configured engine would show inlining winning immediately

**V3.** Suppose a database's query optimizer can fully decorrelate arbitrarily nested lateral joins (like DuckDB, per the lecture), but a specific UDF being inlined internally constructs and executes a dynamically-built SQL string based on runtime input. What does the lecture's own framework predict about this UDF's inlining eligibility?
A. It will inline successfully and benefit fully, since decorrelation support is the only requirement discussed in the lecture
B. It cannot be statically inlined regardless of decorrelation sophistication, because the actual query to execute is unknowable until the function runs — a structural limitation independent of optimizer capability
C. It will inline partially, handling the static parts and falling back to RBAR only for the dynamic SQL portion automatically
D. Batching would fail here too, for the identical structural reason as inlining, with no difference between the two techniques

**V4.** The lecture frames Froid's "no changes to the query optimizer" design choice as a key reason for its fast real-world shipping timeline. Reasoning from this design choice alone (not from anything stated about results), what tradeoff should you expect this choice to produce, relative to a hypothetical competing approach that *did* modify the optimizer's core decorrelation logic to handle UDF-inlining cases specially?
A. No tradeoff — a static pre-optimization rewrite with no optimizer changes should dominate any optimizer-modifying approach in every respect
B. Froid's approach minimizes regression risk and engineering cost by reusing the existing optimizer as-is, but is then structurally capped by that existing optimizer's own decorrelation sophistication — exactly the SQL Server ProcBench limitation the lecture describes — whereas a optimizer-modifying approach could in principle handle more cases but at higher engineering/regression risk
C. Modifying the optimizer's core logic would have been strictly faster to ship, since it avoids the translation step entirely
D. The two approaches are functionally identical because both eventually reach the same cost-based optimizer

**V5.** Based on the lecture's comparison of Froid (SQL Server), the SSA/ANF/recursive-CTE approach (German group), and batching (CMU), which of these three is described as the only one requiring external, standalone middleware rather than being built directly into the evaluated database engine's own optimizer/execution pipeline?
A. Froid, which runs as a client-side SQL preprocessor outside SQL Server entirely
B. The SSA/ANF/recursive-CTE approach, implemented and demonstrated by the German group as standalone middleware that generates SQL fed into an existing engine (e.g. Postgres) rather than being embedded in a specific commercial engine
C. CMU's batching approach, which the lecture describes as requiring a dedicated external service to manage the state table
D. All three are described as middleware external to any database engine
