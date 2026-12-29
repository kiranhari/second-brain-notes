---
title: "Chapter 13 - Quiz"
chapter: 13
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/13]
---

See [[Chapter 13 - Stock Exchange]]. Answers: [[Chapter 13 - Quiz - Answers]].

## Medium

**M1.** What is the key difference between a limit order and a market order?
- A) A limit order always executes immediately; a market order might not
- B) A limit order specifies a fixed price and may not fully fill; a market order has no price and executes immediately at the prevailing price
- C) Market orders are only available to institutional clients
- D) There is no functional difference, only a naming convention

**M2.** Why must the order manager run risk checks and wallet checks before sending an order to the matching engine?
- A) To slow down high-frequency traders deliberately
- B) To ensure the order complies with trading limits and that sufficient funds are available, preventing invalid trades from ever reaching the matching core
- C) Because the matching engine cannot process more than one order per second
- D) Risk checks are only required for institutional clients

**M3.** What does the sequencer stamp on both incoming orders and outgoing executions?
- A) A timestamp only
- B) A strictly sequential sequence ID, so that gaps (missing messages) are easily detected and replay is deterministic
- C) A digital signature
- D) The client's account balance

**M4.** Why does the chapter use a doubly-linked list, not a plain list, inside each order book price level?
- A) Doubly-linked lists use less memory
- B) It allows O(1) time complexity for adding (tail), matching (head), and canceling (direct unlink) orders
- C) Plain lists cannot store price information
- D) Doubly-linked lists are required by the FIX protocol

## Hard

**H1.** Why does `mmap` over `/dev/shm` provide a latency advantage over a conventional network call between two processes?
- A) `/dev/shm` compresses data automatically
- B) It maps a file into process memory with no disk I/O (since `/dev/shm` is memory-backed) and no network round trip, since both processes are on the same machine
- C) `mmap` automatically batches requests to reduce count
- D) It replaces TCP with a faster custom protocol

**H2.** Why does the chapter embed the order manager as a reusable library inside each component rather than running it as one centralized service?
- A) Centralized services are not supported by `mmap`
- B) A centralized order manager would force latency-insensitive components (like the reporter) to share the same access path as latency-critical ones, and would add a network hop for every state query
- C) Libraries are always more secure than services
- D) The chapter never explains this design choice

**H3.** Why is CPU pinning combined with a single-threaded application loop specifically effective for reducing 99th-percentile latency, not just average latency?
- A) It makes the average case faster but has no effect on tail latency
- B) By eliminating context switches and lock contention, it removes two major sources of unpredictable, high-variance delay — which is what causes tail-latency spikes, not just steady-state slowness
- C) CPU pinning only affects memory allocation speed
- D) It reduces the number of CPU cores needed, which has no latency effect

## Very Hard

**VH1.** Why does the chapter conclude that Raft-based replication is necessary in addition to (not instead of) the simple hot-warm design?
- A) Hot-warm is deprecated and no longer used in production
- B) Hot-warm only protects against a single instance failing; if a correlated failure (e.g., a bug) takes down both the hot primary and its one warm backup, there's no further protection, whereas Raft's majority-quorum model tolerates multiple simultaneous node failures
- C) Raft replaces the need for an event store entirely
- D) Hot-warm cannot be used across data centers under any circumstances

**VH2.** The chapter distinguishes functional determinism from latency determinism. Why can a system have strong functional determinism while still suffering from a latency-determinism problem?
- A) It cannot — the two are the same property measured differently
- B) Functional determinism is about whether replaying the same ordered events always produces the same result; latency determinism is about whether each operation consistently takes about the same time to execute — a system can always produce correct results (e.g., via Event Sourcing replay) while still exhibiting inconsistent processing times (e.g., due to JVM garbage-collection pauses)
- C) Latency determinism is only relevant for reporting flows, never the critical trading path
- D) Functional determinism automatically guarantees latency determinism as a mathematical consequence
