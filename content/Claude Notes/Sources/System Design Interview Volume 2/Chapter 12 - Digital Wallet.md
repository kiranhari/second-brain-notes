---
title: "Chapter 12 - Digital Wallet"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 12
tags: [system-design, sources/system-design-interview-vol2, chapter/12, distributed-transactions, event-sourcing, cqrs, raft]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 12: "Design a Digital Wallet," pages 441–488.

## One-line takeaway
Design a cross-wallet balance-transfer backend at **1 million TPS with full correctness and reproducibility** by progressing through four architectures of increasing sophistication — naive in-memory sharding (fails: no durability/atomicity) → distributed transactions via 2PC/TC/C/Saga (fixes atomicity, but loses auditability) → **Event Sourcing** (an immutable, replayable Command→Event→State log that makes every historical balance reconstructible) → a file-based, Raft-replicated, CQRS-fronted, Saga-coordinated final design that is simultaneously fast, reliable, and fully auditable.

## Why this matters
This is the single most structurally important chapter in the book for distributed-systems theory: it's the only chapter to walk through **2PC, TC/C (Try-Confirm/Cancel), and Saga** side by side with a worked example for each, and the only chapter to build **Event Sourcing + CQRS** from first principles rather than naming them in passing. It also directly answers a question every earlier payment-adjacent chapter ([[Chapter 7 - Hotel Reservation System|Chapter 7]], [[Chapter 11 - Payment System|Chapter 11]]) raised but deferred: "what do you do when 2PC/Saga's complexity actually *is* worth it?" — here, it unambiguously is, because 1M TPS across sharded accounts makes "just share one database" ([[Chapter 7 - Hotel Reservation System|Chapter 7]]'s pragmatic choice) structurally impossible.

## Direct quotes
> "Correctness is usually only verifiable after a transaction is complete... Therefore, we would like to design a system with reproducibility, meaning we could always reconstruct historical balance by replaying the data from the very beginning."

> "There are always data discrepancies during the execution of distributed transactions. The discrepancies might be transparent to us because lower-level systems such as databases already fixed the discrepancies. If not, we have to handle it ourselves."

> "Because the Event list is immutable and the State Machine logic is deterministic, it is guaranteed that the historical states generated from each replay are the same."

## The chapter in full

### Step 1 — Requirements

**Scope:** design the backend supporting **cross-wallet balance transfer** only (not deposits, withdrawals, or FX — explicitly out of scope). **1,000,000 TPS.** Transactional guarantees are sufficient for correctness, but the interviewer raises a subtler requirement: since correctness is only verifiable *after the fact* (e.g., via reconciliation against bank statements), and reconciliation alone "only shows discrepancies and cannot tell how a difference was generated," the system must additionally support **reproducibility** — the ability to reconstruct historical balances by replaying data from the beginning. **99.99% availability.** No foreign exchange.

**Back-of-the-envelope — the chapter's sharpest numerical hook:** a relational database node handles roughly 1,000 TPS, so naively, 1M TPS needs 1,000 nodes — but **every transfer is actually two operations** (debit one account, credit another), so the true requirement is ~2M TPS, i.e., **~2,000 nodes**. The chapter frames raising per-node TPS capacity as a direct, quantified design goal (its own table: 100 TPS/node → 20,000 nodes; 10,000 TPS/node → 200 nodes) — a rare case in the book where a single back-of-the-envelope number directly motivates a specific later optimization (file-based local storage, covered below).

### Step 2 — High-level design: three architectures, each explicitly rejected or refined

**API:** one endpoint, `POST /v1/wallet/balance_transfer` (`from_account`, `to_account`, `amount` as string — same reasoning as [[Chapter 11 - Payment System|Chapter 11]] — `currency`, and `transaction_id` used for deduplication).

**Architecture 1 — in-memory sharding (Redis).** Account balances live in a sharded Redis cluster (`hash(accountID) % partitionNumber`), with shard/node topology tracked in **ZooKeeper**. A stateless **wallet service** validates a transfer, then issues two separate updates — debit one Redis node, credit another. **Explicitly rejected**: there's no guarantee both updates succeed. If the wallet service crashes between the debit and the credit, the transfer is left half-done — the two updates "need to be done in a single atomic transaction," which plain Redis commands cannot provide.

**Architecture 2 — distributed transactions over sharded relational databases.** Replace Redis nodes with transactional relational database shards. This only gets you *local* atomicity per shard — the cross-shard, two-account atomicity problem remains, now requiring an actual distributed transaction protocol. Three are compared in depth:

- **Two-Phase Commit (2PC)** — a coordinator (the wallet service) runs normal reads/writes on all involved databases (locks held throughout), then in phase 1 asks all databases to **prepare**; in phase 2, if all reply "yes," it tells everyone to **commit**, otherwise it tells everyone to **abort**. Low-level (requires special database support, e.g., the X/Open XA standard). **Major problems:** locks are held for the entire duration, including while waiting on network round-trips to every participant — a serious performance cost under load — and **the coordinator is a single point of failure**: if it crashes mid-protocol, participants can be left holding locks indefinitely with no instruction to commit or abort.

- **Try-Confirm/Cancel (TC/C)** — a compensating-transaction pattern, structurally different from 2PC in one critical way: **each phase is its own separate, already-committed local transaction**, not two halves of one held-open transaction. Phase 1 (**Try**) reserves resources (e.g., deduct $1 from account A immediately, committed); phase 2 is either **Confirm** (apply the matching other-side effect, e.g., credit $1 to C) or **Cancel** (apply a reversing operation, e.g., credit $1 back to A) depending on whether every participant's Try succeeded. Crucially, **only one operation order is valid**: doing the deduction first and a no-op (NOP) on the other side (Choice 1) works; crediting the receiving side first (Choice 2) risks someone draining the credited funds before a subsequent Cancel can claw them back; doing both concurrently (Choice 3) creates an unresolvable ambiguity if one side fails and the other doesn't. **Because each Try is already committed, intermediate states are genuinely visible** — between Try and Confirm, the system-wide sum of A+C temporarily *decreases* by $1 (a real, visible violation of the "sum stays constant" accounting invariant) — the chapter is explicit that this is an acceptable, known trade-off of TC/C's "high-level," application-driven compensation, as opposed to 2PC's database-level atomicity, which simply never exposes this intermediate state to begin with. TC/C also introduces an **out-of-order execution hazard**: a network-delayed Cancel instruction could arrive at a node before its corresponding Try — fixed by letting a node record "I've seen a Cancel but no Try yet" as a flag, and having the (later-arriving) Try check for that flag and immediately fail if set. A **phase status table** (tracking transaction ID, per-database Try/second-phase status, and the out-of-order flag) is needed so a crashed-and-restarted wallet service can resume a TC/C in progress rather than losing track of it.

- **Saga** — operations execute strictly in a **linear sequence**; each is its own independent local transaction; on any failure, the system rolls back by running **compensating transactions in reverse order** back through everything already completed. Coordination can be **choreography** (fully decentralized — services react to each other's published events, each maintaining its own state machine) or **orchestration** (one central coordinator drives the sequence explicitly) — the chapter recommends **orchestration** for a digital wallet specifically because choreography's distributed state-machine bookkeeping gets unmanageable as service count grows.

- **TC/C vs. Saga, compared directly:** both are application-level (not database-level) compensating-transaction patterns, both can expose partial/inconsistent intermediate states, and both use central coordination (TC/C always; Saga only in orchestration mode) — but **TC/C allows parallel execution of its Try-phase operations, while Saga's operations must execute strictly linearly.** The chapter's explicit decision rule: use **TC/C when latency-sensitive with many operations** (parallelism matters); use **Saga otherwise**, or by default, since it's the more common pattern in modern microservice architectures.

**The interviewer's follow-up that motivates Architecture 3:** distributed transactions solve atomicity, but don't solve **auditability** — if a user disputes a balance, or a bug is suspected after a code change, nothing in a plain "current balance" database tells you *why* the balance is what it is, or *reproducibly* verifies it's correct.

**Architecture 3 — Event Sourcing.** Four core concepts: **Command** (an intended action from the outside world, e.g., "transfer $1 from A to C" — may be invalid, processed in strict FIFO order); **Event** (the validated, deterministic, past-tense *fact* that results from a valid command, e.g., "A: -$1" and "C: +$1" — a command can generate zero or more events, and generation may be non-deterministic in principle, e.g., involving I/O or randomness, though the **State Machine's apply step itself must be deterministic**); **State** (the current balance map, a key-value structure, derivable entirely from replaying events); **State Machine** (the deterministic logic that both validates commands→events and applies events→state updates). The crucial asymmetry: **events, not commands, are the thing worth making durable and replayable**, because event generation can be non-deterministic (so commands alone can't guarantee reproducing the same events on replay), while applying an already-generated event to update state is guaranteed deterministic by design.

**Reproducibility is Event Sourcing's headline advantage over distributed transactions.** Because the event list is immutable and the apply-step is deterministic, replaying the entire event list from the beginning is *guaranteed* to reconstruct the exact same state every time — directly answering all three of the chapter's stated auditor questions: "what was the balance at time T" (replay up to T), "is the historical/current balance correct" (recompute from the event list and compare), and "is the system logic still correct after a code change" (re-run the same events through new code and compare results against the old run).

**CQRS (Command Query Responsibility Segregation)** — rather than publishing a single "current balance" view to the outside world, Event Sourcing publishes the **event stream itself**, and any number of independent **read-only State Machines** can each build their own customized view from it (one serving simple balance lookups, another building hourly snapshots for fraud investigation, etc.). These read views necessarily lag the write path somewhat — the architecture is explicitly **eventually consistent** — but will always catch up, since they're deterministically derived from the same immutable event log.

### Step 3 — Deep dive: making Event Sourcing fast, reliable, and scalable

**Optimization 1 — file-based local storage.** Moving the Command list, Event list, and now State itself off remote systems (Kafka, a networked relational database) onto **local disk** eliminates network round-trip latency per operation. Sequential append-only writes are fast even on spinning disks (the chapter cites research showing sequential disk access can outperform random memory access in some cases) — and **`mmap`** lets the OS transparently cache the append-only file's recent contents in memory, so appends are effectively memory-speed while still being durably persisted to disk. **State** itself moves to a local embedded store — **SQLite** (file-based relational) or **RocksDB** (file-based KV, chosen for its LSM-tree write optimization, with recent data cached for read speed — directly echoing [[Chapter 8 - Distributed Email Service|Chapter 8]]'s and [[Chapter 9 - S3-like Object Storage|Chapter 9]]'s engine-choice reasoning, but applied to a third, distinct write-heavy use case).

**Optimization 2 — snapshots.** Replaying the *entire* event history from the beginning every time reproducibility is invoked doesn't scale. A **snapshot** periodically freezes and persists the current State (e.g., nightly at 00:00, a natural checkpoint for finance teams auditing a day's transactions); the State Machine can resume from the latest snapshot plus only the events *after* it, rather than from genesis. Snapshots, being large binary blobs, are typically stored in object storage (e.g., HDFS) — directly reusing [[Chapter 9 - S3-like Object Storage|Chapter 9]]'s storage category.

**Reliability analysis — which of the four data types actually needs strong durability guarantees, and why.** The chapter reasons through this explicitly rather than just replicating everything by default: **State and snapshots are both fully regenerable by replaying the event list**, so they don't independently need high reliability. **Commands** might seem like the thing to protect, but event generation isn't guaranteed deterministic from a command alone (it may involve I/O or randomness) — so even a perfectly preserved command history doesn't guarantee the *same* events would be reproduced on replay. **Only the Event list itself** is both (a) immutable historical fact and (b) the sole input the deterministic apply-step needs to reconstruct everything else — so **the Event list is the one piece of data requiring a genuine high-reliability guarantee**; everything else is derivable from it.

**Achieving that reliability — Raft consensus.** The event list is replicated across multiple nodes using the **Raft** consensus algorithm, which guarantees two properties as long as a majority of nodes are healthy: no data loss, and a consistent relative ordering of the log across all nodes. Raft nodes take one of three roles (**Leader**, **Candidate**, **Follower**); at most one Leader exists at a time, accepting incoming commands and replicating resulting events to Followers. A 5-node Raft group tolerates 2 simultaneous failures (needs only 3 of 5 alive); a 3-node group tolerates 1. **Leader failure** triggers automatic re-election from the remaining healthy nodes — if the crash happened before a command was converted to an event, the client detects this via timeout/error and simply resends the command to the newly elected leader (safe, because nothing was yet durably recorded). **Follower failure** is simpler still — Raft retries indefinitely until the follower recovers or is replaced, with no special client-visible handling needed.

**Distributed Event Sourcing — scaling past one Raft group's capacity, and fixing the "slow response" problem.** Two remaining gaps: (1) the asynchronous CQRS read path means a client can't immediately learn whether their command succeeded (it has to poll/pull); (2) a single Raft group has a throughput ceiling, so reaching 1M TPS requires **sharding** the event-sourcing nodes themselves (e.g., by hashing account keys into partitions, each its own independent Raft-replicated group). Fixing (1): evolve from naive client-side polling → a **reverse proxy** that polls on the client's behalf (simplifies client logic, but still not truly real-time) → the read-only State Machine actively **pushing** status back to the reverse proxy the instant it processes the relevant event, giving the end user a genuinely real-time-feeling response. Fixing (2): once each shard's Event Sourcing group responds synchronously via the push model, the **Saga** (or TC/C) distributed-transaction pattern from Architecture 2 can be layered back on top — now coordinating commands *across Event-Sourcing-backed partitions* rather than across plain database shards.

**The complete final design, traced for a transfer from A (partition 1) to C (partition 2) using Saga with orchestration:** the Saga coordinator records the transaction in a phase status table, sends `A: -$1` to partition 1's Raft leader first (per the "deduction before credit" valid-ordering rule established for TC/C, which applies equally here) → partition 1 validates, converts to an event, Raft-replicates it, applies it, and CQRS pushes the success status back to the coordinator → the coordinator logs partition 1's success, then sends `C: +$1` to partition 2's Raft leader → same validate/event/replicate/apply/push sequence → coordinator logs partition 2's success → with both operations complete, the Saga reports overall success to the original caller.

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| In-memory sharded Redis wallet | Fast, simple, but no cross-shard atomicity | The rejected first draft |
| 2PC | Coordinator-driven prepare/commit, locks held throughout | Database-level atomicity; slow, coordinator is SPOF |
| TC/C (Try-Confirm/Cancel) | Each phase is its own committed transaction; compensation via Confirm/Cancel | Application-level, allows parallelism, exposes intermediate states |
| Saga | Strictly linear ordered operations with compensating rollback | Simpler, standard in microservices, no parallelism |
| Choreography vs. orchestration | Decentralized event-reaction vs. central coordinator | Orchestration preferred for manageability at scale |
| Command / Event / State / State Machine | Intent / validated fact / derived data / deterministic logic | Event Sourcing's four core terms |
| Reproducibility | Replaying the immutable event list always yields the same state | Event Sourcing's headline advantage over distributed transactions alone |
| CQRS | One write-side State Machine, many independent read-side State Machines | Decouples how data is written from how it's queried |
| `mmap` + append-only file | OS-cached, sequential-write local storage | Removes network latency from Command/Event/State writes |
| Snapshot | Periodic frozen State checkpoint | Avoids full-history replay on every reproducibility request |
| "Only the Event list needs strong reliability" | State/snapshot are regenerable; Commands aren't reliably replayable | A reasoned, not default, replication scope |
| Raft (Leader/Candidate/Follower) | Majority-based consensus replication | Makes the Event list durable without a single point of failure |
| Pull → reverse-proxy-pull → push | Three iterations toward a real-time-feeling client response | Fixes Event Sourcing's inherent async read-path latency |
| Sharded Event Sourcing + Saga | Each shard is its own Raft group; Saga coordinates across shards | The final design's actual path to 1M TPS |

## Explain it simply (Feynman)
Think of the difference between a bank that only keeps a running tally of your balance, versus a bank that keeps every single receipt ever issued, in order, and calculates your balance fresh from those receipts whenever anyone asks. The tally-only bank can tell you your balance right now, but if you ever ask "wait, why is my balance $47 and not $50?" they have no way to answer — the history that explains the number is already gone. The receipt-keeping bank can always answer that question, because the balance was never really "stored" as a fact — it's always just a replay of every receipt, done the same deterministic way every time. The trade-off: the receipt-keeping bank has to work harder to answer "what's my balance right now" quickly (it has to tally receipts), so it keeps occasional printed summaries (snapshots) so it doesn't have to start from the very first receipt ever issued every single time someone asks.

## First-principles breakdown
**Why does TC/C's intermediate-state visibility (the "missing dollar") not actually violate correctness, even though it looks like it does?** The accounting invariant "sum stays constant" is a property that must hold **once a logically single transaction is fully complete** — it was never a claim that the sum must hold true at every intermediate microsecond of a multi-step process. TC/C makes each step its own fully-committed local transaction specifically so that a crash or restart mid-sequence has a well-defined, recoverable state to resume from (via the phase status table) — the price of that recoverability is that intermediate states become visible to the application (because each step genuinely, individually committed), unlike 2PC, where the whole multi-step operation is wrapped inside one database-level transaction that's invisible to the outside world until it fully resolves. Correctness is preserved because the framework **guarantees** the Confirm or Cancel step will eventually run and restore the invariant — the "missing dollar" is a bounded, temporary, and recoverable state, not a permanent loss.

**Why is it specifically the Event list — not Commands, not State, not Snapshots — that needs the strong reliability guarantee, and why does this matter as a general principle?** The chapter's reasoning generalizes into a reusable test: for any piece of data in a system, ask "if I lost this, could I deterministically regenerate it from something else I still have?" State and snapshots pass this test (regenerable from events). Commands fail a *different* test — even if preserved perfectly, replaying them might not reproduce the same events, because event-generation isn't guaranteed deterministic (it can depend on external I/O, timing, or randomness at generation time). Only the Event list is simultaneously (a) not regenerable from anything else in the system, and (b) guaranteed to deterministically regenerate everything downstream of it. This is the general principle for deciding *where* to spend your reliability/replication budget in any layered system: replicate the one artifact that is both irreplaceable and sufficient, not everything indiscriminately.

## Visual representation

### In-memory sharded Redis solution (rejected)
![[Ch12-Fig3-InMemorySolution.png]]

```mermaid
flowchart LR
    WS[Wallet Service] -->|debit| R1[(Redis Shard 1 - Client A)]
    WS -->|credit| R2[(Redis Shard 2 - Client B)]
    ZK[ZooKeeper - sharding config] -.-> WS
    Note["No atomicity across the two updates"] -.-> WS
```

### Two-phase commit (2PC)
![[Ch12-Fig5-TwoPhaseCommit.png]]

```mermaid
sequenceDiagram
    participant Co as Coordinator
    participant A as DB A
    participant C as DB C
    Co->>A: prepare
    Co->>C: prepare
    A-->>Co: yes
    C-->>Co: yes
    Co->>A: commit
    Co->>C: commit
    Note over A,C: Locks held for the entire duration
```

### Saga workflow (linear, with compensating rollback)
![[Ch12-Fig13-SagaWorkflow.png]]

```mermaid
flowchart LR
    Start --> Op1["A: -$1"]
    Op1 --> Op2["C: +$1"]
    Op2 --> Done[Success]
    Op2 -.fail.-> Comp1["Compensate: A: +$1"]
    Op1 -.fail.-> Comp1
```

### Event Sourcing command queue
![[Ch12-Fig16-CommandQueue.png]]

```mermaid
flowchart LR
    Client --> CmdQ[(Command Queue - FIFO)]
    CmdQ --> SM[State Machine]
    SM -->|validate| EventQ[(Event Queue - FIFO)]
    EventQ --> SM
    SM --> State[(State - balance map)]
```

### Raft node group replicating the Event list
![[Ch12-Fig24-RaftNodeGroup.png]]

```mermaid
flowchart TB
    Leader[Raft Leader] -->|replicate events| F1[Follower 1]
    Leader -->|replicate events| F2[Follower 2]
    Client --> Leader
    Leader --> State1[(State)]
    F1 --> State2[(State)]
    F2 --> State3[(State)]
```

### Final design: sharded Event Sourcing + Saga
![[Ch12-Fig28-FinalDesign.png]]

```mermaid
sequenceDiagram
    participant U as User
    participant Saga as Saga Coordinator
    participant P1 as Partition 1 (Raft group, Account A)
    participant P2 as Partition 2 (Raft group, Account C)
    U->>Saga: transfer A-$1, C+$1
    Saga->>P1: Command A-$1
    P1->>P1: validate, event, Raft replicate, apply
    P1-->>Saga: push success (CQRS)
    Saga->>P2: Command C+$1
    P2->>P2: validate, event, Raft replicate, apply
    P2-->>Saga: push success (CQRS)
    Saga-->>U: transfer complete
```

## Worked example
Trace a $1 transfer from account A (partition 1) to account C (partition 2) using the final design, including a mid-flight failure:
1. User sends the transfer request to the Saga coordinator, which logs a new row in its phase status table.
2. Coordinator sends Command `A: -$1` to partition 1's Raft leader.
3. The leader validates (sufficient balance), generates Event `A: -$1`, and replicates it via Raft to its followers — requiring only a majority ack, not all nodes.
4. Once replicated, the event is applied to partition 1's local State; CQRS's read-only State Machine picks up the change and pushes a success status back to the Saga coordinator.
5. Coordinator records partition 1's success, then sends Command `C: +$1` to partition 2's Raft leader.
6. Suppose partition 2's Raft leader crashes right after receiving the command but before converting it to an event. The client-facing timeout/error at the coordinator triggers a resend of the same command — safe, because nothing was yet durably recorded for this command.
7. Partition 2's Raft group elects a new leader from its remaining healthy followers; the resent command is processed normally from here: validated, converted to an event, replicated, applied.
8. CQRS pushes partition 2's success back to the coordinator, which records it and reports overall transfer success to the original user.
9. Months later, an auditor asks "what was account A's balance last Tuesday at noon?" The system answers by loading the most recent snapshot taken before that time and replaying only the events between the snapshot and noon — never needing to replay from the beginning of history.

## Real-world implementation guide
- Real implementations of this pattern commonly use **EventStoreDB** or build on **Apache Kafka with compacted topics** as the durable event log, with Kafka Streams or Flink implementing the CQRS read-side State Machines — a more off-the-shelf version of the chapter's custom mmap/RocksDB/Raft stack.
- The chapter's Raft-replicated local-file design closely resembles how systems like **TiKV** (the storage engine behind TiDB) and **etcd** are actually built — RocksDB + Raft is a well-established, production-proven combination, not just a chapter-specific invention.
- A real wallet system would likely add a dedicated **fraud/risk-check step** (as in [[Chapter 11 - Payment System|Chapter 11]]'s pay-in flow) before a Command is even accepted into the queue — this chapter deliberately scoped that out to focus purely on the transfer mechanics.

## What the source doesn't tell you (community research)
- **Martin Fowler's writings on Event Sourcing and CQRS** are the canonical, deeper reference for these patterns, including nuances like event versioning/schema evolution over time that this chapter doesn't cover (what happens when your Event format needs to change years into a system's life).
- **Raft's original paper** ("In Search of an Understandable Consensus Algorithm" by Ongaro and Ousterhout) is worth reading directly for the full leader-election and log-replication protocol details the chapter intentionally summarizes at a high level.
- Uber's and Airbnb's real engineering blogs on payment-platform scaling (cited in this chapter's and the prior chapter's references) describe production systems grappling with very similar sharding/consistency trade-offs at real scale, worth reading as a reality check against this chapter's clean theoretical presentation.

## Deeper commentary
This chapter is the book's best demonstration that **architectural evolution should be driven by naming exactly what the previous architecture can't do**, not by reaching for a "better" pattern in the abstract. Each of the four architectures in this chapter exists specifically because the interviewer identifies a precise, concrete gap in the one before it: Redis sharding has no cross-node atomicity → distributed transactions fix atomicity but can't explain *why* a balance is what it is → Event Sourcing fixes auditability but is too slow for 1M TPS over a network → file-based storage and Raft fix speed and reliability but reintroduce the async-read-path and single-shard-capacity problems → CQRS-push and sharded Saga coordination fix those. No step is motivated by "this is a trendier pattern" — each is motivated by a specific, previously-unaddressed failure mode, which is the clearest illustration in the whole book of system design as iterative gap-closing rather than pattern-matching to a fashionable architecture.

## In your own words
*(Use this space to restate, in your own words, why TC/C and Saga can both leave the system in a temporarily "unbalanced" visible state, and why that's an acceptable, bounded trade-off rather than a correctness bug.)*

## Practical takeaways
- [ ] When a back-of-the-envelope calculation reveals a hidden throughput multiplier (here: "one transfer = two database operations"), make sure it propagates into every downstream capacity calculation.
- [ ] Choose between TC/C and Saga based on whether operations can be parallelized and whether latency is a binding constraint — not by defaulting to whichever is more fashionable.
- [ ] For any audit-critical system, ask whether "store the current state" alone is enough, or whether you actually need "store the immutable history that explains how we arrived at the current state" (Event Sourcing).
- [ ] When deciding what needs strong reliability guarantees, ask "is this regenerable from something else I'm already protecting?" — don't replicate everything by default.
- [ ] Iterate architecture by naming the specific, concrete gap in the current design, not by reaching for a trendier pattern in the abstract.

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact — this chapter's natural candidate is a tiny Event Sourcing simulator (Command → validate → Event → apply → State, with a snapshot-and-replay demo), since the mechanism is concrete and the whole point is to show reproducibility working.
- Worth a dedicated cross-chapter note comparing this chapter's TC/C/Saga treatment against Chapter 7's brief 2PC/Saga mention, now that this chapter provides the detailed mechanics Chapter 7 only gestured at?

## Practice
- [[Chapter 12 - Exercises]] / [[Chapter 12 - Exercises - Answers]]
- [[Chapter 12 - Quiz]] / [[Chapter 12 - Quiz - Answers]]
- [[Chapter 12 - First-Principles Assignments]] / [[Chapter 12 - First-Principles Assignments - Answers]]

## Video
- (Search: "event sourcing CQRS explained" / "Raft consensus algorithm" / "Saga vs TCC distributed transactions" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1. Database transactions
2. Transactional database performance benchmarks
3. ISO 4217
4. ZooKeeper
5. Two-phase commit
6. X/Open XA standard
7. Compensating transaction
8. Saga pattern
9. Domain-Driven Design / Event Sourcing
10. Kafka
11. CQRS
12. ACM Queue — sequential disk vs. random memory access
13. mmap
14. SQLite
15. RocksDB
16. HDFS
17. Raft
18. Reverse proxy

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The "which data type actually needs strong reliability" reasoning (only the Event list, not Commands, State, or Snapshots) is the standout — it's a rare, explicit worked example of *deciding* replication scope through first-principles reasoning about regenerability, rather than defaulting to "replicate everything" or "replicate nothing."

## Related
- [[Chapter 11 - Payment System]] — the direct predecessor on exactly-once/idempotency reasoning, here extended into full distributed-transaction protocols (2PC/TC/C/Saga) this chapter covers in much greater depth.
- [[Chapter 7 - Hotel Reservation System]] — the chapter that first names 2PC and Saga but explicitly avoids needing them by sharing one database; this chapter is the case where that avoidance is no longer possible at 1M TPS.
- [[Chapter 9 - S3-like Object Storage]] — RocksDB/LSM-tree and consensus-based replication both reused here for a third distinct purpose (local embedded State storage, and Event-list durability).
- [[System Design Interview Volume 2 - Cheat Sheet]]
