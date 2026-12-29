---
title: "Lecture 1 — Exercises — Answers"
tags: [course-notes, databases, exercises]
---

# Lecture 1 — Exercises — Answers

Full worked explanations for [[Lecture 1 - Exercises]].

## 1. Flat-file failure modes in a real system
Example domain: a small inventory tracker storing `items.csv` and `orders.csv`.
- **No efficient lookup**: checking stock for one SKU means scanning the entire `items.csv` line by line. At 50 items this is invisible; at 500,000 items, every stock check becomes a multi-second linear scan — a direct, measurable latency bug that only appears at scale, exactly the kind of problem the lecture says "sucks" once the file grows.
- **No integrity guarantees**: an order line references an `item_id` that was later deleted from `items.csv` (no foreign-key enforcement). The order now silently points at nothing — a dangling reference that corrupts any report joining orders to items, discovered only when someone notices totals don't add up.
- **No concurrency control**: two warehouse terminals both decrement the same item's quantity at the same moment by appending competing writes to the file. Depending on OS-level file buffering, one decrement can be lost entirely — a classic lost-update race condition with no locking to prevent it.

## 2. Retrofitting a many-to-many relationship
A plausible real scenario: a "blog post → author" schema assumed one author per post (a simple `author_id` foreign key on `posts`). Once the product added co-authored posts, that assumption broke. Retrofitting requires: (1) creating a `post_authors` junction table with a composite `(post_id, author_id)` key, (2) backfilling it with one row per existing post/author pair, (3) migrating every piece of application code that read `posts.author_id` directly to instead join through the junction table, and (4) handling the transition period where both the old column and new table might temporarily coexist (a classic expand-migrate-contract migration). The risk is that step 3 is easy to miss in a large codebase — any forgotten direct read of the old column silently shows only the "first" author, a subtle correctness bug rather than a crash.

## 3. Select and projection, new analogies
- **σ (select)**: imagine a box of mixed laundry and you're pulling out only the red socks. You're not changing what a sock *looks like* — you're deciding which socks make it into your hand at all, based on a property (color) each sock already has.
- **π (projection)**: imagine you're filling out a shipping label from a customer's full account record. The account has name, address, phone, payment info, order history — but the label only needs name and address. You're not filtering out any *customers*; you're choosing which *fields* of each customer's record make it onto the output.
The key distinction exercise 3 is testing: select operates on *which rows* survive; projection operates on *which columns* (and in what derived form) appear in the output. They answer different questions ("which tuples?" vs. "which attributes of those tuples?").

## 4. Two valid orderings, same result
Query: "artists who have an album released in 1997." Using the worked example's schema (`artist`, `album`, `artist_album`):
- **Join-then-filter**: `σ_{year=1997}(artist ⋈ artist_album ⋈ album)` — join all three relations completely first, then filter the (potentially huge) combined result down to 1997.
- **Filter-then-join**: `artist ⋈ artist_album ⋈ (σ_{year=1997}(album))` — filter `album` down to just its 1997 rows first (a small relation), then join that small result against `artist_album` and `artist`.
Both produce the identical final set of tuples, because selection and join commute when the predicate only touches one of the two relations being joined. A real optimizer strongly prefers the filter-then-join ordering, because it minimizes the size of intermediate results flowing into the (typically most expensive) join step — exactly the "always think of extremes" heuristic from the lecture: with a million-row `album` table and only ten 1997 albums, filtering first means the join only ever has to consider those ten, not a million.

## 5. A legitimate counter-example to "always start with Postgres"
A realistic case where Postgres is the wrong day-one choice: a pure caching layer for session tokens with sub-millisecond read/write latency requirements and no need for joins, schemas, or durability beyond a short TTL. A key/value store (e.g., Redis) is the right fit because the workload has no relational structure to exploit (no joins, no multi-attribute queries) and Postgres's transactional/durability machinery (WAL, MVCC bookkeeping) adds overhead that buys nothing here. The requirement that actually rules out Postgres isn't vague "scale" — it's the *absence of relational structure in the access pattern itself*; Pavlo's own slide lists key/value as a legitimately simpler, different data model for exactly this reason, not an inferior one.

## 6. Why the gap exists, from first principles
Pick: **sorting**. A relation, by the relational model's own definition, is an *unordered set* of tuples — there is no notion of "first" or "next" tuple baked into what a relation fundamentally is, any more than the mathematical set {3, 1, 2} has an inherent order. Every one of the seven original operators (σ, π, ×, ⋈, ∪, ∩, −) takes relations as input and produces a relation as output, and a relation, by definition, carries no ordering information to preserve or produce. Sorting requires attaching a *sequence* to otherwise-unordered data — a fundamentally different kind of output than "a set of tuples matching some predicate." This is why SQL's `ORDER BY` is explicitly called out (in the community-research section of the main note) as controversial relative to strict relational theory: it imposes an ordering on something the model defines as inherently orderless. The boundary this reveals: anywhere SQL needs "sequence-aware" semantics (sorting, `ROW_NUMBER()`, running totals via window functions), it is, by construction, stepping outside what the original seven set-theoretic operators can express — these are all later, pragmatic extensions, not derivable from the base algebra.
