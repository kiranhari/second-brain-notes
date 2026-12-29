---
title: "Chapter 7 - Hotel Reservation System"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 7
tags: [system-design, sources/system-design-interview-vol2, chapter/7, relational-database, concurrency, microservices]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 7: "Design a Hotel Reservation System," pages 257–295.

## One-line takeaway
Design a hotel booking system (5,000 hotels, 1M rooms, 10% overbooking) around a relational database chosen specifically for its ACID guarantees, a per-date-per-room-type inventory table that makes availability checks and overbooking a one-line comparison, an idempotency key that kills double-booking from double-clicks, and optimistic locking or a database constraint (not pessimistic locking) to resolve the low-contention race condition of two users booking the last room at once.

## Why this matters
This is the book's canonical "low-throughput, high-correctness" problem — the mirror image of [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s "high-throughput, exact-count" problem. The reservation TPS here is tiny (~3/second), so the entire design is driven not by scale but by **correctness under concurrency**: double bookings, race conditions, and cross-service consistency. The same shape of problem — "a scarce, countable resource that many users race to claim" — covers flight/movie-ticket/event-ticket booking, which the chapter explicitly calls out as directly transferable. It is also the book's first deep dive into **microservice data-consistency trade-offs** (2PC vs. Saga vs. "just don't split the database"), a decision that recurs in every subsequent microservice-shaped chapter.

## Direct quotes
> "A user actually reserves a type of room in a given hotel instead of a specific room... Room numbers are given when the guest checks in and not at the time of the reservation."

> "If you think carefully, you find that the inconsistency between inventory cache and database actually does not matter, as long as the database does the final inventory validation check."

> "It is worth noting that addressing data inconsistency between microservices requires some complicated mechanisms that greatly increase the complexity of the overall design. It is up to you as an architect to decide if the added complexity is worth it."

## The chapter in full

### Step 1 — Requirements

**Scope, established via interviewer Q&A:** 5,000 hotels, 1 million rooms total. Customers pay in full at reservation time (not at check-in). Booking happens via website/app only (no phone). Cancellations are allowed. **10% overbooking is required** (selling more rooms than exist, anticipating cancellations). Hotel room *search* is explicitly out of scope — the focus is: hotel page, room detail page, reserve a room, an admin panel to add/remove/update hotel/room info, and overbooking support. Room prices change dynamically by date (fuller expected occupancy → higher price), but *computing* that price is out of scope — a separate Rate Service just serves it.

**Non-functional requirements:**
- High concurrency support — popular hotels during peak season/big events can see many customers racing for the same room.
- Moderate latency — a response time of a few seconds for a reservation is acceptable; this is not a sub-second-latency problem.

**Back-of-the-envelope:**
- 70% occupancy, 3-day average stay → ~233,333 daily reservations (~240,000 rounded) → **~3 reservations/second (TPS)** — genuinely low throughput.
- Customer funnel: view hotel/room detail page → view booking page → click "book." Assuming 10% conversion at each step and no prefetching, working backward from 3 TPS: booking-page QPS ≈ 30, detail-page QPS ≈ 300. The funnel shape (most load at the top, by far the least at the actual transaction) is why the *read* path and the *write* (reservation) path have very different scaling needs.

### Step 2 — High-level design

**API design.** RESTful APIs for hotels (`GET/POST/PUT/DELETE /v1/hotels[/ID]`, write ops staff-only), rooms (`.../rooms[/ID]`, staff-only writes), and reservations (`GET /v1/reservations`, `GET /v1/reservations/ID`, `POST /v1/reservations`, `DELETE /v1/reservations/ID`). The reservation-creation request carries `startDate`, `endDate`, `hotelID`, `roomID`, and — critically — a client-generated **`reservationID`** used purely as an **idempotency key** to prevent double booking (detailed in the deep dive).

**Data access patterns drive the database choice.** Four core queries: view hotel detail, find available room types for a date range, record a reservation, and look up past reservations. Given these, a **relational database** is chosen for three explicit reasons: (1) the workload is overwhelmingly **read-heavy** (far more browsers than bookers), and relational engines serve read-heavy workloads well, whereas NoSQL is generally write-optimized; (2) **ACID guarantees** are essential for a reservation system — without them, double charges, negative balances, and double reservations become much harder application-level problems to prevent; (3) the business entities (hotel, room, room_type) have a clear, stable relational structure that models naturally as tables with foreign keys.

**First-draft schema (Figure 2) has a fundamental flaw.** The naive design gives each reservation a specific `room_id`, which works for Airbnb-style listings but not hotels: a hotel guest books a *room type* (e.g., "king-size room"), and a specific physical room number is assigned only at check-in, not at booking time. This mismatch is caught explicitly and fixed in the deep dive ("Improved data model") — a good example of the book's pattern of presenting an intuitive-but-wrong first draft, then correcting it with the actual domain constraint.

**Reservation status state machine:** `pending → paid → refunded`, with `canceled` and `rejected` as other terminal/alternate states — tracking the lifecycle of payment and cancellation for a reservation row.

**High-level design: microservice architecture.** Components: **User** / **Admin (hotel staff)** clients; **CDN** for static assets; **Public API Gateway** (rate limiting, auth, routes by endpoint — e.g., homepage reads go to Hotel Service, bookings go to Reservation Service); **Internal APIs** (staff-only, VPN-protected); **Hotel Service** (hotel/room detail data — static, cacheable); **Rate Service** (future-date room pricing, since price varies by expected occupancy); **Reservation Service** (receives booking requests, reserves rooms, tracks inventory); **Payment Service** (executes payment, flips reservation status to `paid` or `rejected`); **Hotel Management Service** (staff-only: view upcoming reservations, book/cancel on a customer's behalf). The diagram deliberately omits many inter-service arrows for clarity — e.g., Reservation Service calls Rate Service to compute total charge, and Hotel Management Service fans out to most other services when staff make changes. Production inter-service calls typically use a high-performance RPC framework like **gRPC**.

### Step 3 — Deep dive

**Improved data model.** The reservation API's `roomID` becomes `roomTypeID` plus a `roomCount`. The updated schema (Figure 6) adds:
- `room` — individual room info.
- `room_type_rate` — future-dated prices per room type.
- `reservation` — guest reservation records.
- **`room_type_inventory`** — the design's most important table: composite primary key `(hotel_id, room_type_id, date)`, with `total_inventory` (rooms available minus those pulled for maintenance) and `total_reserved` (rooms booked for that key). **One row per date** (rather than a date-range row) is a deliberate choice that makes range queries and per-day updates simple. Rows are pre-populated ~2 years out by a daily scheduled job.

**Availability check, as SQL + application logic:**
```sql
SELECT date, total_inventory, total_reserved
FROM room_type_inventory
WHERE room_type_id = ${roomTypeId} AND hotel_id = ${hotelId}
  AND date BETWEEN ${startDate} AND ${endDate}
```
then, for every returned row: `if (total_reserved + numberOfRoomsToReserve) <= total_inventory` → available. **Overbooking by 10% is just relaxing the right-hand side**: `<= 110% * total_inventory`. This is the chapter's strongest "simple design, strong leverage" moment — a one-line business requirement (overbooking) becomes a one-character change to an existing query, because the data model was shaped around exactly this check.

**Storage volume estimate:** 5,000 hotels × 20 room types × 2 years × 365 days ≈ **73 million rows** — small enough for a single database; high availability is handled via cross-region/AZ replication rather than sharding, at this scale. If reservation history outgrows one database: archive old (non-current/future) reservations to cold storage, and/or shard by `hash(hotel_id) % number_of_servers`, since nearly every query is scoped by hotel first.

**Concurrency issue 1 — double-clicking / duplicate submission.** Client-side mitigation (disable the submit button after click) is unreliable (JS can be disabled; double-clicks can race network latency anyway). The real fix: the **idempotency key**. The client generates a globally unique `reservationID` up front (shown to the user on a confirmation page before final submit), and that ID is the reservation table's **primary key**. If the same request is submitted twice, the second insert violates the primary-key uniqueness constraint and is rejected at the database level — correctness enforced by a constraint, not by careful client code.

**Concurrency issue 2 — race condition between two different users.** Two users simultaneously try to book the last available room. Walked through step by step under a non-serializable isolation level: both transactions independently read `total_reserved = 99` against `total_inventory = 100` (1 room left), both evaluate the availability check as true (ACID *isolation* means transaction 2 doesn't see transaction 1's uncommitted write), and both then write `total_reserved = 100` and commit — **both succeed, and 101 rooms end up "reserved" out of 100.** This is a textbook **lost-update** race, identical in shape to the classic "two withdrawals from the same bank account" problem. Three fixes are compared:

| Approach | Mechanism | Pros | Cons | Verdict for this system |
|---|---|---|---|---|
| Pessimistic locking (`SELECT ... FOR UPDATE`) | Lock the row on read; other transactions block until commit | Simple to reason about; strong correctness under heavy contention | Deadlock risk; doesn't scale — long-lived locks starve other transactions | Not recommended — this system's contention is low, so the cost isn't worth it |
| Optimistic locking (version number) | Read a version number; write only succeeds if version is unchanged; else abort and retry | No locking overhead; fast when contention is low | Performance collapses under heavy contention (many clients retry repeatedly) | Good fit — reservation QPS is low |
| Database constraint (`CHECK` on `total_inventory - total_reserved >= 0`) | DB rejects any write that would violate the invariant | Very easy to implement; no explicit versioning logic | Not all databases support constraints; hard to version-control; still degrades under heavy contention; users can see a room "available" then get rejected | Good fit, simplest option, but less portable across database engines |

Optimistic locking is preferred for a **version number** over a timestamp specifically because server clocks can drift, while a version counter is unambiguous and monotonic.

**Scalability.** If deployed at booking.com/Expedia scale (QPS ~1,000x higher), the stateless services scale trivially by adding servers, but the **database holds all state and is the real bottleneck**. Two levers:
- **Database sharding** by `hotel_id` (the natural key, since nearly every query filters by hotel first) — e.g., 16 shards turning 30,000 QPS into ~1,875 QPS/shard, within a single MySQL server's capacity.
- **Caching with Redis** in front of the inventory DB: inventory data is naturally TTL-friendly (only current/future dates matter; Redis's TTL + LRU eviction fits this well). The cache serves the bulk of read-heavy availability checks, but — critically — **the database still re-validates inventory on write as the ultimate source of truth**; the cache is an optimization for read load, never trusted for the final correctness check.

**New challenge from caching: cache/DB consistency.** Writes go to the database first, then propagate to the cache asynchronously (application-triggered, or via **Change Data Capture (CDC)** — e.g., Debezium reading DB changes and applying them to Redis). This creates a window where cache and DB briefly disagree. The chapter's key insight: **this inconsistency doesn't actually matter**, because the database always re-validates on the write path regardless of what the cache said. Worst case, a user sees a room as available (stale cache), tries to book, and gets a clean rejection from the database's real-time check — an honest "someone just took the last one," not silent data corruption.

**Data consistency across microservices.** This design deliberately stores reservation and inventory data in the **same relational database** inside the Reservation Service, explicitly trading "microservice purity" for the ability to use ACID transactions to handle the concurrency problems above cleanly. A purist microservice design would give each service (reservation, inventory) its own database — but then one logically atomic operation (reserve + decrement inventory) spans two databases with no single transaction to guarantee both succeed or both roll back. Two industry-standard fixes for this cross-service consistency problem are named:
- **Two-phase commit (2PC)** — a blocking protocol that guarantees all-or-nothing commit across nodes, but a single node failure blocks all progress until recovery; not performant.
- **Saga pattern** — a sequence of local transactions, each publishing a message that triggers the next step; a failed step triggers **compensating transactions** that undo prior steps. Unlike 2PC's single atomic commit, Saga relies on **eventual consistency** across multiple steps.

The chapter's explicit conclusion: this added complexity is a real engineering cost, and for this specific problem it chose the pragmatic path (shared database, ACID) over paying that cost — a deliberate, stated architectural trade-off rather than a rule to always follow.

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| Room type vs. specific room | Guests book a type; a physical room is assigned at check-in | Fixes the naive schema's wrong assumption |
| `room_type_inventory` | One row per `(hotel_id, room_type_id, date)` | Central table; makes availability + overbooking a one-line check |
| Overbooking | `total_reserved + N <= 110% * total_inventory` | A business rule expressed as a threshold tweak |
| Idempotency key (`reservationID`) | Client-generated unique ID, used as the primary key | Kills double-submit duplicates via a uniqueness constraint |
| Lost-update race condition | Two transactions read-then-write the same row without seeing each other's write | The "two users, one room left" scenario |
| Pessimistic locking | Lock on read, others wait | Rejected: doesn't scale, deadlock risk |
| Optimistic locking (version number) | Read version, write only if unchanged | Preferred: fast when contention is low |
| Database constraint (`CHECK`) | DB-enforced invariant on inventory columns | Simplest fix, also good when contention is low |
| Database sharding by `hotel_id` | Natural sharding key since all queries filter by hotel | Scales the write/availability-check bottleneck |
| Redis inventory cache + DB as source of truth | Cache absorbs reads; DB always re-validates writes | Resolves "does cache/DB inconsistency matter?" → no |
| Change Data Capture (CDC) | Reads DB changes, propagates to cache (e.g., Debezium) | Mechanism for async cache updates |
| 2PC | Blocking, all-or-nothing cross-node commit | One option for cross-microservice consistency |
| Saga | Chain of local transactions + compensating rollbacks | Eventual-consistency alternative to 2PC |

## Explain it simply (Feynman)
Imagine a hotel front desk with a chalkboard that says "3 King Rooms left for June 1st." Two people call at once, both hear "3 left," and both say "I'll take one." If the front desk clerk doesn't write down each sale *immediately and one at a time*, both calls could get recorded as if the board still said "3 left" when the second call came in — and now four rooms are sold out of three. The fix isn't a smarter clerk; it's a rule: nobody can erase and rewrite the number unless they first re-check that nobody else changed it since they looked (optimistic locking's version number), or the chalkboard itself refuses to let the number go negative (the database constraint). And if the same caller's assistant accidentally calls twice to confirm the same booking, the clerk recognizes the exact same confirmation number already in the book and ignores the duplicate (the idempotency key).

## First-principles breakdown
**Why is optimistic locking (not pessimistic) the right default here?** The cost of pessimistic locking is paid on *every* transaction, win or lose — every booking attempt waits in line even when there's no actual conflict. The cost of optimistic locking is paid only on the *rare* transaction that actually collides with another. Since the back-of-the-envelope math shows reservation TPS is only ~3/second across 5,000 hotels, genuine same-room-same-instant collisions are rare — so optimistic locking's "pay only when you actually lose a race" cost model is strictly cheaper than pessimistic locking's "pay a lock on every attempt" cost model, given this system's actual contention level. This is a direct instance of a general principle: **locking strategy should match measured contention, not theoretical worst-case contention** — the chapter explicitly flags that optimistic locking's own performance would collapse if contention were high, which is exactly why Chapter 6's high-throughput counting problem needed a fundamentally different mechanism (distributed transactions) rather than optimistic locking.

**Why doesn't cache/database inconsistency actually matter here, when it mattered so much in Chapter 6?** Because the *cache* is never the final arbiter of correctness in this design — the database's write-path check is. Staleness in a read-only, advisory layer is harmless as long as every write still re-validates against the true, authoritative state before committing. Contrast this with Chapter 6, where the "arbiter" problem was the opposite: there was no separate authoritative recheck step downstream of the streaming counters, so *any* inconsistency in the counting pipeline itself directly became the wrong final answer. The general principle: a stale cache is safe exactly when it sits upstream of a real validation gate, and dangerous exactly when it (or something equally uncorrected) is allowed to become the system's final truth.

## Visual representation

### High-level design
![[Ch7-Fig4-HighLevelDesign.png]]

```mermaid
flowchart TB
    U[User] --> CDN
    U --> GW[Public API Gateway]
    Admin[Admin / Hotel Staff] --> Internal[Internal APIs / VPN]
    GW --> HS[Hotel Service]
    GW --> RS[Reservation Service]
    Internal --> HMS[Hotel Management Service]
    RS --> RateS[Rate Service]
    RS --> PS[Payment Service]
    HMS --> HS
    HMS --> RS
    HMS --> PS
```

### Updated schema (room type, not specific room)
![[Ch7-Fig6-UpdatedSchema.png]]

```mermaid
erDiagram
    HOTEL ||--o{ ROOM_TYPE : has
    ROOM_TYPE ||--o{ ROOM : contains
    ROOM_TYPE ||--o{ ROOM_TYPE_RATE : "priced by date"
    ROOM_TYPE ||--o{ ROOM_TYPE_INVENTORY : "tracked by date"
    HOTEL ||--o{ RESERVATION : receives
    ROOM_TYPE ||--o{ RESERVATION : "booked as"
```

### Idempotency key preventing double booking
![[Ch7-Fig8-UniqueConstraint.png]]

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Reservation Service
    participant DB as Database
    C->>R: POST /v1/reservations (reservationID = X)
    R->>DB: INSERT reservation (PK = X)
    DB-->>R: success
    C->>R: POST /v1/reservations (reservationID = X, duplicate click)
    R->>DB: INSERT reservation (PK = X)
    DB-->>R: unique constraint violation -- rejected, no double booking
```

### Race condition: two users, one room left
![[Ch7-Fig11-RaceCondition.png]]

```mermaid
sequenceDiagram
    participant T1 as Transaction 1
    participant T2 as Transaction 2
    participant DB as Database (total_reserved=99, total_inventory=100)
    T2->>DB: check availability (99+1<=100) -> true
    T1->>DB: check availability (99+1<=100) -> true
    T1->>DB: reserve room, total_reserved=100, commit
    T2->>DB: reserve room (still sees 99, isolation), total_reserved=100, commit
    Note over DB: 101 rooms reserved out of 100 -- lost update
```

### Optimistic locking with a version number
![[Ch7-Fig13-OptimisticLocking.png]]

```mermaid
sequenceDiagram
    participant A as Client A
    participant B as Client B
    participant DB as Database (version=1)
    A->>DB: read row, version=1
    B->>DB: read row, version=1
    A->>DB: write, version 1->2 (succeeds)
    B->>DB: write, expects version 1->2 (fails: current version is already 2)
    B->>B: retry from read
```

### Caching layer over the inventory database
![[Ch7-Fig16-Caching.png]]

```mermaid
flowchart LR
    Client --> RS[Reservation Service]
    RS --> Cache[(Redis Inventory Cache, TTL+LRU)]
    Cache -.async via CDC/app code.-> DB[(Inventory DB, source of truth)]
    RS -->|final validation on write| DB
```

## Worked example
Trace a booking for the last standard room on June 1st at hotel 211:
1. `room_type_inventory` shows `(hotel_id=211, room_type_id=1001, date=2021-06-01, total_inventory=100, total_reserved=99)`.
2. User generates a client-side `reservationID` (say `U998877`) and views the confirmation page.
3. User clicks "Complete my booking." `POST /v1/reservations` with `reservationID=U998877, roomTypeID=1001, hotelID=211, roomCount=1`.
4. Reservation Service reads the cache first: `hotelID_roomTypeID_date → available_count`. Cache says 1 available — proceed.
5. Reservation Service attempts the database write: with **optimistic locking**, it reads the current version of that inventory row, computes `total_reserved + 1 <= 110% * total_inventory` (true: 100 ≤ 110), and writes `total_reserved=100` conditioned on the version being unchanged.
6. If a competing booking for the same room/date committed in between steps 4 and 5, the version check fails; this request retries from a fresh read — if there's truly no room left (even counting the 10% overbooking allowance), the retry's availability check now returns false and the user gets a clean "no rooms available" response.
7. On success, the `reservation` row is inserted with primary key `U998877` — if this exact request were somehow resubmitted (double-click), the insert would fail on the uniqueness constraint rather than creating a second booking.
8. Payment Service charges the customer and flips `reservation.status` from `pending` to `paid` (or `rejected` if payment fails).
9. The database write asynchronously propagates to the Redis cache (via CDC or app-triggered update) so the next read reflects `0` available.

## Real-world implementation guide
- A real booking.com/Expedia-scale implementation would likely combine **all three** concurrency techniques contextually: database constraints as a last-resort safety net (cheap insurance even when optimistic locking is the primary mechanism), optimistic locking for the hot path, and would reserve pessimistic locking only for rare, deliberately-serialized operations (e.g., an admin bulk-editing inventory for an entire hotel).
- For the cache layer, a real system would likely add a short **negative cache** or rate limit on the availability-check endpoint during a known high-contention event (e.g., a flash sale on a popular hotel) to avoid a thundering herd of optimistic-locking retries all colliding on the same row.
- Debezium + Kafka is a common concrete real-world CDC stack for propagating database changes to Redis, and is also directly reusable from [[Chapter 4 - Distributed Message Queue|Chapter 4]]'s Kafka material.

## What the source doesn't tell you (community research)
- **MySQL's `SELECT ... FOR UPDATE`** and its interaction with gap locks/next-key locking is more subtle than the simple row-lock model the chapter describes — under certain isolation levels it can lock *ranges*, not just existing rows, which matters for the exact deadlock risk the chapter warns about.
- **The Saga pattern** is extensively covered in Chris Richardson's *Microservices Patterns* and the `microservices.io` Saga pattern page — useful for implementation detail (orchestration vs. choreography-based sagas) the chapter only summarizes at a high level.
- Booking.com and Expedia-scale real systems generally go further than this chapter's Redis layer, often using dedicated inventory-management systems with their own consistency protocols (e.g., Expedia's EPS rate/availability caching architecture) — the chapter's design is a correct, simplified foundation, not literally how those companies' production systems work today.

## Deeper commentary
This chapter is a useful corrective to "always use microservices with per-service databases" advice: it explicitly chooses a **hybrid** architecture (one shared database for two closely-coupled services' data) and defends that choice on the grounds that the complexity of 2PC/Saga isn't worth it *for this problem*. That's a different kind of lesson than most of this book's chapters, which are mostly about picking the right component for a given scale. Here the lesson is about recognizing when textbook architectural purity (strict per-service database ownership) actively makes a problem harder to solve correctly, and when it's fine to violate the textbook rule on purpose, with the trade-off stated out loud.

## In your own words
*(Use this space to restate, in your own words, why the cache/database inconsistency in this chapter is safe to ignore, but the exactly-once problem in Chapter 6 was not.)*

## Practical takeaways
- [ ] When modeling a booking/reservation-style resource, check whether users reserve a *specific instance* (Airbnb-style) or a *category* (hotel room type) — this changes the schema fundamentally.
- [ ] An idempotency key on the client, enforced as a database primary key or unique constraint, is a simple, robust fix for duplicate-submission bugs.
- [ ] Choose locking strategy (pessimistic/optimistic/constraint) based on measured contention, not worst-case theoretical contention.
- [ ] A cache's staleness is safe exactly when a downstream authoritative check still gates every write — never let a cache alone be the final word on a scarce resource.
- [ ] Before reaching for 2PC or Saga to fix cross-service consistency, ask whether a pragmatic shared database for tightly-coupled services is simply the better trade-off.

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact (this chapter's natural candidate: a small simulator of the optimistic-locking retry storm under varying contention levels) — consider deciding this once for the whole book rather than per chapter.
- Worth a dedicated cross-chapter note comparing this chapter's optimistic-locking choice against Chapter 6's distributed-transaction choice, as two different answers to "how do I get correctness under concurrency," gated by contention level and cost-of-error?

## Practice
- [[Chapter 7 - Exercises]] / [[Chapter 7 - Exercises - Answers]]
- [[Chapter 7 - Quiz]] / [[Chapter 7 - Quiz - Answers]]
- [[Chapter 7 - First-Principles Assignments]] / [[Chapter 7 - First-Principles Assignments - Answers]]

## Video
- (Search: "hotel reservation system design interview" / "optimistic vs pessimistic locking database" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1–2. Microservice architecture benefits (general resources)
3. gRPC
4. Booking confirmation page screenshot source
5. Database transaction isolation levels
6. Pessimistic locking / concurrency control
7. Optimistic locking / concurrency control
8. Change Data Capture (CDC)
9. Debezium
10. Redis
11. Monolithic architecture
12. Two-phase commit (2PC)
13. Saga pattern

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The "does cache/database inconsistency actually matter?" aside is the chapter's sharpest moment — it's a rare case of a system design text explicitly arguing *against* over-engineering a consistency fix, by showing the inconsistency is harmless given where the real validation gate sits. That's a more transferable insight than any individual locking technique.

## Related
- [[Chapter 6 - Aggregate Ad Click Events]] — contrasting correctness-under-concurrency problem: exact counting at high throughput vs. race-condition avoidance at low throughput.
- [[Chapter 4 - Distributed Message Queue]] — CDC/Kafka as the real-world mechanism behind this chapter's async cache propagation.
- [[System Design Interview Volume 2 - Cheat Sheet]]
