---
title: "Chapter 7 - Quiz"
chapter: 7
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/7]
---

See [[Chapter 7 - Hotel Reservation System]]. Answers: [[Chapter 7 - Quiz - Answers]].

## Medium

**M1.** What does a hotel guest actually reserve, as corrected in the "improved data model" section?
- A) A specific room number
- B) A type of room
- C) An entire floor
- D) A hotel-wide allotment

**M2.** Why is a relational database chosen for this system?
- A) The workload is write-heavy
- B) Read-heavy workload fit, ACID guarantees, and a stable relational entity structure
- C) NoSQL databases cannot model hotels
- D) Relational databases are always faster than NoSQL

**M3.** What prevents a double-clicked "book" button from creating two reservations?
- A) A CAPTCHA
- B) A client-generated idempotency key enforced as a database primary key/unique constraint
- C) Rate limiting at the API gateway
- D) A five-second delay before the button becomes clickable again

**M4.** What is the composite primary key of `room_type_inventory`?
- A) `(reservation_id)`
- B) `(hotel_id, room_type_id, date)`
- C) `(room_id, date)`
- D) `(hotel_id, date)`

## Hard

**H1.** In the two-user race condition walkthrough, why do both transactions succeed even though only one room is actually available?
- A) The database has no isolation at all
- B) Isolation means transaction 2 doesn't see transaction 1's uncommitted write, so both read the same pre-update state and both proceed
- C) The overbooking feature intentionally allows this
- D) The idempotency key fails to catch this case

**H2.** Why is pessimistic locking not recommended for this system?
- A) MySQL does not support `SELECT ... FOR UPDATE`
- B) Contention is low, so paying a lock cost on every transaction is worse than the alternatives, and it also risks deadlocks and doesn't scale under long-held locks
- C) It cannot prevent double booking at all
- D) It is incompatible with ACID transactions

**H3.** Why does the chapter argue that cache/database inconsistency is safe to ignore in this design?
- A) Because Redis is always consistent with MySQL
- B) Because the database still performs the final authoritative validation on every write, so a stale cache can only cause a harmless false-positive read followed by a correct rejection
- C) Because users never notice inconsistency
- D) Because the cache is updated synchronously before every write

## Very Hard

**VH1.** Why does the chapter choose a hybrid "shared database for two services" approach over strict per-service databases, and what does it explicitly give up by doing so?
- A) It gains strict microservice purity at no cost
- B) It gains ACID-transaction-backed consistency between reservation and inventory data at the cost of violating the principle that each microservice should own its own database exclusively
- C) It avoids using any database at all
- D) It eliminates the need for an idempotency key

**VH2.** Why would optimistic locking's performance "drop dramatically" under high concurrency, as the chapter states, even though it avoids locking overhead?
- A) Because Redis caching becomes unavailable under load
- B) Because many clients read the same version and compete to write; only one succeeds per round, and the rest must retry, with new rounds of retries still producing only one winner each time
- C) Because the version column runs out of possible values
- D) Because optimistic locking requires pessimistic locking as a fallback
