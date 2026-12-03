---
title: "Database Internals - MOC"
tags: [moc, book-notes, databases]
---

# Database Internals — Map of Content

*Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). A two-part technical reference: **Part I** builds a single-node storage engine from first principles (B-Trees through LSM Trees); **Part II** builds the distributed-systems layer above it (failure detection through consensus). Status: **complete** — all 14 chapters + both Part conclusions.

## How the parts fit together

```mermaid
flowchart TD
    subgraph PartI["Part I — Storage Engines"]
        C1[Ch1: Intro & Overview] --> C2[Ch2: B-Tree Basics]
        C2 --> C3[Ch3: File Formats]
        C3 --> C4[Ch4: Implementing B-Trees]
        C4 --> C5[Ch5: Transactions & Recovery]
        C5 --> C6[Ch6: B-Tree Variants]
        C6 --> C7[Ch7: Log-Structured Storage]
        C7 --> P1C[Part I Conclusion]
    end
    subgraph PartII["Part II — Distributed Systems"]
        C8[Ch8: Distributed Systems Intro] --> C9[Ch9: Failure Detection]
        C9 --> C10[Ch10: Leader Election]
        C10 --> C11[Ch11: Replication & Consistency]
        C11 --> C12[Ch12: Anti-Entropy & Dissemination]
        C12 --> C13[Ch13: Distributed Transactions]
        C13 --> C14[Ch14: Consensus]
        C14 --> P2C[Part II Conclusion]
    end
    P1C --> C8
    C5 -.concurrency control.-> C11
    C10 -.leader election is consensus.-> C14
    C13 -.both use Paxos.-> C14
```

## Part I — Storage Engines

| Chapter | One-line summary | Note |
|---|---|---|
| 1 | DBMS architecture; buffering/immutability/ordering framework | [[Chapter 1 - Introduction and Overview]] |
| 2 | Why BSTs fail on disk; B-Tree fanout/height tradeoff | [[Chapter 2 - B-Tree Basics]] |
| 3 | Binary encoding, slotted pages, versioning, checksums | [[Chapter 3 - File Formats]] |
| 4 | Page headers, overflow pages, breadcrumbs, rebalancing, bulk loading | [[Chapter 4 - Implementing B-Trees]] |
| 5 | Page cache, WAL/ARIES, isolation levels, locks vs. latches | [[Chapter 5 - Transaction Processing and Recovery]] |
| 6 | Copy-on-write, lazy B-Trees, FD-Trees, Bw-Trees, cache-oblivious trees | [[Chapter 6 - B-Tree Variants]] |
| 7 | LSM Trees, Bloom filters, compaction, Bitcask/WiscKey, log stacking | [[Chapter 7 - Log-Structured Storage]] |
| — | Buffering/immutability/ordering scorecard across all Part I structures | [[Part I Conclusion]] |

## Part II — Distributed Systems

| Chapter | One-line summary | Note |
|---|---|---|
| 8 | Links, synchrony models, failure models — the vocabulary of distributed systems | [[Chapter 8 - Introduction and Overview (Distributed Systems)]] |
| 9 | Heartbeats, SWIM, phi-accrual, gossip, FUSE — the accuracy/efficiency tradeoff | [[Chapter 9 - Failure Detection]] |
| 10 | Bully, invitation, ring algorithms — all vulnerable to split brain | [[Chapter 10 - Leader Election]] |
| 11 | CAP, linearizability through eventual consistency, quorums, CRDTs | [[Chapter 11 - Replication and Consistency]] |
| 12 | Read repair, Merkle trees, hinted handoff, gossip dissemination | [[Chapter 12 - Anti-Entropy and Dissemination]] |
| 13 | 2PC/3PC, Calvin, Spanner, Percolator, coordination avoidance | [[Chapter 13 - Distributed Transactions]] |
| 14 | ZAB, Paxos family, Raft, PBFT — the pinnacle of the book | [[Chapter 14 - Consensus]] |
| — | Local performance vs. cluster scalability as independent axes | [[Part II Conclusion]] |

## Vault structure built

```
Claude Notes/Sources/Database Internals/
  Chapter 1-14 - <Title>.md          14 chapter notes
  Part I Conclusion.md / Part II Conclusion.md
  Database Internals - MOC.md         (this file)
  Database Internals - Cheat Sheet.md 14-chapter quick reference
  Database Internals - Links.md       every external source cited, by chapter
  Flashcards/
    Database Internals - Flashcards.md   ~190 spaced-repetition cards
  Practice/
    Chapter N - Exercises.md / - Answers.md       (14 chapters + 2 conclusions, partial)
    Chapter N - Quiz.md / - Answers.md             (tiered: Medium/Hard/Very Hard)
    Chapter N - First-Principles Assignments.md / - Answers.md
  Images/
    125 original book figures, extracted and embedded alongside Mermaid recreations
```

## Study coverage overview

- **14/14 chapters** have: full "chapter in full" walkthrough, original book figures + Mermaid recreations, Feynman explanation, first-principles breakdown, community research (2025–2026 updates), exercises, a 15-question tiered quiz, first-principles assignments, and flashcards.
- **2/2 Part conclusions** have a condensed treatment (summary, first-principles breakdown, a short quiz) rather than the full per-chapter template, since they're syntheses rather than new technical content.
- **~190 flashcards** across the whole book, tagged `#flashcards/database-internals/chN` per chapter.
- **Cheat Sheet** and **Links** note both built incrementally, one section per chapter, growing alongside the chapters themselves.

## Open questions carried across chapters

- Whether to build a cumulative toy storage-engine / distributed-systems implementation in `Examples/` (raised starting Chapter 1; single-decree Paxos flagged in Chapter 14 as the strongest single candidate if only one gets built).
- Whether to build a dedicated "real engine vs. book model" comparison note (e.g., PostgreSQL's B-Tree/page format vs. this book's generic model), raised in Chapters 2–4.
- Whether a "B-Trees vs. LSM Trees" side-by-side comparison note is wanted, given the RUM Conjecture framing and NVMe-era re-evaluation research surfaced in Chapters 2 and 7.
- Whether to build a combined replication-toolkit quick-reference (consistency requirement → recommended anti-entropy/quorum configuration), combining Chapters 11–12.

## Recurring theme across the book

Nearly every chapter's central tension is the same tradeoff wearing different clothes: **you can buy speed, availability, or simplicity, but only by spending consistency, durability, or coordination cost somewhere else** — explicit as the RUM Conjecture (Ch. 7), CAP/PACELEC (Ch. 11), and the accuracy/efficiency tradeoff in failure detection (Ch. 9), implicit everywhere else (B-Tree vs. LSM write/read amplification, 2PC/3PC/Raft/PBFT's escalating cost for escalating fault tolerance).

## Single most important first-principles insight that recurred

**Ambiguous silence is the root problem of every distributed algorithm in Part II.** You cannot distinguish "crashed," "slow," "message lost," and "reply lost" from the outside (Ch. 8) — and every subsequent mechanism (failure detectors, leader election, quorums, consensus) is a different, carefully-reasoned way of acting despite that irreducible ambiguity, never a way of eliminating it.

## What this book doesn't cover (flagged across chapters, not a gap in these notes)

- Query processing, optimization, and execution plans (named in Ch. 1's architecture diagram but out of scope).
- Full SQL semantics and the relational model itself.
- Specific language/driver-level client implementation details.
- Security, authentication, and authorization in distributed data systems.

## Links & Cheat Sheet
- [[Database Internals - Cheat Sheet]] — one-page-per-chapter quick reference.
- [[Database Internals - Links]] — every external source cited, organized by chapter.
- [[Database Internals - Flashcards]] — the full spaced-repetition deck.
- `Database Internals - Canvas.canvas` — a curated visual board (MOC, all 14 chapter notes + both conclusions, Cheat Sheet, Links, Flashcards) for skimming the whole book's shape at a glance.

## Study Plan
[[Database Internals - Study Plan]] — a 7-week phased schedule (general mastery goal, 2-4 hrs/week), with spaced review checkpoints and a final mastery pass.
