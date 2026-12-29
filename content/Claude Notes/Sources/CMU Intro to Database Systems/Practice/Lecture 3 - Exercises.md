# Lecture 3 — Exercises

Related note: [[Lecture 3 - Database Storage Files Pages Tuples]] · Answers: [[Lecture 3 - Exercises - Answers]]

1. Explain how you would decide whether a new OLTP-style application (lots of small single-row inserts/updates) should use a 4KB or 16KB database page size, and why.

2. Trace through what happens, step by step, when a query engine requests "page 7" of a table for the very first time after the DBMS starts up (assume nothing is cached). Name every component involved.

3. Design a page layout (header fields + slot array + tuple region) for a page that must support variable-length tuples and tombstoned deletes. What's the minimum metadata each slot needs?

4. A junior engineer proposes caching a Postgres `ctid` value in application code to quickly re-fetch a row later, bypassing a primary-key lookup. Explain what could go wrong, and under what conditions (if any) this would actually be safe.

5. Suppose a table's rows average 50 bytes but one column occasionally holds values up to 10KB. Design (in prose) a strategy for handling this column's storage, discussing the trade-offs of at least two different threshold choices for when to move a value out-of-line.

6. What would happen to a database system that used fixed-length tuples and *never* supported deletes or updates — only inserts? Which of this lecture's problems (fragmentation, compaction, record-ID stability) would simply not apply, and why?
