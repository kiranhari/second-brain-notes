---
title: "Chapter 6 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, first-principles, assignments, ddia]
status: done
---

# Chapter 6 - First-Principles Assignments

Derive these yourself before checking [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - First-Principles Assignments - Answers]]. Chapter note: [[Chapter 6 - Replication]].

## Assignment 1 - "Last write wins achieves consistency at the cost of data loss"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying fact about what a timestamp can and cannot tell you that would have to be true for this claim to hold.
4. Rebuild the argument in your own words, without using the words "concurrent" or "timestamp."
5. Find one realistic situation where LWW genuinely causes no data loss at all.

## Assignment 2 - "A leaderless system's resilience comes from not distinguishing the normal case from the failure case"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying difference between a leaderless system's normal-case code path and a single-leader system's failure-case code path that would have to be true for this claim to hold.
4. Rebuild the argument in your own words.
5. Find one realistic situation where a leaderless system's performance would actually suffer noticeably from a gray failure, despite this general resilience claim.

## Assignment 3 - "Multi-leader replication cannot enforce cross-record invariants like global uniqueness"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying fact about independent leaders and asynchronous replication that would have to be true for this claim to hold.
4. Rebuild the argument in your own words.
5. Find a realistic workaround that would let a multi-leader system still enforce something resembling uniqueness, even if imperfectly, and name its limitation.
