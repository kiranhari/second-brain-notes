---
title: "Designing Data-Intensive Applications - MOC"
book: "Designing Data-Intensive Applications, 2nd Edition"
author: "Martin Kleppmann & Chris Riccomini"
tags: [book-notes, moc, ddia]
status: complete
---

# Designing Data-Intensive Applications — Map of Content

A map of every chapter note, worked example, and practice artifact built from this book. Start here if you've just arrived, or use this as your navigation hub while studying.

> [!tip] New to backend & distributed systems? Start with these two beginner guides first
> - [[00 - Amateur's Foundation & Mental Models]] — hardware/network speeds, core CS terms, and 3 end-to-end system walkthroughs tying all 14 chapters together.
> - [[Where Does This Go - Quick Reference]] — "Which database, storage engine, replication mode, or isolation level should I pick?" decision tables.

## The chapters

| # | Chapter | One-line description |
|---|---|---|
| 1 | [[Chapter 1 - Trade-Offs in Data Systems Architecture]] | OLTP vs. OLAP, cloud vs. self-hosting, distributed vs. single-node, and the trade-offs behind every architectural choice |
| 2 | [[Chapter 2 - Defining Nonfunctional Requirements]] | Latency/percentiles, reliability, scalability, and maintainability as the vocabulary for "what does good actually mean" |
| 3 | [[Chapter 3 - Data Models and Query Languages]] | Relational, document, and graph models; SQL, Cypher, SPARQL, Datalog, GraphQL; event sourcing and DataFrames |
| 4 | [[Chapter 4 - Storage and Retrieval]] | LSM-trees vs. B-trees for OLTP, column-oriented storage for analytics, full-text and vector indexes |
| 5 | [[Chapter 5 - Encoding and Evolution]] | Protobuf/Avro/JSON schema evolution, and how data flows between databases, services, and event streams |
| 6 | [[Chapter 6 - Replication]] | Single-leader, multi-leader, and leaderless replication; replication lag; conflict resolution; sync engines |
| 7 | [[Chapter 7 - Sharding]] | Key-range vs. hash sharding, rebalancing, request routing, local vs. global secondary indexes |
| 8 | [[Chapter 8 - Transactions]] | ACID, weak isolation levels, write skew, serializability, and distributed transactions (2PC) |
| 9 | [[Chapter 9 - The Trouble with Distributed Systems]] | Unreliable networks and clocks, process pauses, fencing tokens, system models, safety vs. liveness |
| 10 | [[Chapter 10 - Consistency and Consensus]] | Linearizability, logical clocks, and consensus as the mechanism that makes strong consistency fault-tolerant |
| 11 | [[Chapter 11 - Batch Processing]] | Unix pipelines to MapReduce to dataflow engines; the shuffle algorithm; distributed joins |
| 12 | [[Chapter 12 - Stream Processing]] | Message brokers, log-based brokers, change data capture, stream joins, windowing, exactly-once semantics |
| 13 | [[Chapter 13 - A Philosophy of Streaming Systems]] | Unbundling databases, dataflow-centric application design, the end-to-end argument, timeliness vs. integrity |
| 14 | [[Chapter 14 - Doing the Right Thing]] | Algorithmic bias, feedback loops, surveillance, privacy as a decision right, and engineers' ethical responsibility |

## How the chapters build on each other

```mermaid
flowchart TD
    C1["Ch.1 Architecture\ntrade-offs"] --> C2["Ch.2 Nonfunctional\nrequirements"]
    C2 --> C3["Ch.3 Data models\n& query languages"]
    C3 --> C4["Ch.4 Storage\n& retrieval"]
    C4 --> C5["Ch.5 Encoding\n& evolution"]
    C5 --> C6["Ch.6 Replication"]
    C6 --> C7["Ch.7 Sharding"]
    C6 --> C8["Ch.8 Transactions"]
    C7 --> C8
    C8 --> C9["Ch.9 Distributed\nsystems trouble"]
    C9 --> C10["Ch.10 Consistency\n& consensus"]
    C10 --> C11["Ch.11 Batch\nprocessing"]
    C11 --> C12["Ch.12 Stream\nprocessing"]
    C6 --> C12
    C12 --> C13["Ch.13 Streaming\nphilosophy"]
    C8 --> C13
    C10 --> C13
    C13 --> C14["Ch.14 Doing the\nright thing"]

    style C1 fill:#e8f4fd
    style C6 fill:#fff4e6
    style C9 fill:#fde8e8
    style C13 fill:#e8fde8
```

Real dependencies worth noticing: Chapter 8's distributed transactions (2PC) directly reuse Chapter 6's replication concepts and reappear in Chapter 13's correctness discussion. Chapter 9's network/clock unreliability is the foundation Chapter 10's consensus algorithms are built to survive. Chapter 12's CDC is the mechanism Chapter 13's entire "unbundling databases" philosophy depends on. Chapter 7's sharding and Chapter 10's consensus both reappear as building blocks inside Chapter 13's multishard payment example.

## Vault structure this book produced

```
Claude Notes/Sources/Designing Data-Intensive Applications/
  Chapter 1 - Trade-Offs in Data Systems Architecture.md
  Chapter 2 - Defining Nonfunctional Requirements.md
  Chapter 3 - Data Models and Query Languages.md
  Chapter 4 - Storage and Retrieval.md
  Chapter 5 - Encoding and Evolution.md
  Chapter 6 - Replication.md
  Chapter 7 - Sharding.md
  Chapter 8 - Transactions.md
  Chapter 9 - The Trouble with Distributed Systems.md
  Chapter 10 - Consistency and Consensus.md
  Chapter 11 - Batch Processing.md
  Chapter 12 - Stream Processing.md
  Chapter 13 - A Philosophy of Streaming Systems.md
  Chapter 14 - Doing the Right Thing.md
  Designing Data-Intensive Applications - MOC.md          ← this file
  Designing Data-Intensive Applications - Cheat Sheet.md   ← one-page lookup per chapter
  Designing Data-Intensive Applications - Links.md         ← every external source used, by chapter
  Designing Data-Intensive Applications - Canvas.canvas    ← visual board of chapters + themes
  Examples/                                                ← verified, runnable worked examples (one+ per chapter)
  Flashcards/
    Designing Data-Intensive Applications - Flashcards.md  ← one running spaced-repetition deck
  Practice/
    Chapter N - Exercises.md / - Exercises - Answers.md
    Chapter N - Quiz.md / - Quiz - Answers.md
    Chapter N - First-Principles Assignments.md / - Answers.md
  Images/                                                  ← original book figures, extracted and cropped
```

## Recurring themes across the book

- **The same trade-off keeps reappearing in different costumes.** Percentile-vs-mean (Ch. 2), OLTP-vs-OLAP (Ch. 1), timeliness-vs-integrity (Ch. 13) are all instances of the same deeper pattern: a single summary number or guarantee hides exactly the information that matters for the decision you actually need to make.
- **Determinism is quietly one of the most powerful ideas in the book.** It underlies event sourcing (Ch. 3), state machine replication (Ch. 10), deterministic simulation testing (Ch. 9), and the multishard payment construction (Ch. 13) — a recurring technique for making fault tolerance tractable.
- **"Don't build for scale you don't have yet" recurs explicitly.** Cloud vs. self-host (Ch. 1), premature optimization in sharding (Ch. 7), and "unbundling only pays off once no single tool suffices" (Ch. 13) are all the same caution stated in different contexts.
- **Asynchrony keeps winning over synchronous coordination, deliberately.** Replication lag (Ch. 6) buys availability; log-based CDC (Ch. 12) buys loose coupling over distributed transactions; coordination-avoiding systems (Ch. 13) buy integrity without timeliness.

## Running trackers & guides

- [[00 - Amateur's Foundation & Mental Models]] — hardware/network intuition + 3 real-world end-to-end walkthroughs
- [[Walkthrough - Social Media App Architecture]] — step-by-step deep dive tracing all 14 chapters in one real app
- [[Where Does This Go - Quick Reference]] — architecture decision tables across all 14 chapters
- [[Designing Data-Intensive Applications - Cheat Sheet]] — one-page term lookup and "if you're trying to..." table, per chapter
- [[Designing Data-Intensive Applications - Links]] — every external source researched or cited while building these notes, organized by chapter
- [[Designing Data-Intensive Applications - Flashcards|Flashcards]] — the full spaced-repetition deck, one section per chapter
- [[Designing Data-Intensive Applications - Canvas|Canvas]] — a visual board connecting chapters, themes, and worked examples

## Open questions carried across chapters

- Where does your own system currently rely on a dual-write pattern (Ch. 12/13) that a CDC-based architecture would make safer?
- Which of your own data stores lack a clear appeal path for an automated decision (Ch. 14)?
- Have you verified, for any system you operate, which isolation level (Ch. 8) and consistency model (Ch. 10) it actually provides, versus what you assumed?

## What's next

The [[Designing Data-Intensive Applications - Study Plan|Study Plan]] (built after a short check-in on your goal, timeline, available time, prior familiarity, and review intensity) will sequence a path through all of this material suited to your own pace.
