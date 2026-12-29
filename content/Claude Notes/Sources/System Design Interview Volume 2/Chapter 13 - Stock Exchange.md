---
title: "Chapter 13 - Stock Exchange"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 13
tags: [system-design, sources/system-design-interview-vol2, chapter/13, low-latency, event-sourcing, raft, matching-engine]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 13: "Design a Stock Exchange," pages 489–537.

## One-line takeaway
Design an electronic stock exchange (order placement, matching, market data, reporting) where the headline constraint is **microsecond-level, highly predictable (99th-percentile) latency** — which pushes the real-world design toward the opposite extreme from every earlier chapter: instead of scaling *out* across many networked servers, the best exchanges collapse the critical trading path onto **a single server**, communicating via `mmap`-backed shared memory instead of the network, and use a **sequencer + Event Sourcing** design to keep that single-server system deterministic, replayable, and recoverable.

## Why this matters
This chapter is the book's clearest demonstration that **distributed-systems best practices aren't universal laws — they're trade-offs that can flip when the dominant constraint changes.** Every other chapter in the book fights network latency by adding more machines, caches, and replicas; this chapter fights it by *removing the network entirely* from the critical path and accepting the operational complexity of CPU-pinned, single-threaded, single-process components instead. It is also the direct, concrete sequel to [[Chapter 12 - Digital Wallet|Chapter 12]]'s Event Sourcing design — reusing Command/Event/State and Raft, but adapted for sub-microsecond local message passing (`mmap`) instead of network RPC, and for a workload (order matching) with vastly stricter determinism requirements than wallet transfers.

## Direct quotes
> "The round trip latency is measured from the moment a market order enters the exchange to the point where the market order returns as a filled execution. A persistently high 99th percentile latency causes a terrible user experience for a small number of users."

> "A highly available matching engine implementation must be able to produce matches in a deterministic order. That is, given a known sequence of orders as an input, the matching engine must produce the same sequence of executions (fills) as an output when the sequence is replayed."

> "Some large exchanges run almost everything on a single gigantic server. While it might sound extreme, we can learn many good lessons from it."

## The chapter in full

### Step 1 — Requirements
**Functional:** support stocks only (no options/futures); support placing and canceling **limit orders** only (no market/conditional orders, no after-hours trading); clients can view the real-time order book; the exchange must run simple **risk checks** (e.g., a user can trade a maximum of 1 million shares of a given stock per day) and must verify **sufficient wallet funds** before accepting an order, withholding funds for orders resting in the book (reusing [[Chapter 12 - Digital Wallet|Chapter 12]]'s wallet design). **Scale:** tens of thousands of concurrently trading users, at least 100 symbols, billions of orders per day.

**Non-functional:** **availability** ≥ 99.99% (downtime, even seconds, harms reputation); **fault tolerance** with fast recovery; **latency** at the millisecond level round-trip, with particular focus on **99th-percentile latency** (a single slow outlier is a worse user-experience problem than a slightly higher average); **security**, including KYC (Know Your Client) identity verification before account opening, and DDoS protection for public market-data endpoints.

**Back-of-the-envelope:** 100 symbols, 1 billion orders/day, NYSE trading hours are 6.5 hours (9:30am–4:00pm ET) → average QPS ≈ 1,000,000,000 / 6.5 / 3600 ≈ 43,000; peak QPS ≈ 5× average ≈ 215,000 (volume spikes sharply at market open/close).

### Step 2 — Business knowledge 101
Before the high-level design, the chapter introduces domain vocabulary:
- **Broker** — the retail-facing intermediary (Charles Schwab, Robinhood, Fidelity) that provides the UI and connects to the exchange on the client's behalf.
- **Institutional client** — trades in large volumes with specialized software; pension funds trade infrequently but in large size (needing order-splitting to limit market impact); market-making hedge funds need very low latency and earn income via commission rebates.
- **Limit order** — a buy/sell order with a fixed price; may partially fill or not fill at all.
- **Market order** — no price specified; executes immediately at the prevailing price, trading cost-certainty for guaranteed execution.
- **Market data levels** — L1 (best bid/ask price and quantity only), L2 (multiple price levels), L3 (price levels plus the queued quantity/order detail at each level).
- **Candlestick chart** — summarizes open/close/high/low price for a time interval (1-minute through 1-month).
- **FIX protocol** (Financial Information eXchange, 1991) — the vendor-neutral messaging standard exchanges and brokers use to encode order/execution messages.

### Step 2 (continued) — High-level design
The system has three distinct flows, each with different latency requirements.

**Trading flow (the critical path — strict latency budget):**
1. Client places an order via the broker's app.
2. Broker sends the order to the exchange.
3. The order enters through the **client gateway**, which does input validation, rate limiting, authentication, and normalization, then forwards to the **order manager**.
4–5. The **order manager** runs risk checks via rules from a **risk manager**.
6. The order manager verifies sufficient wallet funds (reusing [[Chapter 12 - Digital Wallet|Chapter 12]]'s design).
7–9. The order passes through the **sequencer** (stamping a sequence ID) to the **matching engine**. A match produces two **executions** (fills) — one per side — each also sequenced on the way out, for deterministic replay.
10–14. Executions return to the client via the same path in reverse.

**Market data flow (not on the critical path):**
- M1: the matching engine streams executions to the **market data publisher (MDP)**.
- M2: the MDP reconstructs order books and candlestick charts from that stream.
- M3: the MDP sends this market data to a **data service**, from which brokers pull it to relay to clients.

**Reporting flow (not on the critical path):**
- R1–R2: the **reporter** merges fields from both orders and executions (client ID, price, quantity, order type, filled/remaining quantity) into consolidated records written to a database, supporting trading history, tax reporting, compliance, and settlement.

**Matching engine** ("cross engine") responsibilities: maintain each symbol's order book; match buy/sell orders into execution pairs (fast and accurate); distribute the execution stream as market data. Critically, it must be **deterministic**: replaying the same input order sequence must always produce the same output execution sequence — this determinism underlies the whole design's approach to high availability.

**Sequencer:** the component that makes the matching engine deterministic. It has an inbound instance (stamps sequence IDs on incoming orders) and an outbound instance (stamps sequence IDs on outgoing execution pairs), each maintaining strictly sequential numbering so gaps are instantly detectable. It functions simultaneously as (a) a sequence-ID generator, (b) a message queue connecting order manager ↔ matching engine, and (c) an **event store** for both orders and executions — conceptually similar to two Kafka topics, except the book notes Kafka's latency/predictability wasn't good enough for this use case, hence a custom implementation (detailed later, via `mmap`).

**Order manager:** receives inbound orders, orchestrates risk checks and wallet checks, sends the order to the sequencer, then receives executions back from the matching engine (via the sequencer) and returns them to brokers. Managing the many order-state transitions is its main source of complexity — the chapter flags this as a natural fit for **Event Sourcing**.

**Client gateway:** the gatekeeper — on the critical path, must stay lightweight, doing only the minimum validation/routing needed before handing off to the order manager. Different gateway types exist for retail vs. institutional clients, with the extreme case being **colocation (colo)**: a broker's trading servers physically rented inside the exchange's own data center, so that latency approaches the physical limit of light traveling a short cable run.

**Market data publisher (MDP):** rebuilds order books and candlestick charts from the raw execution stream and publishes them to the data service for broker/subscriber consumption.

**Reporter:** merges order and execution attributes (each only has partial information) into complete records for compliance and tax reporting — not latency-sensitive, but accuracy- and compliance-critical.

### API design
RESTful API between brokers and the client gateway (institutional clients likely use a different, lower-latency protocol, but the same functional surface):
- `POST /v1/order` — places an order (`symbol`, `side`, `price`, `orderType`, `quantity`); returns `id`, `creationTime`, `filledQuantity`, `remainingQuantity`, `status` (new/canceled/filled).
- `GET /execution?symbol=&orderId=&startTime=&endTime=` — queries execution history for a symbol/order/time range.
- `GET /marketdata/orderBook/L2?symbol=&depth=` — queries L2 order book depth for a symbol.
- `GET /marketdata/candles?symbol=&resolution=&startTime=&endTime=` — queries candlestick chart data at a given resolution.

### Data models
Three main data types:
1. **Product, order, execution** — a *product* describes static per-symbol metadata (type, display symbol, settlement currency, lot/tick size) and is highly cacheable; an *order* is the inbound buy/sell instruction; an *execution* (fill) is the outbound matched result (a match always produces two executions, one per side). On the critical path, orders/executions live **in memory and in the sequencer's event store**, not a database — only the reporter later persists them to a database for compliance/reconciliation use cases.
2. **Order book** — a per-symbol list of buy/sell orders organized by price level. Required properties: O(1) or near-O(1) add/cancel/match, constant-time volume lookup at a price level, fast best-bid/ask query, and fast iteration across price levels. Implemented as a `Book<Side>` containing a `Map<Price, PriceLevel>`, where each `PriceLevel` holds a **doubly-linked list of orders** (not a plain list) — new orders append to the tail (O(1)); a match removes from the head (O(1)); a cancel uses an auxiliary `Map<OrderID, Order>` to locate and unlink the order directly (O(1)).
3. **Candlestick chart** — a `CandlestickChart` holding a linked list of `Candlestick` objects (open/close/high/low price, volume, timestamp, interval); memory is bounded via **pre-allocated ring buffers** and by persisting older sticks to disk, since tracking many symbols at many resolutions indefinitely in memory doesn't scale. Market data is typically kept in an in-memory **columnar database** (e.g., KDB) for real-time analytics, with historical data moved to disk after market close.

### Step 3 — Deep dive: performance
Latency decomposes as the sum of execution time across every task on the critical path. Two levers reduce it: (1) remove tasks from the critical path entirely (even logging is excluded from the critical trading path); (2) shorten the time each remaining task takes, mainly by **removing network and disk access**. A naive multi-server design (gateway → order manager → sequencer → matching engine, each over the network) accumulates single-digit-millisecond network latency plus tens-of-milliseconds disk-write latency from the sequencer's event store — acceptable historically, but insufficient as volume grew exponentially.

**The low-latency single-server design:** put every critical-path component on **one server**, communicating via **`mmap`** (a POSIX syscall mapping a file into process memory) instead of the network. When the backing file lives in `/dev/shm` (a memory-backed filesystem), `mmap` access involves **zero disk I/O**, making a message send sub-microsecond. Each component (order manager, matching engine, etc.) is a separate **process**, each running a single-threaded **application loop** (a tight polling `while` loop) pinned to a dedicated CPU core — eliminating context switches and lock contention entirely, at the cost of making the code harder to write (engineers must bound each task's execution time so it never blocks the loop for too long).

**Event Sourcing on `mmap`:** rather than storing current state in a database (which loses the history of *how* that state arose), the system keeps an immutable, sequenced log of events as the golden source of truth — directly reusing [[Chapter 12 - Digital Wallet|Chapter 12]]'s Command/Event/State pattern, implemented here as an `mmap`-backed event store functioning like a local, sub-microsecond Kafka. The gateway translates inbound FIX messages into `NewOrderEvent`s; an embedded order-manager *library* (not a separate centralized service — latency would suffer) validates and tracks order state inside each component that needs it; a match emits an `OrderFilledEvent`; the market data processor and reporter subscribe to the same event store. Because the sequencer is now a **single dedicated writer** stamping sequence numbers before events hit the shared event store, there's exactly one sequencer per event store (multiple writers would create lock contention) — but it can have hot/warm backups for availability.

### Step 3 — Deep dive: high availability and fault tolerance
Target: 4 nines (99.99%) → at most 8.64 seconds of downtime per day, requiring near-immediate recovery. Stateless services (client gateway) scale horizontally with ease; stateful ones (order manager, matching engine) need state replicated across instances.

**Hot-warm design:** a warm backup instance processes the exact same event stream as the hot primary but doesn't emit events externally; on primary failure, the warm instance immediately promotes to primary. On restart, any instance can always recover full state by replaying the event store from the beginning — Event Sourcing's determinism makes this recovery both easy and *provably* accurate. This hot-warm pairing extends across machines/data centers by replicating the entire event store (e.g., via reliable UDP broadcast, as in the Aeron library) to all warm replicas.

**Beyond hot-warm — Raft for genuine fault tolerance:** since even warm replicas can fail (e.g., a bug that crashes the primary could crash its identical warm backup the same way), large-scale systems replicate across multiple nodes using a proven **leader-election algorithm** — the chapter uses **Raft**. A 5-node Raft cluster requires a majority quorum (⌊N/2⌋+1 = 3 of 5) to commit an operation; the leader sends `AppendEntries` heartbeats to followers, each saving replicated events to its own local `mmap` event store; if a follower's election timeout elapses without a heartbeat, it becomes a candidate and requests votes (`RequestVote`); a majority of votes makes it the new leader; simultaneous candidates cause a "split vote," retried after a new timeout. Time is divided into **terms**, each starting with an election. **RTO** (Recovery Time Objective — the business tolerance for downtime) for an exchange must be seconds, requiring fully automatic failover with service-priority-based degradation; **RPO** (Recovery Point Objective — tolerance for data loss) must be near zero, which Raft's majority-replicated event log directly satisfies.

**Practical failover guidance:** failure detection is genuinely hard (false alarms trigger unnecessary failovers; a bug that crashes the primary can crash an identical warm backup too) — the chapter recommends starting with **manual failover** for new systems, automating only once enough operational signal and confidence has accumulated, with **chaos engineering** used to surface edge cases proactively.

### Step 3 — Deep dive: matching algorithms and determinism
The default matching algorithm shown is **FIFO** (first order at a price level matched first); more advanced variants like **FIFO with LMM** (Lead Market Maker, used in futures, allocating a privileged pre-FIFO share to a designated market-making firm) exist in real exchanges, alongside **dark pools** (not displaying order book depth publicly). The chapter distinguishes two kinds of determinism: **functional determinism** (replaying the same ordered event sequence always yields the same result — covered by the sequencer and Event Sourcing design) and **latency determinism** (every trade experiences roughly the same latency, measured via 99th or 99.99th percentile, often using HdrHistogram). Large, unpredictable latency spikes are frequently traced to JVM **safe points** (e.g., Stop-the-World garbage collection), which suspend all threads until a background task — GC, code deoptimization, debug stack dumps — completes.

### Step 3 — Deep dive: market data fairness, multicast, and security
**MDP optimizations:** the market data publisher rebuilds order books/candlesticks using **lock-free ring buffers** with pre-allocated memory (no runtime allocation/deallocation) and cache-line padding to avoid false sharing; retail clients typically get a default 5 levels of L2 data, with deeper levels (10+) requiring a paid tier.

**Distribution fairness:** a regulated exchange must deliver market data to all subscribers at effectively the same time — a publisher that always serves its connection list in the same order creates an exploitable advantage for whoever connects first. **Multicast** (distinct from unicast and broadcast: one source to a defined set of hosts across potentially different subnetworks) mitigates this by broadcasting updates to a whole subscriber group simultaneously, though reliable delivery requires handling UDP's inherent unreliability via retransmission schemes. **Colocation** (renting rack space physically inside the exchange's data center) is explicitly framed as a paid, legitimate "VIP" service rather than a fairness violation, since latency there is simply proportional to physical cable length, available to any paying participant.

**Network security / DDoS:** isolate public-facing services/data from private, latency-critical ones; cache infrequently-changing data aggressively; harden URL design against trivial query-string enumeration (`/data/recent` over `/data?from=&to=`, which also caches better at the CDN layer); maintain an effective safelist/blocklist; apply rate limiting.

### Wrap-up
The chapter closes by naming the conclusion its own design points toward: some real exchanges genuinely do run (almost) everything on one giant server or process. It notes that crypto exchanges increasingly use cloud infrastructure instead, and that some decentralized-finance (DeFi) systems based on **AMM** (Automated Market Making) dispense with an order book altogether — a structurally different matching model the chapter doesn't explore further.

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| Limit order / market order | Fixed-price order vs. immediate-execution order | The two order types framing the whole matching problem |
| L1 / L2 / L3 market data | Best bid/ask only / multiple price levels / full queued-order detail | Defines what "the order book" exposes to different client tiers |
| Client gateway | Lightweight, latency-critical gatekeeper (validation, rate limiting, auth) | First hop on the critical trading path |
| Order manager | Tracks order state; runs risk + wallet checks; the natural Event Sourcing candidate | Orchestrates the critical path end-to-end |
| Sequencer | Stamps sequence IDs on inbound orders and outbound executions; doubles as event store | What makes the matching engine's output deterministic and replayable |
| Matching engine | Maintains per-symbol order book; matches buy/sell orders into execution pairs | The system's core function |
| Market data publisher (MDP) | Rebuilds order book/candlestick data from the execution stream | Powers the (non-critical-path) market data flow |
| `mmap` | POSIX syscall mapping a file into process memory, zero-disk-I/O when backed by `/dev/shm` | Removes network and disk latency from the critical path entirely |
| Application loop + CPU pinning | Single-threaded polling loop pinned to one CPU core per component | Eliminates context switches and lock contention for low, stable latency |
| Event Sourcing (reused from Ch. 12) | Command → validated Event → State, immutable and replayable | Gives deterministic, auditable recovery on a single server |
| Hot-warm replication | A standby instance processes the same events but stays silent until promoted | First line of defense for high availability |
| Raft | Majority-quorum leader election and log replication | Fault tolerance beyond a single hot-warm pair |
| Functional vs. latency determinism | Same results on replay vs. stable 99th-percentile latency | The chapter's two distinct, both load-bearing, notions of "deterministic" |
| Multicast | One source to a defined subscriber group across subnetworks | How fair, simultaneous market-data delivery is achieved |
| Colocation | Renting rack space physically inside the exchange's data center | A legitimate, paid way to minimize network-cable latency |

## Explain it simply (Feynman)
Imagine a farmers' market where buyers and sellers used to shout prices at each other across a crowded square — matching took time, and it was easy to lose track of who shouted what first. Now imagine replacing that with a single, extremely fast clerk sitting at one desk, writing every shout down on a numbered ticket the instant it arrives, matching tickets in order, and handing back a receipt. Because everything happens at one desk instead of being phoned in from across town, there's no delay waiting for messages to travel — and because every ticket is numbered and kept, anyone can later re-walk through the tickets in order and prove exactly how every match happened. That's the whole trade-off of this chapter: instead of hiring many clerks in different buildings and trying to keep their notes in sync over slow phone lines (the usual distributed-systems approach), put one very fast clerk at one desk, and make sure their ticket-numbering system can always reconstruct the past.

## First-principles breakdown

**Why does putting everything on one server reduce latency more than any clever distributed-systems trick could?** Every component elsewhere in this book treats the network as a background cost worth paying for scalability. Here, the latency *budget itself* is the primary constraint (99th-percentile milliseconds, trending toward microseconds), and network round trips — even a "fast" 500-microsecond one — are large relative to that budget once several hops accumulate. There is no clever algorithm that makes a network round trip faster than not making one at all; the only way to truly eliminate that cost is to eliminate the network hop, which is only possible if every communicating component lives in the same physical memory space. `mmap`-backed shared memory over `/dev/shm` is exactly that: a mechanism for cross-process communication that never touches the network or disk, the fastest possible realization of "same machine, same memory."

**Why does the same Event Sourcing pattern from [[Chapter 12 - Digital Wallet|Chapter 12]] still work here, even though the latency requirements are orders of magnitude stricter?** Event Sourcing's core guarantee — "replaying an immutable, deterministically-ordered event log always reconstructs the same state" — is independent of *how fast* events are written or *where* they're stored; it only depends on the event log being immutable, totally ordered, and replayed through deterministic logic. [[Chapter 12 - Digital Wallet|Chapter 12]] satisfies this over the network via Raft-replicated files; this chapter satisfies the identical guarantee using `mmap`-backed local shared memory instead of RPC. The pattern generalizes because its correctness argument never depended on the transport mechanism — only on ordering and determinism — which is precisely why it's reusable as the storage medium changes from "network file system" to "local shared memory."

## Visual representation

### High-level design (trading, market data, and reporting flows)
![[Ch13-Fig6-HighLevelDesign.png]]

```mermaid
flowchart LR
    Client --> Broker --> Gateway[Client Gateway]
    Gateway --> OM[Order Manager]
    OM --> Seq1[Sequencer - inbound]
    Seq1 --> ME[Matching Engine]
    ME --> Seq2[Sequencer - outbound]
    Seq2 --> OM
    OM --> Gateway
    ME -->|execution stream| MDP[Market Data Publisher]
    MDP --> DataSvc[Data Service]
    OM -->|orders + executions| Reporter
    ME -->|orders + executions| Reporter
    Reporter --> DB[(Reporting DB)]
```

### Limit order book, illustrated
![[Ch13-Fig13-LimitOrderBook.png]]

```mermaid
flowchart TB
    subgraph OrderBook [Order Book for one symbol]
        direction TB
        Ask2["Ask: 100.11"]
        Ask1["Best Ask: 100.10"]
        Bid1["Best Bid: 100.09"]
        Bid2["Bid: 100.08"]
    end
    BigBuy["Large market buy: 2700 shares"] -->|consumes| Ask1
    BigBuy -->|then consumes partially| Ask2
```

### Low-latency single-server design
![[Ch13-Fig15-SingleServerDesign.png]]

```mermaid
flowchart TB
    subgraph Server [One physical server]
        direction LR
        GW["Gateway (CPU 0)"] <-->|mmap| OM["Order Manager (CPU 1)"]
        OM <-->|mmap| ME["Matching Engine (CPU 2)"]
        ME <-->|mmap| MDP["MDP (CPU 3)"]
    end
```

### Event Sourcing design over mmap
![[Ch13-Fig18-EventSourcingDesign.png]]

```mermaid
flowchart LR
    FIX[FIX / SBE Gateway] -->|NewOrderEvent| Store[(mmap Event Store)]
    Store --> OM2[Embedded Order Manager]
    OM2 --> Match[Matching Core]
    Match -->|OrderFilledEvent| Store
    Store --> MDProc[Market Data Processor]
    Store --> Rep[Reporter]
```

### Event replication in a Raft cluster
![[Ch13-Fig21-RaftReplication.png]]

```mermaid
flowchart TB
    Leader[Raft Leader] -->|AppendEntries| F1[Follower 1]
    Leader -->|AppendEntries| F2[Follower 2]
    Leader -->|AppendEntries| F3[Follower 3]
    Leader -->|AppendEntries| F4[Follower 4]
    Leader --> ES0[(Event Store)]
    F1 --> ES1[(Event Store)]
    F2 --> ES2[(Event Store)]
```

### Market Data Publisher internals
![[Ch13-Fig24-MarketDataPublisher.png]]

```mermaid
flowchart LR
    ME2[Matching Engine] -->|executions| RB[(Ring Buffer)]
    RB --> Book[Order Book Builder]
    RB --> Candle[Candlestick Builder]
    Book --> Pub[Publisher]
    Candle --> Pub
    Pub --> Subs[Subscribers - L1/L2/L5/L10]
```

## Worked example
Trace a single limit order through the single-server, Event-Sourced design end to end:
1. A broker sends a FIX-encoded buy order for 100 shares of AAPL at $150.00 to the exchange's gateway.
2. The gateway translates FIX to the internal binary encoding and writes a `NewOrderEvent` onto the `mmap` event store via the single sequencer, which stamps it with the next sequential inbound ID.
3. The embedded order manager (running on the matching engine's process) picks up the event, validates the user's risk limit (daily share cap) and wallet balance (reusing [[Chapter 12 - Digital Wallet|Chapter 12]]'s wallet logic), and forwards it to the matching core.
4. The matching core checks the AAPL order book: suppose there's a resting sell order for 100 shares at $150.00. A match occurs, producing two executions (buy-side fill, sell-side fill), each stamped with the next outbound sequence ID and written back to the event store.
5. The order manager picks up both executions and returns the buy-side execution to the broker via the client gateway — this whole round trip completes without a single network hop or disk write, only `mmap`-backed shared memory access.
6. Concurrently, the market data processor (subscribed to the same event store) consumes the execution pair, updates its in-memory order book and candlestick for AAPL, and publishes updated L1/L2 data to the data service for all subscribing brokers.
7. Separately, the reporter consumes the same order and execution events (at its own pace, off the critical path) and writes a consolidated compliance record to the reporting database.
8. That night, the primary matching-engine server's Raft group confirms all of today's events are durably replicated to a majority of followers; if the primary crashed at any point during the day, a follower would have been promoted and could resume processing from the exact last fully-replicated event, with zero data loss (RPO ≈ 0).

## Real-world implementation guide
- **LMAX Exchange**'s open-source **Disruptor** library is the best-known real-world implementation of this chapter's lock-free ring-buffer and single-threaded application-loop ideas, originally built for exactly this kind of low-latency trading system.
- **Aeron**, referenced directly in the chapter for reliable UDP-based event replication, is a real, production-grade messaging library worth examining for how reliable multicast is actually implemented in practice.
- Real exchanges' matching-engine determinism and recovery testing lean heavily on **chaos engineering** practices (as the chapter notes) — deliberately injecting failures in staging environments before trusting automatic failover in production.

## What the source doesn't tell you (community research)
- **IEX** (the "Flash Boys Exchange") is a real-world case study in using deliberate latency (a "speed bump") to counter the unfairness the chapter describes around market-data distribution order — a design philosophy opposite to this chapter's "minimize latency everywhere" stance, worth contrasting directly.
- **CME's published list of supported matching algorithms** goes well beyond the FIFO and FIFO-with-LMM variants mentioned here, including pro-rata and threshold algorithms used for different futures products — useful for seeing how matching-algorithm choice is itself a market-design lever, not just an implementation detail.
- The chapter's "single giant server" conclusion is specifically about the *matching engine's* critical path — real exchanges still run large supporting fleets (market data distribution, surveillance, compliance, risk) as conventional distributed systems; it's worth being careful not to over-generalize "exchanges run on one server" beyond the narrow trading-critical-path claim the chapter actually makes.

## Deeper commentary
This chapter is the book's strongest argument that **"best practice" is contingent on which constraint dominates**, not a universal ranking of good architectures. Nearly every other system in this book (object storage, payments, digital wallets) treats horizontal scaling across networked machines as an unquestioned good, because their dominant constraints are throughput and durability at a scale no single machine could serve, and milliseconds of added latency are an acceptable price for that scale. A stock exchange inverts the calculus: the absolute scale (billions of orders/day, hundreds of symbols) is comparatively modest by this book's standards, but the **tolerance for latency variance** is uniquely unforgiving, because latency differences of microseconds translate directly into real financial advantage for whoever is faster. Once that is the dominant constraint, "put everything in one process and remove the network" stops being an anti-pattern and becomes the correct engineering response — the same Event Sourcing and Raft tools from [[Chapter 12 - Digital Wallet|Chapter 12]] are reused, not because the pattern changed, but because the *transport* it rides on (network RPC vs. `mmap` shared memory) is swapped to fit the new dominant constraint.

## In your own words
*(Use this space to restate, in your own words, why the same Event Sourcing + Raft pattern from Chapter 12 works both over a network and over local shared memory — and what specifically would have to be true for it to stop working in either setting.)*

## Practical takeaways
- [ ] When 99th-percentile (not average) latency is the binding requirement, treat every network hop and disk write on the critical path as a cost to be actively removed, not just optimized.
- [ ] Reach for `mmap`-backed shared memory (or an equivalent zero-copy, zero-network mechanism) when multiple processes on the same machine need sub-microsecond communication.
- [ ] Pin single-threaded "application loop" processes to dedicated CPU cores when lock contention and context switches are themselves a measurable latency source.
- [ ] Recognize that Event Sourcing's core guarantee (deterministic replay from an immutable, ordered log) is transport-independent — it works identically over network RPC or local shared memory.
- [ ] Separate "functional determinism" (same output on replay) from "latency determinism" (stable 99th-percentile latency) — a system can have one without the other, and both need distinct engineering attention.
- [ ] Before automating failover, build operational confidence with manual failover and chaos engineering — don't assume automatic failure detection is safe on day one.

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact — this chapter's natural candidate is a tiny in-process order book (doubly-linked-list price levels, O(1) add/cancel/match) paired with a toy sequencer, since both are concrete, self-contained data structures described in enough detail to implement directly.
- Worth a dedicated cross-chapter note tracing "Event Sourcing across transports" — comparing [[Chapter 12 - Digital Wallet|Chapter 12]]'s network/Raft-over-RPC implementation against this chapter's `mmap`/Raft-over-shared-memory implementation, now that both exist side by side in the vault?
- Worth deciding whether to cover IEX's deliberate "speed bump" design as a short counter-example note, since it directly inverts this chapter's "latency is always bad" framing in a way worth preserving.

## Practice
- [[Chapter 13 - Exercises]] / [[Chapter 13 - Exercises - Answers]]
- [[Chapter 13 - Quiz]] / [[Chapter 13 - Quiz - Answers]]
- [[Chapter 13 - First-Principles Assignments]] / [[Chapter 13 - First-Principles Assignments - Answers]]

## Video
- (Search: "LMAX Disruptor pattern explained" / "how stock exchange matching engines work" / "Raft consensus algorithm" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1. LMAX exchange / open-source Disruptor
2. IEX ("Flash Boys Exchange")
3. NYSE matched volume statistics
4. HKEX daily trading volume statistics
5. All of the World's Stock Exchanges by Size
6. Denial of service attack
7. Market impact
8. FIX trading protocol
9. Event Sourcing (Martin Fowler)
10. CME Co-Location and Data Center Services
11. Epoch (Unix time)
12–13. Order book (concept references)
14. How to Build a Fast Limit Order Book
15. kdb+ and the q language
16. Latency Numbers Every Programmer Should Know
17. mmap
18. Context switch
19. Reliable User Datagram Protocol
20. Aeron (reliable UDP messaging library)
21. Chaos engineering
22–23. Raft (paper and slides)
24. CME supported matching algorithms
25. Dark pool
26. HdrHistogram
27. HotSpot JVM
28. Cache line padding
29. NACK-Oriented Reliable Multicast
30. AWS Coinbase case study

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The "remove the network from the critical path entirely" design — single server, `mmap`-backed shared memory, CPU-pinned single-threaded application loops — is the standout, because it's the one moment in the whole book where the standard distributed-systems instinct (scale out, add replicas, accept network latency) is correctly identified as the *wrong* tool for the constraint at hand, and the book explains precisely why.

## Related
- [[Chapter 12 - Digital Wallet]] — the direct predecessor for Event Sourcing, Command/Event/State, and Raft; this chapter reuses the identical pattern over local shared memory instead of network RPC.
- [[Chapter 11 - Payment System]] — wallet/fund-sufficiency checks here reuse that chapter's and Chapter 12's wallet design directly, cited explicitly in the text.
- [[Chapter 9 - S3-like Object Storage]] — Raft-based replication reused here for a fourth distinct purpose (event-log durability on a single-server exchange).
- [[System Design Interview Volume 2 - Cheat Sheet]]
