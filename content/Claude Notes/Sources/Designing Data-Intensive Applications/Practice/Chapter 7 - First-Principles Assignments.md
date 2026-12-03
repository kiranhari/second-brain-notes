---
title: "Chapter 7 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 7 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 7 - Sharding]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 7 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "Consistent hashing distributes load evenly"

Many engineers treat consistent hashing as a solution to the hot-shard problem. State the precise claim consistent hashing actually makes. Then identify the specific, narrower guarantee it provides, the exact thing it does not guarantee, and name one real scenario (not from the book) where the gap between those two things would cause an outage.

## Assignment 2 - Decompose: "Fixed shard count solves rebalancing"

The chapter presents fixed shard count as the fix for the `hash(key) % N` rebalancing problem. Break down what "rebalancing" actually costs a system (name the resources involved), explain precisely which of those costs the fixed-shard approach removes and which it does not, and state the boundary condition under which fixed shards stop helping (think about what happens as node count approaches shard count).

## Assignment 3 - Decompose: "Local vs. global secondary indexes is a read/write trade-off"

This trade-off is often stated as a slogan. Derive it from first principles instead: starting only from the fact that a shard owns a contiguous or hashed subset of records, explain step by step why a local index write stays single-shard while a global index write does not, and why a local index read must fan out while a global index read does not. Then state what would have to be true of the query pattern for this trade-off to favor one approach so strongly that the other is never worth considering.

## Assignment 4 - Decompose: "Automatic rebalancing plus automatic failure detection risks cascading failure"

This is a claim about feedback loops, not just about sharding. Restate it using only general systems-engineering vocabulary (feedback loop, false positive, load transfer), without the word "shard." Then identify the minimal set of conditions required for the cascade to actually occur, and explain why removing any one of those conditions breaks the cascade.
