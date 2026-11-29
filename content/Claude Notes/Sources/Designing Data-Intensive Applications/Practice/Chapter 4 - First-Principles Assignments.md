---
title: "Chapter 4 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, first-principles, assignments, ddia]
status: done
---

# Chapter 4 - First-Principles Assignments

Derive these yourself before checking [[Chapter 4 - First-Principles Assignments - Answers]]. Chapter note: [[Chapter 4 - Storage and Retrieval]].

## Assignment 1 - "LSM-trees suit write-heavy workloads, B-trees suit read-heavy workloads"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying physical disk-I/O fact that would have to be true for this claim to hold.
4. Rebuild the argument in your own words, without using the words "LSM" or "B-tree."
5. Find one realistic situation where this rule of thumb would give the wrong recommendation.

## Assignment 2 - "Column-oriented storage helps analytics because queries only touch a few columns"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying fact about disk I/O cost that would have to be true for this claim to hold.
4. Rebuild the argument in your own words.
5. Find one realistic workload where column-oriented storage would NOT help, despite being an analytical-sounding use case.

## Assignment 3 - "A Bloom filter's false positives are harmless in an LSM storage engine"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying mechanism (about what happens after a "probably present" result) that would have to hold for this claim to be true.
4. Rebuild the argument in your own words.
5. Find a context (not necessarily inside an LSM-tree) where a false positive from a similar probabilistic check would NOT be harmless, to sharpen the boundary of this claim.
