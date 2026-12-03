---
title: "Chapter 1 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 1 — Exercises

Applied, open-ended questions. No answers here — see [[Chapter 1 - Exercises - Answers]].

1. You're building a system that stores sensor readings (device ID, timestamp, temperature, humidity) and the main query is "average temperature per device over the last 24 hours, across millions of devices." Explain how you would lay out the data (row- vs. column-oriented) and why, referencing the chapter's access-pattern rule.

2. A colleague says "we switched to Cassandra, so now we have a column store." Explain what is actually true and false about that statement, using the chapter's distinction between column stores and wide column stores.

3. Design a secondary index for a `users` table keyed by `user_id`, where you also need fast lookup by `email`. Walk through what happens on a lookup by email under (a) direct-offset referencing and (b) primary-key indirection, and explain which you'd pick if the table gets heavy write traffic with 5 secondary indexes.

4. Trace through what happens to a record's tombstone and garbage collection if a storage engine crashes midway through garbage collection (after writing the live record to its new location, but before discarding the old one). What would you need to guarantee to make this safe?

5. Explain why "fits entirely in memory" is a reasonable design assumption for student records at a university, but not for a general-purpose e-commerce product catalog. Use the chapter's bounded-dataset argument.

6. A teammate proposes an in-memory database with "no backup, no log, pure RAM" for a shopping cart service. Using the chapter's durability discussion, explain what specifically would be lost on a crash, and what the minimum addition would be to avoid losing in-flight carts.
