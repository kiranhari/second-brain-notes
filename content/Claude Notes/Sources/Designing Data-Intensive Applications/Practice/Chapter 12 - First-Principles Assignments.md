---
title: "Chapter 12 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 12 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 12 - Stream Processing]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 12 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "A database and an event log are two views of the same thing"

State precisely what the book means by application state being the "integral" of an event stream, and a changelog being its "derivative." Then identify the one specific condition (about what information a database actually retains) under which this equivalence genuinely holds, and construct one example where it breaks down.

## Assignment 2 - Decompose: "Exactly-once semantics"

Restate, without using the words "exactly-once" or "effectively-once," what guarantee is actually being provided when a stream processor claims this property. Then identify the two structurally different mechanisms the chapter names for achieving it (one for effects that stay inside the framework, one for effects that cross its boundary), and explain why the second mechanism cannot simply reuse the first.

## Assignment 3 - Decompose: "CDC makes the database a single leader"

Unpack this claim using only the vocabulary of Chapter 6's replication concepts (leader, follower, replication log), without naming "CDC" itself. Explain precisely which property of a single-leader system CDC is borrowing, and why that same property is unavailable when two systems (a database and a search index) each have their own independent leader.

## Assignment 4 - Decompose: "Event time is more correct than processing time"

This framing is often stated as an absolute rule. Derive from first principles the one condition under which processing time and event time produce identical results (so the distinction wouldn't actually matter), and then explain precisely why real systems can essentially never guarantee that condition holds, tying your answer back to the network-delay reasoning from Chapter 9.
