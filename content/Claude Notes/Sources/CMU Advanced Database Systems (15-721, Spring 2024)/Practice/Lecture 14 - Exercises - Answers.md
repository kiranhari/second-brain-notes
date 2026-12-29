---
title: "Lecture 14 — Exercises — Answers"
tags: [book-notes, course-notes, exercises, answers]
---

# Lecture 14 — Exercises — Answers

Model answers for [[Lecture 14 - Exercises]].

## 1. Groups vs. multi-expressions

Groups and multi-expressions solve two *different* problems, and dropping either one reintroduces part of Volcano's problem:

- **Groups** solve the "don't duplicate equivalent work" problem: a group is the set of *all* known-equivalent ways (logical and physical) to produce one output. Without groups, the optimizer would have no single place to ask "have I already figured out the best way to produce A ⋈ B?" — it would have to re-derive equivalence from scratch every time, or risk treating two equivalent expressions as unrelated and costing both independently.
- **Multi-expressions** solve the "don't materialize everything immediately" problem: a multi-expression is a coarse placeholder ("join A and B, by some order/algorithm, I don't know which yet") that lets the search reason about a group's *existence* without yet expanding every alternative inside it. Without multi-expressions, reaching a group would force immediate expansion of every logical and physical alternative it could contain — exactly Volcano's eager-materialization behavior, which explodes memory because you pay the cost of enumerating every alternative even for sub-trees the search may prune away without ever needing most of those alternatives.

So: groups give you a *place* to accumulate equivalence information incrementally; multi-expressions let that accumulation happen *lazily*, one transformation at a time, instead of all at once. You need groups to have somewhere to put the lazily-discovered alternatives, and you need multi-expressions to avoid being forced to discover all of them immediately. Either alone leaves a real problem unsolved: groups alone (with eager full expansion) is just Volcano; multi-expressions alone (with no shared equivalence container) would mean a different group for every slightly different multi-expression, losing the memo table's ability to recognize "I've solved this exact sub-problem before."

## 2. Branch-and-bound trace

The search can stop immediately because of the **principle of optimality**: if the true overall-optimal plan exists, every sub-plan within it must itself be optimal (cheapest possible for what it produces) — otherwise you could swap in a cheaper sub-plan and get an even better overall plan, contradicting the claim that the original was optimal. Combined with the fact that **cost only accumulates as you add more operators** (joining in Y and Z on top of W ⋈ X can only add more cost, never subtract any), a partial plan already at cost 310 — worse than a *complete* plan already found at cost 300 — can never recover: by the time it's extended to a full plan by adding the remaining joins, its cost will be ≥ 310, strictly worse than the 300 already achieved. There is no sequence of further additions that reduces a running total; summation is monotonic.

For this shortcut to be *invalid*, cost accumulation would have to be non-monotonic — i.e., adding more operators to a plan could sometimes *decrease* its total cost. That doesn't happen in standard cost models (where cost represents accumulated resource usage: CPU cycles, I/O, etc., which only add up), but it's worth noting explicitly as the actual logical dependency: branch-and-bound pruning is not a database-specific trick, it's a direct consequence of monotonic cost accumulation, and would be *wrong* to apply blindly in a hypothetical cost model where completing a plan could somehow reduce its running total (e.g., some exotic caching/amortization effect that isn't captured in the running sum at all).

## 3. Design a memo-table property extension

The toy `MemoTable.entries` dict currently maps `relations (frozenset) -> (cost, plan_description)`. To track required physical properties alongside cost, the key needs to become a *composite* of (relations, required_property) rather than just relations alone — because the same group of relations can have different best costs depending on what property is required of its output (e.g., "cheapest way to produce A ⋈ B" vs. "cheapest way to produce A ⋈ B, sorted by B.id").

Concretely:
- Change `entries` to map `(relations, required_property) -> (cost, plan_description, properties_provided)`, where `required_property` is something like `None` (no requirement) or a column name/tuple representing a required sort key, and `properties_provided` records what the chosen plan actually guarantees (e.g., a sequential scan provides no particular order; an index scan on a given column provides that column's sort order "for free").
- `best_cost_for_group` would take an additional `required_property` parameter. On lookup, it checks the memo for the *specific* `(relations, required_property)` key. If no entry exists with that exact a required property but one exists with a property that happens to satisfy it (e.g., required = "sorted by X" and a cached entry already provides "sorted by X, then Y" — a superset satisfies a prefix requirement), a smarter version could reuse that cached answer; the simplest version just treats differing required properties as entirely separate memo keys and accepts some duplicated search effort across them.
- Join cost calculation would need to pass down property requirements asymmetrically: e.g., if the search is considering a merge join (which requires both sides sorted on the join key), it would query `best_cost_for_group(left, memo, upper_bound, required_property=join_key)` and similarly for the right side — and if a side can't cheaply provide that sort order, the merge-join alternative for that split gets a higher total cost (including an explicit sort operator's cost), while a hash-join alternative (no sort requirement) would be costed through a separate, unconstrained lookup.

This change directly mirrors what the lecture describes Cascades doing in production: properties multiply the number of memo entries per group (one per distinct required-property combination actually requested during search), not per combinatorial possibility — only properties the search actually needs get memoized.

## 4. Transformation-count vs. wall-clock timeouts

Scenario: the exact same query (say, a 6-table join) run against the exact same database twice — once when the server is otherwise idle, once when the server is under heavy concurrent load from other queries competing for the same CPU cores.

- **Wall-clock timeout** (e.g., "stop optimizing after 50ms"): on the idle run, the optimizer's search thread gets full CPU attention and might complete 10,000 transformations within 50ms, exploring deep into the search space and finding a near-optimal plan. On the loaded run, the same optimizer thread is preempted repeatedly by other work and might only complete 800 transformations in that same 50ms wall-clock window — reaching a shallower, worse plan purely because of unrelated system contention, not because the query or data changed at all. Run the identical query twice under these two conditions and you get two different plans.
- **Transformation-count timeout** (e.g., "stop optimizing after 10,000 transformations"): both runs keep going — however long it wall-clock-takes — until exactly 10,000 transformations have been tried. The idle run finishes that budget quickly; the loaded run takes longer in wall-clock terms to burn through the same budget (because the thread is preempted more), but *both* runs explore the identical set of transformations and land on the identical final plan.

This is exactly the asymmetry the lecture highlights: transformation-count timeouts trade "unpredictable optimization latency under load" for "guaranteed plan reproducibility regardless of load" — whereas wall-clock timeouts guarantee an upper bound on how long you wait for a plan, at the cost of that plan's quality/identity silently depending on unrelated system conditions at the moment you happened to run the query.

## 5. Trace a dependent-join unnesting by hand

Query: *"For every department, find the employee with the highest salary in that department."* Something like:
```sql
SELECT e1.dept, e1.name
FROM employees e1
WHERE e1.salary = (SELECT MAX(e2.salary) FROM employees e2 WHERE e2.dept = e1.dept)
```

1. **Express as a dependent join.** Left side: scan of `employees e1` (the outer query). Right side: the correlated subquery `SELECT MAX(e2.salary) FROM employees e2 WHERE e2.dept = e1.dept` — correlated because its filter (`e2.dept = e1.dept`) references the outer row's `dept`. Combine as: `e1 DEPENDENT-JOIN (subquery on e2, correlated on dept)`.
2. **Push the dependent join down through the inner filter** (`e2.dept = e1.dept`): this correlation predicate is an equality on `dept`, so pushing the dependent join past it requires a **duplicate-elimination scan on `dept`** on the inner side — i.e., conceptually `SELECT DISTINCT dept FROM employees e2` sitting between the dependent join and the inner aggregation, ensuring exactly one inner result stream per distinct outer `dept` value (otherwise, once flattened into an ordinary join, departments with many employees would produce duplicate join matches).
3. **Push the duplicate-elimination scan below the inner aggregation** (`MAX(e2.salary)`), and add a `GROUP BY dept` *above* the join to recover "one max-salary value per department" — exactly as in the lecture's own major/score example: `SELECT dept, MAX(salary) AS max_salary FROM employees GROUP BY dept`.
4. **Push to the leaves and flatten.** Both sides now bottom out at scans of the `employees` table (once for `e1`, once implicitly for the grouped `e2` aggregate) — the dependent join is rewritten into an **ordinary join** on `dept`, and the original outer filter (`e1.salary = <inner max>`) becomes an ordinary join condition comparing `e1.salary` to the grouped aggregate's `max_salary`.
5. **Final flattened plan**: effectively equivalent to
   ```sql
   SELECT e1.dept, e1.name
   FROM employees e1
   JOIN (SELECT dept, MAX(salary) AS max_salary FROM employees GROUP BY dept) m
     ON e1.dept = m.dept AND e1.salary = m.max_salary
   ```
   — an ordinary join tree with a pre-aggregated subquery, fully open to standard join-ordering, index selection, and hash/merge-join algorithm choice, with no per-outer-row re-execution anywhere in the plan.

## 6. When would you choose GEQO-style randomized search over exhaustive search?

**Argument against lowering the threshold for an 8-10-way star-schema reporting workload**: per the lecture (Section 9), the instructor's explicit position is that genetic/randomized search carries real, ongoing engineering cost (ensuring every mutated plan remains semantically valid) and that a greedy search is likely the better tradeoff once exhaustive search becomes too slow — but 8-10-way joins are still comfortably within PostgreSQL's default exhaustive-search range (the default `geqo_threshold` is 12), and a star-schema join (typically one large fact table joined to several small dimension tables) is exactly the kind of structured, well-behaved join shape where exhaustive dynamic-programming search is cheap and reliable — there's no join-count pressure here that genetic search's extra machinery would actually relieve.

Lowering the threshold to, say, 8 for this workload would trade a *correctness-adjacent* risk (GEQO's randomized search is not guaranteed to find the true optimal plan — it's explicitly a heuristic hoping to "stumble upon" a good plan) for essentially no real planning-time benefit, since exhaustive search at 8-10 tables is almost certainly still fast in absolute terms. The better response to "our reporting queries feel slow to plan" for this workload would be to profile whether planning time is actually the bottleneck at all (more likely: execution time, missing indexes, or stale statistics) before reaching for a randomized-search threshold change that primarily affects *plan quality risk*, not necessarily planning speed, at this join count.

A workload where lowering the threshold *would* make sense: genuinely large, frequently-changing ad hoc joins regularly exceeding 15-20+ tables, where exhaustive search measurably dominates total query latency and the business can tolerate occasionally-suboptimal (but still valid) plans in exchange for bounded planning time — which is precisely the regime PostgreSQL's own default threshold of 12 is already tuned for.
