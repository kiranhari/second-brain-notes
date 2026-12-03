---
title: "Chapter 6 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 6 - Exercises

Work through these before checking [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Exercises - Answers]]. Chapter note: [[Chapter 6 - Replication]].

1. A social app lets users post comments, and uses single-leader replication with asynchronous followers for read scaling. A user posts a comment, then immediately refreshes the page and doesn't see it. Name the consistency guarantee missing here, and describe one concrete fix.

2. Explain why synchronous replication to all followers is impractical at scale, tracing through what happens when just one follower becomes slow or unavailable.

3. A multi-leader database has leaders in the US and the EU. A user in the US changes their username, and at nearly the same time, a different process in the EU changes the same user's username to something else. Explain why this is a conflict, and explain what "last write wins" actually does to resolve it.

4. A leaderless datastore has n=5, w=3, r=2. Check whether this configuration guarantees that reads always see the latest write, and explain your reasoning using the chapter's own quorum condition.

5. Explain the difference between read repair, hinted handoff, and anti-entropy as three ways a leaderless datastore catches a recovering replica back up.

6. Two users concurrently edit the same shared to-do list offline on a sync engine: one deletes "buy milk," the other, unaware, doesn't touch it. Explain why a naive "merge by taking the union of all items" strategy could cause the Amazon shopping cart bug, and explain how CRDT-style tracking of deletions avoids it.
