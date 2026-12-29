---
tags: [book-notes, course-notes, cmu-db, practice]
---

# Lecture 25 - Exercises

See [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] for the full note. Answers: [[Lecture 25 - Exercises - Answers]]

1. **Branchless transformation, by hand.** Take the query `SELECT * FROM T WHERE key >= 10 AND key < 50`. Write out, in pseudocode, both the "branchy" and "branchless" versions of the scan loop over a column of integer keys, exactly matching the lecture's §2 technique (unconditional copy, 0/1 delta, conditional write-position advance). Identify the one line in the branchless version where a careless implementation might accidentally reintroduce a branch.

2. **Why pre-compiled primitives are tractable.** The lecture says the space of possible query plans is unbounded but the space of needed primitives is finite. Give two concrete examples of "primitives" a pre-compiled-primitive system would need to pre-generate for a simple two-predicate query like `WHERE a = 5 AND b < 10`, and explain why adding a third predicate to the query doesn't require generating any *new* primitives.

3. **JIT vs. pre-compiled, applied outside databases.** Describe a non-database software system (a rules engine, a template renderer, a plugin system, anything from your own experience) where the same JIT-vs-pre-compiled-primitives trade-off from §4-§5 would apply. Which side would you choose for that system, and why — reasoning from the staffing/debuggability trade-off the lecture gives, not just raw speed.

4. **Trace the NOT IN / NULL trap.** Using two relations `R(a)` = {1, 2, 3} and `S(a)` = {1, NULL}, work out by hand what `R EXCEPT S`, `SELECT a FROM R WHERE a NOT IN (SELECT a FROM S)`, and `SELECT a FROM R WHERE NOT EXISTS (SELECT a FROM S WHERE S.a = R.a)` each return. Explain in your own words why they diverge.

5. **Diagnosing a false positive.** Using an `orders` table and a `payments` table (joined on order ID via a LEFT JOIN), write the query a developer might naively use to find "unpaid orders," and explain precisely which rows could be false positives and why, per Libkin's §8 argument. What is one concrete way to make the query actually trustworthy?

6. **Case-study comparison table.** Fill in a short table (rows: Vector Wise/Snowflake, Databricks Photon, Yellowbrick, ClickHouse; columns: origin/starting codebase, code-generation strategy, one standout engineering choice) from memory, then check it against §5-§7 of the note. Which system's starting point surprised you most, given where it ended up architecturally?
