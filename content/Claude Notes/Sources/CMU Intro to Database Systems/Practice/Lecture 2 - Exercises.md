---
title: "Lecture 2 - Exercises"
tags: [exercises, cmu-db, lecture2]
---

# Lecture 2 — Exercises

Practice problems for [[Lecture 2 - Modern SQL]]. Use the university schema (`student(sid, name, login, gpa)`, `course(course_id, name)`, `enrolled(sid, course_id, grade)`) from the lecture, or DuckDB + `Examples/Lecture2-modern-sql-tour.sql`.

1. Write a query that counts how many students are enrolled in each course, using `GROUP BY`.
2. Rewrite question 1 so that it *also* returns the grand total of all enrollments, in the same query, without using `UNION`.
3. Explain, in your own words, why `SELECT course_id, AVG(gpa) FROM enrolled, student WHERE enrolled.sid = student.sid` (with no `GROUP BY`) is invalid in most systems.
4. Write a query that returns only the courses whose average enrolled GPA is below 3.0, without referencing a `SELECT`-list alias inside your filter clause.
5. Write a nested (non-correlated) subquery that returns the names of all students who are *not* enrolled in any course.
6. Rewrite question 5 as a correlated subquery using `NOT EXISTS`.
7. Write a `CTE` that computes the enrollment count per course, then a main query that returns only courses with more than one enrolled student.
8. Write a window-function query that assigns a rank (`RANK()`) to each student within a course, ordered by GPA descending.
9. In one sentence, explain the practical difference between `GROUP BY` and a window function's `PARTITION BY`.
10. Explain why `SELECT CURRENT_DATE - DATE '2025-01-01'` might behave differently, or fail outright, depending on which database system runs it.

## Practice
- Quiz: [[Lecture 2 - Quiz]]
- First-principles assignments: [[Lecture 2 - First-Principles Assignments]]
- Back to lecture note: [[Lecture 2 - Modern SQL]]
