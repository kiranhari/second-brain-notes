---
title: "MIT 6.824 Distributed Systems — Map of Content"
tags: [book-notes, moc, distributed-systems, course-notes]
status: done
---

# MIT 6.824 Distributed Systems — Map of Content

> [!summary] What this course actually is
> Twenty lectures, each a real system (MapReduce, GFS, VMware FT, Raft, ZooKeeper, CRAQ, Aurora, Frangipani, 2PC, Spanner, FaRM, Spark, Memcached, COPS, Certificate Transparency, Bitcoin, Blockstack), each one answering the same underlying question differently: **what agreement/consistency guarantee are you willing to give up, and what do you buy with the savings?** This MOC is the course-wide index — built last, once all 20 units existed.

## All 20 lectures

1. [[Lecture 1 - Introduction]] — Why distributed systems are a last resort (scalability/fault-tolerance/consistency framing); MapReduce as the opening case study in hiding distribution behind a simple Map/Reduce interface.
2. [[Lecture 2 - RPC and Threads]] — Go's goroutines/channels/mutexes; why races pass tests silently and the closure-over-loop-variable bug matters for Lab 1.
3. [[Lecture 3 - GFS]] — Single master + dumb chunkservers + primary/lease writes buy huge cheap storage at the cost of weak ("defined") consistency and split-brain risk.
4. [[Lecture 4 - Primary-Backup Replication]] — VMware FT replicates a whole VM at the instruction level via the "output rule," then admits its test-and-set split-brain fix just relocates the single point of failure.
5. [[Lecture 5 - Go, Threads, and Raft]] — The two real Raft-lab bugs (lock held across an RPC; stale term/role after reacquiring a lock) and why "locks protect invariants, not variables."
6. [[Lecture 6 - Fault Tolerance Raft (1)]] — Majority overlap as the fix for split-brain: any two majorities share a server, so two decisions can never disagree.
7. [[Lecture 7 - Fault Tolerance Raft (2)]] — nextIndex backtracking forces follower logs to match the leader's; the "commit only entries from your own current term" rule, and snapshotting to bound log growth.
8. [[Lecture 8 - Zookeeper]] — ZooKeeper deliberately drops linearizable reads to scale, keeping just enough ordering (FIFO client order + ordered watches) for clients to rebuild stronger guarantees themselves.
9. [[Lecture 9 - More Replication, CRAQ]] — Chain replication commits at the tail instead of by majority vote; CRAQ lets any node answer reads via dirty/clean version tags, trading an external configuration manager for throughput.
10. [[Lecture 10 - Cloud Replicated DB, Aurora]] — Aurora gets 35x MySQL-on-mirrored-EBS throughput by shipping only redo-log records (not pages) to an N/W/R quorum of storage nodes — the bottleneck was network bytes, not server count.
11. [[Lecture 11 - Cache Consistency Frangipani]] — One lock service does cache coherence, atomicity, and crash recovery at once, via a write-ahead log stored in shared storage so another node can finish a crashed one's work.
12. [[Lecture 12 - Distributed Transactions]] — 2PL gives serializability; 2PC gives atomic commit across shards — but 2PC's "yes" voter can block indefinitely if the coordinator crashes, which is exactly what motivates replicating the coordinator.
13. [[Lecture 13 - Spanner]] — Fixes 2PC's blocking by Paxos-replicating the coordinator, then uses TrueTime's honest uncertainty interval plus commit-wait to get external consistency across the globe without ever contacting every replica.
14. [[Lecture 14 - Optimistic Concurrency Control]] — FaRM's one-sided RDMA removes remote CPU involvement entirely, which removes the ability to lock remotely — forcing optimistic concurrency control (read freely, validate a packed version+lock word at commit) to hit ~100x Spanner's speed.
15. [[Lecture 15 - Big Data Spark]] — RDDs replace MapReduce's two-rigid-stages with a lazily-built lineage graph, keeping iterative work in memory and recovering from failure by recomputing only the lost partitions.
16. [[Lecture 16 - Cache Consistency Memcached]] — Facebook's lookaside cache is kept simple by making it ignorant of the database, which then forces hand-built leases (thundering-herd fix) and gutter servers (failover fix) bolted on afterward.
17. [[Lecture 17 - COPS Causal Consistency]] — COPS gets purely-local reads and writes at every datacenter by having clients carry an explicit dependency "context" with every write, so remote replicas can delay revealing an update until its causal deps are visible.
18. [[Lecture 18 - Fork Consistency Certificate Transparency]] — Certificate Transparency can't stop a malicious log/CA from lying, but an append-only Merkle tree plus gossip makes any lie leave unforgeable, detectable evidence — "fork consistency," detection instead of prevention.
19. [[Lecture 19 - Bitcoin]] — Solves Raft's consensus problem under the opposite assumption (anonymous, open, possibly-malicious membership) by substituting "majority of CPU/energy spent" for "majority of known servers," and "longest accumulated work" for "majority vote."
20. [[Lecture 20 - Blockstack]] — Decouples *who agrees on order* (piggybacked on real Bitcoin transactions) from *where data actually lives* (user-owned off-chain storage), solving decentralized naming (Zooko's triangle) while exposing how much a fully client-side architecture can't do (no trusted referee for private cross-party data, e.g. sealed bids).

## How the lectures actually build on each other

```mermaid
flowchart TD
    subgraph F["Foundations"]
        L1[L1 Introduction<br/>scale/FT/consistency framing + MapReduce]
        L2[L2 RPC and Threads<br/>Go concurrency primitives]
    end

    subgraph SM["Single-master replication"]
        L3[L3 GFS<br/>master + lease, weak consistency]
        L4[L4 VMware FT<br/>primary-backup, output rule]
        L5[L5 Go/Threads/Raft<br/>concurrency bugs feeding into Raft labs]
    end

    subgraph CONS["Consensus / Raft"]
        L6[L6 Raft 1<br/>majority overlap fixes split-brain]
        L7[L7 Raft 2<br/>log repair, snapshotting]
    end

    subgraph COORD["Coordination services & chain replication"]
        L8[L8 ZooKeeper<br/>drop linearizable reads to scale]
        L9[L9 CRAQ<br/>chain replication, dirty/clean reads]
        L11[L11 Frangipani<br/>lock service = coherence+atomicity+recovery]
    end

    subgraph CLOUD["Cloud-scale storage"]
        L10[L10 Aurora<br/>ship log not pages, NWR quorum]
    end

    subgraph TXN["Distributed transactions & global consistency"]
        L12[L12 2PC/2PL<br/>atomic commit, coordinator blocking]
        L13[L13 Spanner<br/>Paxos-replicated coordinator + TrueTime]
        L14[L14 FaRM/OCC<br/>RDMA removes remote locking, forces OCC]
    end

    subgraph BIGDATA["Big data / caching at scale"]
        L15[L15 Spark<br/>lineage graph replaces rigid MapReduce stages]
        L16[L16 Memcached<br/>dumb lookaside cache + bolted-on leases]
    end

    subgraph WEAK["Weaker consistency models"]
        L17[L17 COPS<br/>causal+ consistency, local everywhere]
    end

    subgraph TRUST["Trust & integrity without a trusted party"]
        L18[L18 Certificate Transparency<br/>fork consistency via Merkle log + gossip]
    end

    subgraph CHAIN["Decentralized / blockchain systems"]
        L19[L19 Bitcoin<br/>PoW replaces majority-of-servers]
        L20[L20 Blockstack<br/>order on-chain, data off-chain]
    end

    L1 --> L2 --> L3
    L3 --> L4 --> L5 --> L6 --> L7
    L7 --> L8
    L3 -. "both are chain-style/single-writer replication" .-> L9
    L8 --> L9
    L8 --> L11
    L9 --> L10
    L7 --> L12
    L11 --> L12
    L12 --> L13
    L13 --> L14
    L1 -. "successor to MapReduce's rigid stages" .-> L15
    L14 --> L15
    L15 --> L16
    L16 -. "from-scratch redesign of the same lookaside-cache problem" .-> L17
    L13 -. "contrast: Paxos-writes/TrueTime-reads vs. fully local causal reads+writes" .-> L17
    L17 --> L18
    L6 -. "Raft's leader-based majority consensus is the closed-membership baseline Bitcoin rejects" .-> L19
    L18 --> L19
    L19 --> L20
```

Two explicit cross-references worth calling out because they're easy to miss:
- **L19 Bitcoin vs. L6 Raft**: both solve "agree on one ordered log," but Raft assumes a known, bounded, mostly-honest set of servers and gets certainty from majority overlap; Bitcoin assumes an open, anonymous, possibly-hostile set of participants and gets only *probabilistic* convergence from "most accumulated proof-of-work." Conflating the two is a common mistake the lecture itself warns against.
- **L9 CRAQ and L3 GFS**: both are chain-style/single-writer replication designs (write flows through a defined path, not a majority vote) — GFS's primary/lease is the simpler, weaker-consistency ancestor; CRAQ's head-to-tail chain with dirty/clean read tagging is the more disciplined, stronger-consistency descendant.
- **L13 Spanner's 2PC literally builds on L12**: Spanner doesn't replace 2PC, it fixes 2PC's one real flaw (coordinator-crash blocking) by Paxos-replicating the coordinator — the transaction protocol is the same, only the coordinator's own fault-tolerance changed.

## Vault structure actually built

```
Claude Notes/Sources/MIT 6.824 Distributed Systems/
  Lecture 1 - Introduction.md  … Lecture 20 - Blockstack.md        ← 20 "bible" unit notes (Step 3 template, full depth)
  MIT 6.824 Distributed Systems - MOC.md                           ← this file
  MIT 6.824 Distributed Systems - Cheat Sheet.md                   ← one dense, per-lecture lookup page
  MIT 6.824 Distributed Systems - Canvas.canvas                    ← skimmable visual board, 20 gist+file pairs
  MIT 6.824 Distributed Systems - Links.md                         ← every external link used across all 20 units
  Flashcards/
    MIT 6.824 Distributed Systems - Flashcards.md                  ← one running deck, 20 lecture sections, Obsidian Spaced Repetition syntax
  Practice/
    Lecture N - Exercises.md / - Exercises - Answers.md            ← ×20
    Lecture N - Quiz.md / - Quiz - Answers.md                      ← ×20 (Medium/Hard/Very Hard tiers)
    Lecture N - First-Principles Assignments.md / - Answers.md     ← ×20
  Examples/                                                        ← 23 runnable/worked snippets (Go/Python/pseudocode), one+ per lecture
  Images/                                                          ← empty — no original source figures to extract (video lecture, not a PDF/book)
```

**Not yet built**: the **Study Plan** (`MIT 6.824 Distributed Systems - Study Plan.md`) — intentionally last, per the skill, since it needs the user's goal, timeline, and available-time answers first. Everything else the skill calls for at this stage (MOC, Cheat Sheet, Canvas) is now in place.

## Study-coverage overview

- **20 unit notes**, each with its own "bible" walkthrough, Feynman explanation, first-principles breakdown, and real-world implementation guide.
- **20 × 3 = 60 practice artifact pairs** (120 files): Exercises+Answers, Quiz+Answers, First-Principles Assignments+Answers, for every lecture.
- **Quiz coverage**: 20 quizzes × 3 tiers (Medium/Hard/Very Hard), roughly 15-20 questions per lecture → ~320-400 quiz questions across the course.
- **Flashcard deck**: [[MIT 6.824 Distributed Systems - Flashcards]] — one running deck, ~8-15 cards per lecture (~200+ cards total), tagged `#flashcards/mit-6824/lectureN`, ready for the Obsidian Spaced Repetition community plugin.
- **Links note**: [[MIT 6.824 Distributed Systems - Links]] — every external citation/video/community-research link used across all 20 units, de-duplicated, organized by lecture.
- **Cheat Sheet**: [[MIT 6.824 Distributed Systems - Cheat Sheet]] — one dense page, every named system/paper with a one-liner, plus a "trying to do X → see lecture Y" lookup table.
- **Canvas**: [[MIT 6.824 Distributed Systems - Canvas]] — 20 gist-card+file-node pairs in a "Chapters at a glance" grid, plus a "Guides & Trackers" group; skim it to get the whole course's gist without opening a single note.

## Open decisions consolidated across units

No single unresolved *factual* question recurs system-wide, but two recurring *process* flags showed up across many units and are worth tracking as one running decision:

1. **Several units flagged optional follow-on artifacts that were never built** — a dedicated ZooKeeper-recipes note (L8), a SUNDR transcript-based note (L18), a UTXO/Script follow-up (L19), extended Go simulations under contention (L14) or multi-goroutine mining (L19), and a unified "Consistency Models Spectrum" cheat-sheet entry (flagged in L13 and L17). This MOC and the new Cheat Sheet absorb the cross-referencing need; the deeper optional simulations remain genuinely optional and are left as open items for the user, not built speculatively.
2. **A few units explicitly flagged content reconstructed beyond what the lecture's own recording covered**, rather than silently inventing it: L8's lock/leader-election recipes (lecture's transcript ended early), L14's COMMIT-BACKUP/replication mechanism (reconstructed from the FaRM paper), and L17's COPS-GT mechanism (lecture ran out of time). These are called out in-note already; flagging here so it's visible at the course level that "a few lectures ran out of time before their title's full scope," consistent with how Branch F of the skill instructs handling that.

Otherwise: no systemic contradictions or unresolved technical disputes were found across the 20 units — where lecturers expressed genuine uncertainty live (L7's snapshotting Figure 13 Rule 6; L15's cache()-vs-persist() question), each note already flags it explicitly as the lecturer's own uncertainty rather than settled fact, and in L15's case notes it was later confirmed correct by community research.

## The recurring theme

Reading back across all 20 "Claude's pick" sections, the single idea that recurs far more than any other isn't "agreement despite failure" in the abstract — it's narrower and sharper: **every system in this course explicitly identifies one guarantee it refuses to pay for, and the engineering is entirely in making that refusal *safe* rather than chaotic.** GFS refuses strong consistency; ZooKeeper refuses linearizable reads; chain replication/CRAQ refuse majority voting; Frangipani's locks refuse fine-grained conflict resolution (coarse locks instead); 2PC refuses non-blocking commit (until Spanner fixes it); FaRM refuses locking entirely in favor of optimistic validation; Memcached refuses database-awareness; COPS refuses linearizability for purely local reads/writes; Certificate Transparency refuses prevention in favor of detection; Bitcoin refuses closed, known membership. In every single case, the lecture's actual payoff isn't "look, a clever trick" — it's "here is the specific, narrow mechanism (a lease, a version number, a dependency context, a Merkle proof, proof-of-work) that makes giving up this one guarantee *safe* instead of merely *faster*." That is the thread Morris keeps pulling on, lecture after lecture, more than any single technology name.

## Links

- [[MIT 6.824 Distributed Systems - Cheat Sheet]]
- [[MIT 6.824 Distributed Systems - Canvas]]
- [[MIT 6.824 Distributed Systems - Links]]
- [[MIT 6.824 Distributed Systems - Flashcards]]
- [[MIT 6.824 Distributed Systems - Study Plan]] — ~1 lecture/day first pass (20 days) + spaced +1/+3/+7/+14/+30-day review checkpoints running through ~day 50, ending in one consolidated mastery session
