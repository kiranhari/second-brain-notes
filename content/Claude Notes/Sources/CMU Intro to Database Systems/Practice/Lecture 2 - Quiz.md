---
title: "Lecture 2 - Quiz"
tags: [quiz, cmu-db, lecture2]
---

# Lecture 2 — Quiz

Covers [[Lecture 2 - Modern SQL]]. Answers: [[Lecture 2 - Quiz - Answers]].

## Medium

**M1.** What relational query language did the original IBM team build before SQL, which saw essentially no real-world adoption?
A. Quel
B. SQUARE
C. Datalog
D. QUEL-2

**M2.** SQL operates by default on which kind of collection?
A. Sets (no duplicates, unordered)
B. Bags (duplicates allowed, unordered)
C. Lists (duplicates allowed, ordered)
D. Multisets with enforced ordering

**M3.** Which SQL sub-language category does `CREATE TABLE` belong to?
A. DML
B. DCL
C. DDL
D. TCL

**M4.** What is the purpose of the `HAVING` clause?
A. Filtering individual rows before any grouping occurs
B. Filtering groups after aggregation has been computed
C. Sorting final query output
D. Limiting the number of returned rows

**M5.** In the lecture's live demo, which system was shown to be case-*insensitive* for string literal comparisons by default?
A. PostgreSQL
B. SQLite
C. MySQL
D. DuckDB

**M6.** What does the `%` wildcard mean in a standard SQL `LIKE` pattern?
A. Exactly one arbitrary character
B. Any substring, including the empty string
C. A literal percent sign
D. Start-of-string anchor

## Hard

**H1.** In the lecture's cross-vendor date-arithmetic demo, why did naive date subtraction in MySQL return 726 instead of the correct 238?
A. MySQL rounds all date differences to the nearest week
B. MySQL cast the dates to an unsigned integer by concatenating year/month/day digits rather than computing a true calendar delta
C. MySQL used a different calendar epoch than Postgres
D. MySQL doesn't support subtraction on date types at all and returned an error code

**H2.** What distinguishes a lateral join from an ordinary subquery join?
A. A lateral join can reference columns produced by a sibling subquery at the same nesting level, breaking strict declarative order-independence
B. A lateral join can only be used inside a `WHERE` clause
C. A lateral join always returns exactly one row
D. A lateral join is only supported by SQL Server, under the name `CROSS APPLY`

**H3.** Why are correlated subqueries generally harder for a query optimizer to rewrite into joins than non-correlated ones?
A. Correlated subqueries cannot return more than one column
B. The inner query's result depends on the current row of the outer query, so it can't simply be computed once and reused
C. Correlated subqueries are not valid in the SQL standard
D. They require a `GROUP BY` clause by definition

**H4.** What was Thomas Neumann's Umbra/CedarDB research group specifically credited with in the lecture?
A. Inventing the original SQL standard
B. Building the first commercial column-store database
C. Generalized, automatic rewriting/unnesting of nearly any nested or correlated subquery for efficient execution
D. Creating the `LATERAL` keyword

**H5.** According to Drew Banin's talk, what is dbt's own execution engine?
A. A custom Rust-based columnar engine
B. DuckDB, embedded directly into the dbt CLI
C. dbt has no execution engine of its own — it pushes all computation down to the customer's warehouse (Snowflake, BigQuery, Redshift, etc.)
D. A distributed Spark cluster managed by dbt Labs

**H6.** Why does `SELECT CURRENT_DATE - DATE '2025-01-01' ... ` work correctly, unmodified, on both Postgres and DuckDB?
A. Both systems round all date subtraction to zero by default
B. DuckDB deliberately copies Postgres's SQL grammar, including its date-casting and subtraction semantics
C. Both are owned by the same parent company
D. Neither system actually supports date subtraction; the query silently no-ops

## Very Hard

**V1.** A student claims: "Since SQL is declarative, I should never need to think about the order in which parts of my query execute." Which lecture example most directly contradicts this claim?
A. The `GROUP BY` clause
B. The `LATERAL` join, where a later subquery can depend on an earlier sibling subquery's materialized output
C. The `DISTINCT` keyword
D. The `ORDER BY` clause

**V2.** Why does `HAVING AVG(gpa) > 3.0` work portably across more systems than `HAVING avg_gpa > 3.0` (where `avg_gpa` is a `SELECT`-list alias for the same aggregate)?
A. `HAVING` executes before `SELECT`'s aliases are created in the standard logical evaluation order, so some systems can't resolve the alias yet
B. Aliases are reserved words in some dialects
C. `AVG` cannot be aliased at all in any SQL dialect
D. `HAVING` only accepts literal numeric comparisons, never aggregate expressions

**V3.** The lecture states no real database fully implements the SQL-92 standard as written. Which of the following is the best-supported explanation given in the lecture and corroborated by outside sources?
A. The standard document was lost and vendors are guessing at its contents
B. Vendors' engines often predate or were built independently of later standard revisions, and full conformance would require breaking backward compatibility for existing customers
C. SQL-92 was intentionally left unimplementable to force vendor lock-in
D. Only graph databases are expected to conform to SQL-92

**V4.** Why does dbt's reliance on Jinja templating (rather than pure SQL) create a tradeoff that motivates tools like SQLMesh?
A. Jinja-templated SQL cannot be version-controlled
B. Because dbt largely treats models as templated strings, many errors surface only at runtime rather than compile time, unlike SQLMesh's SQLGlot-based static parsing/validation
C. Jinja is incompatible with all data warehouses except Snowflake
D. dbt does not allow SQL at all, only Jinja

**V5.** Why does a correlated subquery used to find "courses with zero enrolled students" (via `NOT EXISTS`) resist being rewritten into a simple inner join, unlike the non-correlated "students enrolled in course 445" example?
A. It requires computing an aggregate like `MAX()`
B. The absence of any matching inner row (not the presence of a specific value) is what must be detected, which a simple join would need to simulate via an outer join plus a null-check rather than a direct equality match
C. `NOT EXISTS` is not valid SQL syntax
D. Correlated subqueries can only appear in the `SELECT` clause

## Practice
- Exercises: [[Lecture 2 - Exercises]]
- First-principles assignments: [[Lecture 2 - First-Principles Assignments]]
- Back to lecture note: [[Lecture 2 - Modern SQL]]
