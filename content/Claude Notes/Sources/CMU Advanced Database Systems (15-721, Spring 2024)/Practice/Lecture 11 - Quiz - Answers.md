---
title: "Lecture 11 - Quiz - Answers"
tags: [quiz, database-systems, udf, course-notes, answers]
---

# Lecture 11 — Quiz — Answers

Companion answers to [[Lecture 11 - Quiz]].

## Medium

**M1. B** — A SQL function's body is itself one or more SQL statements, so the database can treat invoking it as macro substitution — the optimizer sees ordinary SQL throughout. An external-language UDF's body is opaque procedural code the optimizer cannot inspect.
- A is wrong: SQL functions can take input arguments (the lecture's examples do).
- C is wrong: the lecture notes these calls can appear without a FROM clause, inside a FROM clause, or inside a WHERE clause.
- D is wrong: the lecture never claims SQL functions are always faster — the distinction is about optimizer transparency, not raw speed.

**M2. B** — Stonebraker's early Ingres faced banks computing interest on the Julian calendar, which Ingres had no built-in date type for; adding user-defined types/UDFs let developers extend the system without modifying the binary.
- A, C, D describe plausible-sounding but unmentioned scenarios — the lecture specifically names the Julian-vs-Gregorian calendar banking example.

**M3. B** — RBAR = "Row-By-Agonizing-Row," Microsoft's own term for invoking an opaque UDF once per outer-query row, serially.
- A, C, D are fabricated expansions/definitions not used in the lecture.

**M4. C** — The optimizer cannot see inside an external-language UDF's body, so it has no information to estimate what fraction of rows a predicate using that UDF will match.
- A is wrong: the lecture implies the optimizer has statistics/selectivity machinery for ordinary SQL — the problem is specific to opaque UDFs.
- B is wrong: selectivity estimation is a general optimizer capability, not limited to equality predicates.
- D is wrong: the issue is about computation visibility, not return-type inference.

**M5. C** — Dynamic SQL (a UDF that constructs and executes a SQL string at runtime) cannot be statically optimized by any technique, since the actual query isn't knowable until the function executes.
- A, B, D describe UDF properties the lecture does not flag as blocking optimization in this absolute way.

**M6. B** — Froid's core idea: convert the entire UDF into a relational algebra/SQL expression, embedded into the calling query before cost-based optimization, so the existing optimizer handles it like ordinary SQL.
- A, C, D describe techniques not attributed to Froid in the lecture.

**M7. A** — Lateral joins (APPLY/CROSS APPLY) let a FROM-clause subquery reference a sibling subquery's columns at the same nesting level — exactly the mechanism Froid uses to chain dependent UDF-derived regions in their original order.
- B, C, D are fabricated capabilities not attributed to lateral joins in the lecture.

## Hard

**H1. B** — 900ms is close to, but not identical to, the original 0.8s — the inlined form still does real added computation (the UDF's lookup logic) the bare original query didn't have, so near-but-not-exact-match is expected and is itself evidence the inlining worked correctly rather than simply removing the UDF's effect.
- A is wrong: 900ms is a massive *improvement* over 13 hours, not a regression relative to no-UDF.
- C is a nonsensical comparison the lecture doesn't make.
- D overstates a claim the lecture never makes about Froid's relationship to hand-written SQL in general.

**H2. B** — Once in relational form, pre-existing optimizer logic (already used for ordinary SQL) applies automatically; Froid's contribution is purely the translation step, not new optimizer functionality.
- A, C, D invent mechanisms not described in the lecture — the entire point of this section is that *no* new optimizer logic was needed.

**H3. B** — The class discussion concludes this case is still expressible by having a region's CASE expression conditionally fall back to referencing a prior region's output, generalizing rather than breaking the region/lateral-join mechanism.
- A, C, D contradict the lecture's worked-through resolution.

**H4. B** — SQL Server's hand-written, rule-based decorrelation logic (designed in 2001, predating Froid) was never updated to handle the complex, lateral-join-heavy "monstrosity queries" full UDF inlining generates — the inlining transformation itself works, but the optimizer downstream can't decorrelate the result.
- A, C, D are fabricated explanations not given in the lecture.

**H5. B** — CMU 15-721 students (Sam and others) implemented and upstreamed a real pull request into DuckDB adding support for flattening/decorrelating arbitrarily nested lateral joins.
- A, C, D describe other, unrelated DuckDB capabilities covered in different lectures (vectorized execution, morsel scheduling are from Lectures 6/8; not this contribution).

**H6. A** — Inlining chains dependent regions via lateral joins; batching instead stores variables as columns in a shared state table, updated via a sequence of UPDATE statements applied across many rows simultaneously.
- B, C, D misstate or invert the actual mechanics described in the lecture.

## Very Hard

**V1. B** — Both techniques derive their benefit from removing per-row invocation overhead and/or enabling decorrelation/parallelism across *many* invocations. A UDF invoked exactly once has no "many invocations" to batch across and minimal RBAR overhead to remove in the first place — matching the lecture's own ProcBench categorization, which explicitly separates no-input-parameter UDFs (invoked once, no benefit from either technique) from per-row-iterated UDFs (where both techniques help).
- A, C, D each claim an asymmetric or unconditional benefit the lecture's own categorization directly contradicts.

**V2. B** — The lecture attributes the result to Postgres's optimizer not being sophisticated enough to exploit the now-exposed relational structure, implying inlining's real payoff shows up once the UDF is invoked repeatedly over a large table (where RBAR cost dominates) — not that inlining is inherently flawed.
- A overstates the lecture's claim into a blanket condemnation it doesn't make.
- C and D invent unstated explanations (a bug, a disabled feature) not mentioned in-lecture.

**V3. B** — Dynamic SQL cannot be statically inlined under any circumstances, regardless of how good the engine's decorrelation support is — the problem is that the actual query is unknowable until runtime, a structural limitation orthogonal to optimizer sophistication (Section 3's explicitly "unsolvable" problem).
- A ignores the lecture's explicit statement that dynamic SQL defeats static techniques entirely.
- C invents a hybrid fallback mechanism the lecture never describes.
- D is partly plausible (batching was discussed as a *speculative* partial fix via storing the string as state-table data) but the lecture frames this as a stretch ("a little weird, but you could do it"), not an equivalent structural failure to inlining — so this overstates symmetry between the two techniques.

**V4. B** — Reusing the existing optimizer minimizes regression risk and engineering cost (exactly what the lecture credits for Froid's fast three-year shipping timeline) but caps Froid's own effectiveness at whatever the existing optimizer can already decorrelate — precisely the SQL Server ProcBench limitation described in Section 8. An optimizer-modifying competing approach could in principle do more but at higher engineering/regression cost — a real tradeoff, not a dominance of one approach.
- A and C ignore this real tradeoff in favor of an absolute claim the lecture's own evidence (SQL Server's limited inlining coverage) contradicts.
- D ignores that the two approaches reach the optimizer via different paths with different capability ceilings.

**V5. B** — The German group's SSA/ANF/recursive-CTE approach is explicitly described as standalone middleware, demonstrated live against Postgres, rather than being built into a specific commercial database's own optimizer pipeline the way Froid is built into SQL Server.
- A misattributes "standalone middleware" to Froid, which the lecture explicitly ties to SQL Server's own shipped feature.
- C misdescribes CMU's batching approach, which the lecture does not describe as requiring an external service.
- D is simply false — Froid is explicitly built into SQL Server.
