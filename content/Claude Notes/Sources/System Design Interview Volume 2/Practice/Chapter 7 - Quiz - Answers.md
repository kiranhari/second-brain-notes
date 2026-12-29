---
title: "Chapter 7 - Quiz - Answers"
chapter: 7
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/7]
---

Quiz: [[Chapter 7 - Quiz]].

## Medium
- **M1: B.** A type of room; the specific room number is assigned at check-in.
- **M2: B.** Read-heavy workload fit, ACID guarantees, and a stable relational entity structure.
- **M3: B.** A client-generated idempotency key enforced as the reservation table's primary key/unique constraint.
- **M4: B.** `(hotel_id, room_type_id, date)`.

## Hard
- **H1: B.** Isolation guarantees transaction 2 doesn't see transaction 1's uncommitted write; both independently read the same pre-update state (1 room available) and both proceed to reserve it.
- **H2: B.** Contention is low in this system, so pessimistic locking's "lock on every attempt" cost is worse than the alternatives' "pay only on actual collision" cost, and it additionally brings deadlock risk and poor scalability under long-held locks.
- **H3: B.** The database performs the final authoritative validation on every write regardless of what the cache reported, so a stale cache can at worst cause a harmless false-positive read followed by a correct rejection at write time — never silent overbooking.

## Very Hard
- **VH1: B.** It gains the ability to use a single ACID transaction to atomically update reservation and inventory data together, at the explicit cost of violating strict microservice-purity (each service owning its own database exclusively) — a deliberate, stated trade-off rather than an oversight.
- **VH2: B.** Under high concurrency, many clients read the same version number and all race to write; only one write per round can succeed (since each success bumps the version), so every other client's write fails the version check and must retry — and this repeats each round, since again only one retry can win, producing a correct but increasingly retry-heavy and user-unfriendly outcome.
