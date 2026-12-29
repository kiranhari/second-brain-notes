---
title: "Chapter 7 - Exercises"
chapter: 7
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/7]
---

See [[Chapter 7 - Hotel Reservation System]]. Answers: [[Chapter 7 - Exercises - Answers]].

1. Explain why the naive schema (reservation tied to a specific `room_id`) is wrong for a hotel chain, and how `room_type_inventory` fixes it.
2. Write the SQL and application-level check (including the 10% overbooking allowance) used to decide whether a reservation request can be accepted.
3. Describe the two distinct concurrency problems this chapter solves, and explain why they need two different fixes.
4. Walk through, step by step, how the idempotency key prevents a double-submitted booking from creating two reservations.
5. A hotel's reservation load increases 1,000x because the system is now powering a site like Expedia. Identify the bottleneck and describe the two scaling levers proposed.
6. Explain why the chapter argues that cache/database inconsistency "doesn't matter" here, and under what condition that argument would stop being true.
7. Compare pessimistic locking, optimistic locking, and database constraints for the "last room, two users" race condition. Which does the chapter recommend, and why?
8. Explain the trade-off between two-phase commit (2PC) and the Saga pattern for cross-microservice consistency, and why the chapter avoids needing either.
9. Why does the chapter choose a relational database over a NoSQL database for this system, and under what different requirements might that choice flip?
10. Design the composite primary key and columns of the `room_type_inventory` table, and explain why one row per date (rather than one row per date range) was chosen.
