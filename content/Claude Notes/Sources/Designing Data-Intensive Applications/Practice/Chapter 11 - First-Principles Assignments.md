---
title: "Chapter 11 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 11 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 11 - Batch Processing]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 11 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "Batch jobs are safe because they don't mutate data"

State precisely what "immutable input, regenerated output" actually buys a system, in terms of what kinds of errors it does and does not protect against. Then construct one example (not from the book) of a batch pipeline bug that human fault tolerance does *not* protect against, and explain exactly why it falls outside that property's scope.

## Assignment 2 - Decompose: "Sorting is the universal mechanism for grouping and joining"

Derive from first principles why sorting, specifically, is what makes distributed grouping and joining tractable (rather than, say, just hashing alone). Explain what property of a sorted sequence a reducer actually depends on, and identify the single structural reason this property lets a reducer avoid ever needing random access or unbounded memory.

## Assignment 3 - Decompose: "MapReduce is obsolete"

Separate the claim into the part that is true and the part that is misleading. Identify specifically which component of MapReduce (the algorithm vs. the execution strategy) actually became obsolete, and explain, using the chapter's own description of dataflow engines, which parts were kept rather than replaced.

## Assignment 4 - Decompose: "Streaming the output fixes the problems with writing directly to a database"

This is a common oversimplification. Enumerate the three distinct problems the chapter names with direct per-record database writes from a batch job, and determine, one by one, which of the three a Kafka-style streaming handoff actually solves versus which one still requires an additional, separate mechanism (and name that mechanism).
