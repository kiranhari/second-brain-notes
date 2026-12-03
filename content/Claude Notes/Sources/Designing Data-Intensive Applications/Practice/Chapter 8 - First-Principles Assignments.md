---
title: "Chapter 8 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 8
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 8 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 8 - Transactions]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 8 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "ACID means your data is safe"

State the precise claim each of the four ACID letters actually makes, separately. Then identify which letters are enforceable mechanisms the database can guarantee on its own, and which letter depends on information only the application has. Name one concrete scenario (not from the book) where a fully ACID-compliant database still allows a business-logic invariant to break.

## Assignment 2 - Decompose: "Snapshot isolation is good enough for most applications"

Derive, from first principles, exactly what snapshot isolation guarantees (in terms of what a transaction can and cannot see) and what it does not guarantee (in terms of what combinations of writes can occur). Then state the precise boundary condition, in terms of how many objects an invariant spans, that determines whether snapshot isolation is sufficient for a given application rule.

## Assignment 3 - Decompose: "Two-phase commit guarantees atomicity across nodes"

2PC is often described as simply guaranteeing atomic commit. Break down the two specific, separate promises the protocol relies on (the participant's vote, and the coordinator's decision), and explain, strictly from those two promises alone, why a coordinator crash at the wrong moment produces a state where a participant can do nothing but wait. Then identify the minimal change to the protocol (not necessarily realistic to implement) that would let an in-doubt participant resolve its own fate without waiting for the coordinator.

## Assignment 4 - Decompose: "Optimistic concurrency control (SSI) is strictly better than pessimistic (2PL)"

This is a common oversimplification. Restate the actual trade-off using only general concepts (wasted work, blocking, contention), without naming SSI or 2PL specifically. Then derive the contention threshold, in your own words, past which the "optimistic is better" claim flips, and explain why that threshold exists.
