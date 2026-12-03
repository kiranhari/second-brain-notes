---
title: "Chapter 13 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 13
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 13 - Quiz

Multiple choice. No answers here, check [[Chapter 13 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 13 - A Philosophy of Streaming Systems]].

## Medium

**M1.** Per the chapter, why do most real applications end up combining several specialized data systems?
A. Because every database vendor requires it by license
B. Because no single tool is well suited to every access pattern an application needs
C. Because regulations require redundant storage
D. Because batch processing is being phased out

**M2.** What is a system of record, per the chapter's framing?
A. Any database that supports SQL
B. The single authoritative source that all derived data systems trace back to
C. A backup copy of a production database
D. A read replica used only for analytics

**M3.** What does the kappa architecture do differently from the lambda architecture?
A. It runs batch and stream computations through the same engine instead of maintaining two separate pipelines
B. It eliminates the need for event logs entirely
C. It only supports batch processing, not streaming
D. It requires distributed transactions for every write

**M4.** Per the chapter, what is the difference between a federated database and an unbundled database?
A. Federated databases unify reads across systems; unbundled databases unify writes across systems
B. They are two names for the exact same approach
C. Federated databases only work with NoSQL systems
D. Unbundled databases require a single integrated vendor

**M5.** What is the end-to-end argument, per the chapter?
A. A function can only be completely and correctly implemented with the cooperation of the application at the true endpoints of communication
B. All network protocols should avoid encryption
C. Databases should never use transactions
D. Only the database layer can guarantee correctness

**M6.** Per the chapter, what is the key difference between timeliness and integrity?
A. Timeliness violations are permanent; integrity violations self-correct over time
B. Timeliness violations are temporary and self-correcting; integrity violations are permanent until explicitly repaired
C. They are the same property under two different names
D. Integrity only applies to financial systems

## Hard

**H1.** Per the chapter, why can't two-phase commit, by itself, prevent a user from submitting a duplicate request after an HTTP timeout?
A. Because 2PC only works with a single participant
B. Because 2PC operates between the database and its coordinator, not between the end-user's client and the server, so it cannot see a browser-level retry
C. Because 2PC does not use a transaction coordinator
D. Because HTTP does not support POST requests

**H2.** Per the chapter's multishard payment example (Figure 13-2), where does atomicity actually come from, if not from a cross-shard transaction?
A. From the single, ordinary atomic act of appending the original request to one log shard
B. From a two-phase commit across all three account shards
C. From a distributed lock held across all three shards
D. From running all three account processors on the same machine

**H3.** Per the chapter, why does enforcing a strict uniqueness constraint in a distributed setting require consensus?
A. Because uniqueness constraints are optional in SQL
B. Because when several concurrent requests claim the same value, something must decide which one is accepted and which are rejected, which is exactly the consensus problem
C. Because uniqueness constraints only apply to single-node databases
D. Because consensus is only needed for deleting data, not inserting it

**H4.** Per the chapter, why is a compensating transaction an acceptable strategy for many real business constraints?
A. Because it eliminates the need for integrity entirely
B. Because the cost of occasionally apologizing and fixing up a violation (a refund, a discount) is often cheaper than the cost of synchronous coordination to prevent it every time
C. Because compensating transactions are required by law
D. Because compensating transactions only apply to airlines

**H5.** Per the chapter, why does the book recommend auditing even mature, well-tested databases rather than trusting their guarantees blindly?
A. Because all databases are equally unreliable
B. Because even widely-used databases like MySQL and PostgreSQL have had real, documented bugs affecting uniqueness constraints and isolation guarantees
C. Because auditing replaces the need for backups
D. Because auditing is required by GDPR for all systems

## Very Hard

**V1.** Per the chapter, why does logging read requests as events (not just writes) potentially help track causal dependencies and data provenance?
A. Because it lets you reconstruct exactly what a user saw before making a decision that was influenced by that information
B. Because reads are always more important to audit than writes
C. Because read events are smaller than write events
D. Because logging reads eliminates the need to log writes

**V2.** Per the chapter, why can a notification service incorrectly notify an ex-partner about a rude message, even if both the unfriend event and the message-send event are each individually processed correctly?
A. Because notification services are inherently unreliable
B. Because the causal dependency between the unfriend event and the message-send event can be lost if the two live in separately-ordered systems, letting the message be processed before the unfriend event despite happening after it in reality
C. Because messages and friend lists must always be stored in the same database
D. Because this problem only occurs with synchronous APIs, never with streams

**V3.** Per the chapter's own framing, why does the "separation of Church and state" joke capture something real about modern application architecture?
A. Because it means databases should never be used for religious applications
B. Because it reflects a genuine architectural trend of keeping stateless application logic (reflecting the lambda calculus's lack of mutable state) separate from stateful databases, rather than embedding application code inside the database itself
C. Because Alonzo Church designed the first database
D. Because it refers to a specific database product named "Church"
