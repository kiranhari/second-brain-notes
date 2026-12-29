---
title: "Chapter 7 - Exercises - Answers"
chapter: 7
tags: [practice, exercises, answers, sources/system-design-interview-vol2, chapter/7]
---

Questions: [[Chapter 7 - Exercises]].

**1.** A hotel guest books a *type* of room (e.g., king-size), not a specific numbered room — the actual room number is assigned at check-in, not at booking time. A schema keyed on a specific `room_id` at reservation time (which works fine for Airbnb-style listings, where the listing itself is what's booked) wrongly forces a specific-room assignment far too early. `room_type_inventory`, keyed by `(hotel_id, room_type_id, date)` with `total_inventory`/`total_reserved` counts, correctly models "how many rooms of this type are left on this date" without ever naming a specific room until check-in.

**2.** 
```sql
SELECT date, total_inventory, total_reserved
FROM room_type_inventory
WHERE room_type_id = ${roomTypeId} AND hotel_id = ${hotelId}
  AND date BETWEEN ${startDate} AND ${endDate}
```
Then for every returned row: `if (total_reserved + numberOfRoomsToReserve) <= 110% * total_inventory` → accept (the `110%` is the 10% overbooking allowance; without overbooking it would be `<= 100% * total_inventory`).

**3.** Problem 1: the same user double-submits the same request (e.g., double-clicking "book"), which risks creating two identical reservations. Problem 2: two *different* users race to book the same last-available room at the same time, risking an inventory over-commit beyond even the overbooking allowance. They need different fixes because problem 1 is about recognizing "this is literally the same request as before" (solved by an idempotency key / uniqueness constraint), while problem 2 is about correctly serializing two genuinely different requests that touch the same row (solved by locking/constraints on the shared inventory row).

**4.** The client generates a unique `reservationID` before final submission and shows it to the user on a confirmation page. On submit, that ID is sent as part of the request and used as the reservation table's primary key. If the same request is sent twice (double-click), the second `INSERT` attempts to reuse the same primary key, which the database rejects due to the uniqueness constraint — so only one reservation row is ever created, with no extra application-level deduplication logic needed.

**5.** The bottleneck is the database — all services are stateless and scale by adding servers, but the database holds all state (specifically `room_type_inventory`, which every booking attempt reads/writes). The two levers: (a) shard the database by `hotel_id`, since nearly every query filters by hotel first, spreading load across many smaller databases; (b) add a Redis cache in front of the inventory data (TTL + LRU eviction fit well since only current/future dates matter) to absorb the much larger read volume, while the database still re-validates every write.

**6.** The database always re-validates inventory at write time regardless of what the cache said, so a stale cache can only ever cause a user to be told "yes, try to book" when the true answer is "no" — resulting in a clean rejection at write time, not a silent double-booking or data corruption. It would stop being true if the system ever let the cache's read be the *final* decision on a write (e.g., skipping the database re-check as an optimization) — at that point staleness could directly cause an actual overbooking beyond the allowed 10%.

**7.** Pessimistic locking (`SELECT ... FOR UPDATE`) serializes all access by locking rows on read, which is simple and correctness-safe under heavy contention but doesn't scale (deadlock risk, long lock-held times stall other transactions) — not recommended here because contention is low. Optimistic locking (version number check-and-retry) and database constraints (a `CHECK` on `total_inventory - total_reserved >= 0`) are both recommended, because this system's contention is low (~3 TPS), so the rare retries/rejections they cause are an acceptable cost in exchange for avoiding locking overhead entirely.

**8.** 2PC is a blocking all-or-nothing commit protocol across nodes — strongly consistent, but a single node failure blocks all progress until recovery, so it isn't performant. Saga is a sequence of local transactions, each triggering the next and using compensating transactions to undo prior steps on failure — non-blocking and scalable, but only eventually consistent, and significantly more complex to implement correctly. The chapter avoids needing either by storing reservation and inventory data in the *same* relational database within one service, so a single ACID transaction already guarantees atomicity across both — no cross-service consistency problem exists to solve.

**9.** The workload is read-heavy (far more browsers than bookers), needs ACID guarantees to prevent double charges/double reservations, and the business entities have a stable, clearly relational structure — all three favor a relational database. That choice would flip under very different requirements: e.g., a system with an extremely write-heavy, loosely structured workload (more like Chapter 6's click-counting problem) would favor a write-optimized NoSQL or streaming store instead.

**10.** Composite primary key: `(hotel_id, room_type_id, date)`. Columns: `total_inventory` (rooms available after removing those pulled for maintenance) and `total_reserved` (rooms booked for that key). One row per date (rather than per date range) makes range queries (`BETWEEN startDate AND endDate`) and per-day inventory updates simple and uniform, instead of requiring range-overlap logic every time a reservation is made or canceled.
