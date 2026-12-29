---
title: "Chapter 7 - First-Principles Assignments"
chapter: 7
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/7]
---

See [[Chapter 7 - Hotel Reservation System]]. Answers: [[Chapter 7 - First-Principles Assignments - Answers]].

1. **Derive the lost-update race from isolation semantics alone.** Without looking at the chapter's walkthrough, derive from the definition of transaction isolation ("changes aren't visible to other transactions until committed") why two concurrent read-then-write transactions on the same row can both succeed even though, logically, only one should.
2. **Challenge the "optimistic locking is good here because contention is low" claim quantitatively.** Using the chapter's back-of-the-envelope numbers (~3 reservations/second across 5,000 hotels), estimate the actual probability that two bookings for the *same* room type at the *same* hotel on the *same* date collide within, say, a 1-second window, and use that to justify (or challenge) the optimistic-locking recommendation from first principles rather than from the book's assertion.
3. **Re-derive why the cache can be stale here but not in Chapter 6.** State, as a general principle (not specific to hotels or ads), the property a system must have for "the cache might be wrong, but it's fine" to be a true statement. Then check whether this chapter's design actually has that property, and whether Chapter 6's design did.
4. **Derive the idempotency-key mechanism from the problem alone.** Without the chapter's solution, start from "a client might send the exact same logical request twice" and derive, from scratch, what property an identifier would need to have (origin, uniqueness, when it's generated) to make deduplication possible using nothing but a uniqueness constraint.
5. **Question the 2PC-vs-shared-database trade-off.** The chapter picks a shared database over 2PC/Saga for this specific case. Derive, from first principles, the general condition (in terms of service coupling, transaction frequency, and failure cost) under which "just share a database" stops being the right trade-off and 2PC or Saga becomes necessary instead.
