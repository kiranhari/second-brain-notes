---
title: "Lecture 1 - First-Principles Assignments"
tags: [practice, first-principles, cmu-adb, lecture1]
---

# Lecture 1 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 1 - First-Principles Assignments - Answers]].

## Assignment 1 — "Shared-disk architecture won because it's the better design"
Claim to interrogate: **"Modern OLAP systems converged on shared-disk/shared-storage architecture because it is the objectively better design for analytical workloads."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about compute/storage scaling, durability, and cost that would have to hold for this claim to be true as stated.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology.
5. Find the boundary — describe a realistic workload or situation where this claim would not hold, i.e., where shared-nothing would still be the better choice.

## Assignment 2 — "A Lakehouse is strictly better than a data warehouse"
Claim to interrogate: **"Since a Lakehouse gives you open formats, flexible ingestion, and catalog automation, it's strictly an upgrade over a traditional managed data warehouse."**
1. Restate this claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about what a catalog actually guarantees, and what "flexible ingestion" actually costs later in a pipeline, that this claim quietly relies on.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — name a realistic organizational situation where a traditional managed warehouse would clearly be the simpler, better choice.

## Assignment 3 — "The catalog is just bookkeeping"
Claim to interrogate: **"The catalog is a simple metadata-tracking component — it just records where files are and what's in them."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what happens when two different components read or write catalog state at the same time, or when a scaling event is in progress).
3. Identify the ground truths about transactionality, fault tolerance, and concurrent access that a catalog actually needs, per the lecture's Snowflake/FoundationDB example.
4. Rebuild the argument in your own words.
5. Find the boundary — describe a specific scenario where treating the catalog as "just bookkeeping" (e.g., a simple unsynchronized key-value store with no transactional guarantees) would produce a real correctness bug.

## Assignment 4 — "Predicate pushdown to the storage layer is always a win"
Claim to interrogate: **"If your object store supports predicate pushdown (like S3 Select), you should always use it, since it reduces the amount of data transferred."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about *what* determines pushdown's actual cost-effectiveness (hint: think about how many times the same underlying data block gets touched, by how many different queries, with how many different filters).
4. Rebuild the argument from that ground truth.
5. Find the boundary — describe a specific access pattern where always pushing down the predicate would be worse than fetching once and caching locally.

## Assignment 5 — "Persistent data and intermediate data can be treated the same way"
Claim to interrogate: **"Since both persistent data and intermediate query results are just 'data the system produces,' it's simplest to apply the same durability and storage policy to both."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truths about what differs between data that must survive a query (persistent) and data that only needs to survive for the query's own lifetime (intermediate).
4. Rebuild the argument in your own words.
5. Find the boundary — describe one concrete failure mode from over-applying durability to intermediate data, and one from under-applying it to persistent data.
