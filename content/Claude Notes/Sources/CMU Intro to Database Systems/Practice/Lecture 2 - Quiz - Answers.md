---
title: "Lecture 2 - Quiz - Answers"
tags: [quiz, cmu-db, lecture2, answers]
---

# Lecture 2 — Quiz — Answers

Answers to [[Lecture 2 - Quiz]].

## Medium
- M1: **B** — SQUARE, the pre-SEQUEL/SQL language, had esoteric vertical syntax and no keyboard support, so it was discarded.
- M2: **B** — Bags: unordered, duplicates allowed by default; `DISTINCT` forces set semantics.
- M3: **C** — DDL (Data Definition Language) covers CREATE TABLE/INDEX/VIEW.
- M4: **B** — HAVING filters groups after aggregation; WHERE filters rows before grouping/aggregation.
- M5: **C** — MySQL is case-insensitive for string comparison by default, unlike Postgres, SQLite, DuckDB in the demo.
- M6: **B** — `%` matches any substring including empty string; `_` matches exactly one character.

## Hard
- H1: **B** — MySQL's naive cast mashed year+month+day digits together as an integer rather than computing a true calendar difference, producing the nonsense value 726.
- H2: **A** — LATERAL lets a subquery reference a sibling subquery's output at the same nesting level, requiring explicit execution-order awareness.
- H3: **B** — A correlated subquery's result depends on the current outer row, so it can't be computed once and cached/reused the way a non-correlated subquery can.
- H4: **C** — Umbra/CedarDB (Thomas Neumann's group) is credited with generalized automatic subquery unnesting/decorrelation.
- H5: **C** — dbt has no execution engine; it pushes all SQL execution down to the customer's warehouse (Snowflake, BigQuery, Redshift, Databricks, etc.).
- H6: **B** — DuckDB deliberately copies Postgres's grammar, including date casting (`::date`) and subtraction semantics.

## Very Hard
- V1: **B** — LATERAL explicitly requires execution-order awareness, directly contradicting pure order-independence.
- V2: **A** — By standard logical evaluation order, HAVING runs before SELECT's aliases exist, so some systems can't resolve an alias referenced in HAVING.
- V3: **B** — Backward-compatibility pressure and engines predating later standard revisions is the explanation given live (MySQL's creator: "we just did it, it was the 90s") and corroborated by PostgreSQL's own documentation and community discussion.
- V4: **B** — dbt's Jinja-templated SQL defers validation to runtime; SQLMesh's SQLGlot-based parsing catches errors (and computes lineage) at compile time.
- V5: **B** — Detecting the *absence* of any matching row requires an outer join plus a null-check (or an anti-join), not a direct inner-join equality match, which is why "zero enrolled students" queries resist naive join rewriting more than simple membership queries do.

## Practice
- Back to lecture note: [[Lecture 2 - Modern SQL]]
