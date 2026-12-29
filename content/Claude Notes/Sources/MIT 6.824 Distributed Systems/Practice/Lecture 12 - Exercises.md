---
title: "Lecture 12 - Exercises"
tags: [book-notes, practice, mit-6824, lecture12]
---

# Lecture 12 — Exercises

Applied, open-ended questions on distributed transactions, two-phase locking, and two-phase commit. See [[Lecture 12 - Distributed Transactions]] for the full note. Answers: [[Lecture 12 - Exercises - Answers]].

1. **Serializability check.** Two transactions run against `x=5, y=5`: T1 does `x = x*2; y = y*2` then ends. T2 does `tmp = x; print(tmp + y)` then ends. List every legal (serializable) output T2 could print, and explain how you derived each one.

2. **Trace an illegal interleaving.** Using the same T1/T2 from question 1, describe a specific interleaving of their operations that would produce a result **not** in your list from question 1 — be precise about the exact order of individual reads/writes — and explain why it breaks serializability.

3. **Design a 2PL schedule.** You have three records `a, b, c` and two transactions: T1 needs `a` then `b`; T2 needs `b` then `c`. Walk through, step by step, how two-phase locking would resolve a conflict if both transactions start at roughly the same time and both want `b`. Does this scenario risk deadlock? Why or why not?

4. **Design a deadlocking schedule.** Now change T2 so that it needs `c` then `a` (instead of `b` then `c`), while T1 still needs `a` then `b`. Show how, under 2PL, these two transactions could deadlock. What are the two realistic ways a real database would detect and resolve this?

5. **Walk through 2PC with a late crash.** A coordinator runs 2PC over participants A, B, C for some transaction. A and B reply yes. C is slow; the coordinator's prepare message to C is still in flight when C's machine loses power for 30 seconds and then reboots. Trace what C does on reboot, what message(s) get exchanged afterward, and what the final outcome is. Does this scenario ever force A or B to block? Why or why not?

6. **Design for the "must block" window.** Suppose you're building a payments system that cannot tolerate indefinite blocking (e.g. a card-present point-of-sale terminal that must respond to the customer within 3 seconds). Explain, concretely, what you would have to give up (in terms of guarantees from this lecture) to avoid ever entering 2PC's blocking window, and sketch (in a few sentences) one alternative design that makes that tradeoff explicit.
