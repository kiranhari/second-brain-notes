---
title: "Chapter 8 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 8
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 8 - Exercises

Work through these before checking [[Chapter 8 - Exercises - Answers]]. Chapter note: [[Chapter 8 - Transactions]].

1. A team claims their database is "ACID compliant" and treats that as proof their application data can never become logically inconsistent. Explain, using the chapter's own breakdown of the four ACID letters, why this claim does not guarantee what they think it guarantees.

2. Explain the difference between a dirty write and a lost update, using the car-sale example (Figure 8-5) and the counter-increment example (Figure 8-1) respectively.

3. A banking app lets a user view their account balances. Under snapshot isolation, a user transferring money between their own two accounts can briefly see a total that is $100 short. Explain why this happens, why snapshot isolation does not consider it a bug, and name two real use cases where this kind of inconsistency is not tolerable.

4. A meeting-room booking system checks for overlapping bookings before inserting a new one, all within a single transaction under snapshot isolation. Explain why two concurrent bookings can still both succeed, and explain why `SELECT FOR UPDATE` cannot fix this particular case the way it fixes the on-call doctors example.

5. Compare two-phase locking (2PL) and serializable snapshot isolation (SSI) along the pessimistic-versus-optimistic axis. Explain what each approach does when it detects a potential conflict, and explain why SSI tends to perform better under low contention but worse under high contention.

6. A distributed transaction's coordinator crashes after a participant has voted "yes" to a prepare request but before the participant receives the final commit/abort decision. Explain exactly why that participant cannot safely decide on its own what to do, and explain what it must do instead.
