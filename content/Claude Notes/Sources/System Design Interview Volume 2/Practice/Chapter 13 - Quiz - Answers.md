---
title: "Chapter 13 - Quiz - Answers"
chapter: 13
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/13]
---

Quiz: [[Chapter 13 - Quiz]].

## Medium
- **M1: B.** A limit order specifies a fixed price and may not fully fill; a market order has no price and executes immediately at the prevailing price.
- **M2: B.** To ensure the order complies with trading limits and that sufficient funds are available, preventing invalid trades from ever reaching the matching core.
- **M3: B.** A strictly sequential sequence ID, so that gaps are easily detected and replay is deterministic.
- **M4: B.** It allows O(1) time complexity for adding (tail), matching (head), and canceling (direct unlink) orders.

## Hard
- **H1: B.** It maps a file into process memory with no disk I/O (since `/dev/shm` is memory-backed) and no network round trip, since both processes are on the same machine.
- **H2: B.** A centralized order manager would force latency-insensitive components (like the reporter) to share the same access path as latency-critical ones, and would add a network hop for every state query.
- **H3: B.** By eliminating context switches and lock contention, it removes two major sources of unpredictable, high-variance delay — which is what causes tail-latency spikes, not just steady-state slowness.

## Very Hard
- **VH1: B.** Hot-warm only protects against a single instance failing; if a correlated failure takes down both the hot primary and its one warm backup, there's no further protection, whereas Raft's majority-quorum model tolerates multiple simultaneous node failures.
- **VH2: B.** Functional determinism is about whether replaying the same ordered events always produces the same result; latency determinism is about whether each operation consistently takes about the same time to execute — a system can always produce correct results while still exhibiting inconsistent processing times.
