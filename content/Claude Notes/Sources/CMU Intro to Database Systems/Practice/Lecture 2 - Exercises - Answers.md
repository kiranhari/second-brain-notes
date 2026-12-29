---
title: "Lecture 2 - Exercises - Answers"
tags: [exercises, cmu-db, lecture2, answers]
---

# Lecture 2 — Exercises — Answers

Answers to [[Lecture 2 - Exercises]].

1.
```sql
SELECT course_id, COUNT(*) AS n
FROM enrolled
GROUP BY course_id;
```

2.
```sql
SELECT course_id, COUNT(*) AS n
FROM enrolled
GROUP BY GROUPING SETS ((course_id), ());
```
The empty grouping set `()` produces the grand total row alongside the per-course rows, in one scan.

3. It's invalid because `course_id` is neither aggregated nor part of a `GROUP BY` clause, so the database has no well-defined single value to return for `course_id` when it's collapsing many rows down to one `AVG(gpa)` value — there's no canonical `course_id` to pair with the aggregate. Most systems reject this at parse/plan time; a few historically permitted it and returned an arbitrary value.

4.
```sql
SELECT e.course_id, AVG(s.gpa) AS avg_gpa
FROM enrolled AS e, student AS s
WHERE e.sid = s.sid
GROUP BY e.course_id
HAVING AVG(s.gpa) < 3.0;
```
Repeating `AVG(s.gpa)` in `HAVING` instead of referencing `avg_gpa` keeps this portable to systems that disallow alias references in `HAVING`.

5.
```sql
SELECT name FROM student
WHERE sid NOT IN (SELECT sid FROM enrolled);
```

6.
```sql
SELECT name FROM student AS s
WHERE NOT EXISTS (SELECT * FROM enrolled AS e WHERE e.sid = s.sid);
```

7.
```sql
WITH course_counts (course_id, n) AS (
    SELECT course_id, COUNT(*) FROM enrolled GROUP BY course_id
)
SELECT course_id, n FROM course_counts WHERE n > 1;
```

8.
```sql
SELECT e.course_id, e.sid, s.gpa,
       RANK() OVER (PARTITION BY e.course_id ORDER BY s.gpa DESC) AS rnk
FROM enrolled AS e, student AS s
WHERE e.sid = s.sid;
```

9. `GROUP BY` collapses each group down to one output row per group (aggregation); `PARTITION BY` in a window function keeps every input row in the output, just computing the aggregate-like value *per partition* alongside each individual row.

10. Because `DATEDIFF`-style date arithmetic is not uniformly standardized: the lecture's live demo showed MySQL producing a nonsense value (726) from naive casting, SQLite returning 0 unless you convert to Julian/Unix time, and Postgres/DuckDB/Firebolt handling direct date subtraction correctly only because they support `::date` casting and true date subtraction — behavior that is not guaranteed by the SQL standard itself.

## Practice
- Back to lecture note: [[Lecture 2 - Modern SQL]]
