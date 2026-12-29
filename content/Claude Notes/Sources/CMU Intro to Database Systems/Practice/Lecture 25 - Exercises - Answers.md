---
tags: [book-notes, course-notes, cmu-db, practice]
---

# Lecture 25 - Exercises - Answers

See [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] for the full note. Exercises: [[Lecture 25 - Exercises]]

1. **Branchless transformation, by hand.**
   Branchy:
   ```
   out = []
   for key in column:
       if key >= 10 and key < 50:
           out.append(key)
   ```
   Branchless:
   ```
   out = array(len(column))
   write_pos = 0
   for key in column:
       out[write_pos] = key                              # unconditional copy
       delta = 1 if (key >= 10 and key < 50) else 0       # predicate -> 0/1
       write_pos += delta                                 # conditional advance only
   out = out[:write_pos]
   ```
   The careless mistake: writing `delta = 1 if ... else 0` as an actual `if/else` statement in a language whose compiler doesn't eliminate it (rather than a ternary/select instruction or bitwise trick) can silently reintroduce exactly the branch the technique is trying to avoid — the lecture notes this is only truly branchless if the compiler actually emits a conditional-move/select instruction instead of a jump, which is why Pavlo says "assuming the compiler gets rid of that."

2. **Why pre-compiled primitives are tractable.**
   Two primitives needed: `int_column_equals_constant(a, 5)` and `int_column_less_than_constant(b, 10)`, plus a position-vector AND step to combine their outputs. Adding a third predicate (say `c > 100`) only requires one more existing primitive, `int_column_greater_than_constant(c, 100)`, chained the same way via position vectors — no new primitive type is needed because "greater than constant" was already pre-generated as part of the finite type×operator space; only the *plan* (how many primitives are chained, in what order) grows, not the *primitive library* itself.

3. **JIT vs. pre-compiled, applied outside databases.**
   Example: a spreadsheet-like formula engine that evaluates user-entered expressions (`=A1+B2*3`) over a huge sheet. A JIT approach would compile each unique formula to native code for maximum per-cell speed; a pre-compiled-primitives approach would pre-build a fixed library of arithmetic/lookup primitives and interpret formulas by stitching them together via pointers. For a consumer product with limited specialized-compiler staff, pre-compiled primitives is the safer choice per the lecture's reasoning: when a formula crashes or misbehaves for an end user, support engineers can debug a fixed, well-tested primitive rather than chasing a crash in generated machine code with no symbols — exactly Photon's and Snowflake's logic.

4. **Trace the NOT IN / NULL trap.**
   `R EXCEPT S` → `{2, 3}` (NULL is not a value, so it can never equal 1 or 2 or 3, but SQL's set operators still correctly exclude the matching value 1 and keep 2 and 3).
   `R WHERE a NOT IN (SELECT a FROM S)` → `{}` (empty!) — because `NOT IN` against a subquery containing NULL evaluates to `UNKNOWN` for every row (since `a <> NULL` is `UNKNOWN`, and `AND`-ing a chain of comparisons that includes an `UNKNOWN` can never evaluate to `TRUE`), so no row passes the `WHERE` filter at all.
   `R WHERE NOT EXISTS (SELECT a FROM S WHERE S.a = R.a)` → `{2, 3}` — because `NOT EXISTS` only cares whether a *matching row* exists, and NULL can never match via `=`, so it correctly ignores the NULL row and gives the "expected" answer.
   They diverge because `NOT IN`'s correctness silently depends on the subquery never containing NULL, while `EXCEPT` and `NOT EXISTS` do not have that hidden dependency — this is exactly Libkin's point in §8.

5. **Diagnosing a false positive.**
   Naive query: `SELECT o.* FROM orders o LEFT JOIN payments p ON o.order_id = p.order_id WHERE p.order_id IS NULL`. The false positives are any orders where a payment genuinely exists but, for an unrelated data-quality reason (a late-arriving payment record, a payment keyed under a different order-ID format, a join-key mismatch due to a data-entry error), the join simply fails to find it — the query cannot distinguish "no payment was ever made" from "a payment exists but this join can't see it," exactly Libkin's §8 point about NULL-driven false positives. A more trustworthy approach: add an explicit, auditable check (e.g., a payment-status column maintained by the application itself, or a reconciliation job against the payments system) rather than inferring "unpaid" purely from a NULL join result.

6. **Case-study comparison table.**
   | System | Starting point | Code-gen strategy | Standout engineering choice |
   |---|---|---|---|
   | Vector Wise → Snowflake | CWI research project (academic) | Pre-compiled primitives + SIMD | Popularized commercial SIMD-vectorized execution |
   | Databricks Photon | Spark/Scala/JVM big-data platform | Pre-compiled C++ kernels via JNI (after abandoning JIT) | Native runtime bolted onto an existing JVM engine without replacing Catalyst |
   | Yellowbrick | From-scratch C++ engine, fintech-adjacent | Codegen (C++/GCC) + extreme low-level engineering | Own kernel drivers, own UDP network stack, kernel bypass (SPDK/DPDK) |
   | ClickHouse | Internal Yandex ad-analytics tool | Pre-compiled, hyper-specialized primitives | 24 distinct hash-table implementations by type/size |

   Most surprising starting point, subjectively: Databricks Photon, precisely because Spark's JVM/Scala foundation is the one least naturally suited to native, vectorized, branchless execution — yet Photon ended up architecturally closest in philosophy to Snowflake's "pre-compiled primitives" approach despite starting from the opposite kind of codebase.
