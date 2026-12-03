---
title: "Chapter 13 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 13
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 13 - Exercises

Work through these before checking [[Chapter 13 - Exercises - Answers]]. Chapter note: [[Chapter 13 - A Philosophy of Streaming Systems]].

1. Explain why funneling all writes through a single system of record, and deriving every other system from it via CDC, avoids the dual-write race condition from Chapter 12.

2. Explain why constructing a single totally ordered event log becomes impractical as a system scales, naming at least two of the chapter's own named limitations.

3. Explain the difference between a federated database (polystore) and an unbundled database, and explain which problem (reads or writes) each one actually solves.

4. A web form's HTTP POST times out, and the user manually resubmits it. Explain why TCP's own duplicate suppression, and even two-phase commit, cannot prevent this from being processed twice, and explain the chapter's actual fix.

5. Explain the difference between timeliness and integrity, and explain why a credit card statement showing a transaction a day late is a timeliness issue while a miscounted statement total is an integrity issue.

6. Explain what a compensating transaction is, and explain why airlines overbooking flights is an example of deliberately trading timeliness for availability while still preserving integrity.
