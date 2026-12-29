-- Lecture 2 - Modern SQL: a runnable tour of every major construct covered.
-- Target engine: DuckDB (matches Homework 1, and mirrors Postgres grammar per the lecture).
-- Run with: duckdb < Lecture2-modern-sql-tour.sql   (or load interactively and paste sections)

-- ============================================================
-- Schema: the lecture's running "university" example
-- ============================================================
CREATE OR REPLACE TABLE student (
    sid     INTEGER PRIMARY KEY,
    name    VARCHAR,
    login   VARCHAR,
    gpa     DOUBLE
);

CREATE OR REPLACE TABLE course (
    course_id VARCHAR PRIMARY KEY,
    name      VARCHAR
);

CREATE OR REPLACE TABLE enrolled (
    sid       INTEGER,
    course_id VARCHAR,
    grade     VARCHAR
);

INSERT INTO student VALUES
    (1, 'RZA',    'rza@cs',    3.9),
    (2, 'GZA',    'gza@cs',    3.5),
    (3, 'ODB',    'odb@cs',    2.8),
    (4, 'Method', 'meth@cs',   3.2),
    (5, 'Raekwon','rae@cs',    3.9);

INSERT INTO course VALUES
    ('15445', 'Intro to Database Systems'),
    ('15721', 'Advanced Database Systems'),
    ('15213', 'Intro to Computer Systems');
    -- note: no students enrolled in 15213 -- used below for the "empty course" subquery

INSERT INTO enrolled VALUES
    (1, '15445', 'A'),
    (2, '15445', 'A'),
    (3, '15445', 'B'),
    (4, '15445', 'B'),
    (1, '15721', 'A'),
    (5, '15721', 'A');

-- ============================================================
-- Section 5: Aggregation basics (14:11-17:21)
-- COUNT's argument doesn't matter semantically -- all three are equivalent.
-- ============================================================
SELECT COUNT(login) AS c1, COUNT(*) AS c2, COUNT(1) AS c3
FROM student
WHERE login LIKE '%@cs';

-- ============================================================
-- Section 6: GROUP BY (17:21-20:42)
-- Average GPA of students enrolled in each course.
-- ============================================================
SELECT e.course_id, AVG(s.gpa) AS avg_gpa
FROM enrolled AS e, student AS s
WHERE e.sid = s.sid
GROUP BY e.course_id;

-- Grouping sets: course+grade counts, course-only counts, and the grand total,
-- all computed in a single scan instead of three separate queries unioned together.
SELECT e.course_id, e.grade, COUNT(*) AS n
FROM enrolled AS e
GROUP BY GROUPING SETS ((e.course_id, e.grade), (e.course_id), ());

-- ============================================================
-- Section 7: HAVING (20:42-24:10)
-- Courses whose average GPA is above 3.0 -- note the aggregate is repeated,
-- not the SELECT alias, for maximum cross-vendor portability (some systems
-- reject referencing a SELECT-list alias from HAVING).
-- ============================================================
SELECT e.course_id, AVG(s.gpa) AS avg_gpa
FROM enrolled AS e, student AS s
WHERE e.sid = s.sid
GROUP BY e.course_id
HAVING AVG(s.gpa) > 3.0;

-- ============================================================
-- Section 12: Nested / plain subquery (47:22-53:11)
-- Names of students enrolled in 15445, via set-membership (IN).
-- ============================================================
SELECT name
FROM student
WHERE sid IN (
    SELECT sid FROM enrolled WHERE course_id = '15445'
);

-- ============================================================
-- Section 12: Correlated subquery (53:11-55:26)
-- Courses with zero enrolled students (15213, by construction above).
-- The inner query is re-evaluated per outer row -- "correlated" because it
-- references course.course_id from the outer query.
-- ============================================================
SELECT c.course_id, c.name
FROM course AS c
WHERE NOT EXISTS (
    SELECT * FROM enrolled AS e WHERE e.course_id = c.course_id
);

-- ============================================================
-- Section 13: LATERAL join (55:26-58:50)
-- For each course: enrollment count, then average GPA, each computed in its
-- own lateral subquery -- the second lateral subquery is allowed to reference
-- the course row from the outer query, just like the first one.
-- ============================================================
SELECT c.course_id, enrolled_count.n, avg_gpa.g
FROM course AS c,
LATERAL (
    SELECT COUNT(*) AS n FROM enrolled AS e WHERE e.course_id = c.course_id
) AS enrolled_count,
LATERAL (
    SELECT AVG(s.gpa) AS g
    FROM enrolled AS e, student AS s
    WHERE e.course_id = c.course_id AND e.sid = s.sid
) AS avg_gpa
ORDER BY enrolled_count.n DESC;

-- ============================================================
-- Section 14: CTE (58:50-1:01:45)
-- Re-solve "student with the highest ID among enrolled students" via a CTE
-- instead of a nested query -- declared up front, referenced below.
-- ============================================================
WITH max_enrolled_sid (max_sid) AS (
    SELECT MAX(sid) FROM enrolled
)
SELECT s.sid, s.name
FROM student AS s, max_enrolled_sid AS m
WHERE s.sid = m.max_sid;

-- ============================================================
-- Section 15: Window functions (1:01:45-1:04:32)
-- Row number per student within each course, ordered by grade --
-- PARTITION BY resets ROW_NUMBER() at 1 for every new course, just like
-- GROUP BY would start a fresh aggregate per group.
-- ============================================================
SELECT
    e.course_id,
    e.sid,
    e.grade,
    ROW_NUMBER() OVER (PARTITION BY e.course_id ORDER BY e.grade) AS rn
FROM enrolled AS e
ORDER BY e.course_id, rn;
