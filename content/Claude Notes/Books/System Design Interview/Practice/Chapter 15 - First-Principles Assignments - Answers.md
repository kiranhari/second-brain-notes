---
title: "Chapter 15 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 15 first-principles assignments — answers

Assignments: [[Chapter 15 - First-Principles Assignments]].

## Assignment 1: block-level storage

1. **Restated claim:** Tracking a file as a set of smaller, independently identifiable pieces, instead of one single object, lets you update and store it more efficiently.
2. **Assumption:** Most real-world edits to a file change only a small fraction of its total content, rather than rewriting the entire file from scratch each time.
3. **Ground truths needed:** A cryptographic hash can reliably detect whether a given piece of content already exists somewhere, with a vanishingly small chance of a false match; most edit operations (text changes, minor corrections) are localized rather than global; and network bandwidth, not local computation, is usually the scarcer resource being optimized for.
4. **Rebuilt argument:** If you can identify exactly which small pieces of a big thing changed, and prove that the unchanged pieces are truly identical to what you already have stored, you only need to move the pieces that actually changed, saving the cost of moving everything else all over again.
5. **Boundary:** A file type where edits routinely touch the entire file rather than a small region would gain little, for example a video file re-encoded at a different bitrate (every byte effectively changes, even though the content is "the same video"), or a compressed archive where even a tiny content change can shift every subsequent byte in the compressed stream. In both cases, block-level hashing would find almost no blocks in common between versions, giving nearly none of delta sync's usual benefit.

## Assignment 2: relational database for strong consistency

1. **Restated claim:** For a system that cannot tolerate different users seeing different states of the same data, a database that natively guarantees all-or-nothing, isolated, durable transactions solves the hardest part of that problem for free.
2. **Assumption:** The specific kind of consistency this system needs (every client eventually, and quickly, sees the same single current state) is the kind ACID's "Consistency" and "Isolation" guarantees actually address, rather than some other kind of consistency ACID does not cover.
3. **Ground truths needed:** A transaction either fully completes or fully fails, with no partial, visible intermediate state (atomicity); concurrent transactions do not interfere with each other's correctness (isolation); and once committed, data survives failures (durability). Together these mean a client reading data after a write either sees the old value or the fully-completed new value, never something in between.
4. **Rebuilt argument:** If every change to shared data either fully happens or fully doesn't, with no observer ever catching it halfway done, and committed changes cannot later vanish, then you get a single, trustworthy, current state for free, exactly the property "strong consistency" is asking for here, without having to build that guarantee yourself.
5. **Boundary:** ACID guarantees consistency within one database's transactions, but says nothing about keeping a separate cache in sync with that database, or keeping multiple geographically distributed database replicas instantly in sync with each other. The chapter's own cache-invalidation requirement ("invalidate caches on every database write") exists precisely because ACID alone does not extend its guarantee to a cache sitting outside the database; that has to be engineered separately, on top of ACID, not as a free consequence of it.

## Assignment 3: the sync-conflict rule

1. **Restated claim:** Letting whichever edit reaches the server first simply win, and showing the loser both copies to sort out manually, is good enough conflict handling for this system.
2. **Assumption:** Two different people editing the exact same file within the same short window is a rare event, not something that happens on most files, most of the time.
3. **Ground truth:** In typical personal and small-team file storage usage, most files are edited by one person at a time, and genuine simultaneous edits to the identical file are infrequent enough that a simple, occasionally-manual resolution process imposes acceptable friction on users overall.
4. **Rebuilt argument:** If true collisions are rare, it is fine for the system to handle them in a slightly clunky, manual way, because most users will almost never actually encounter one; optimizing heavily for a rare case would cost more in complexity than it would save in friction.
5. **Boundary:** Once a file is being edited by the same small group of people with high enough frequency that two edits regularly land within the same short window, for example several people actively drafting the same document together in real time, the "rare event, handle it manually" assumption breaks down; conflicts stop being an occasional annoyance and become a constant, disruptive part of the normal workflow, which is exactly the point at which the book says you need Google Docs-style real-time collaborative editing (operational transformation or CRDTs) instead of this chapter's simpler rule.
