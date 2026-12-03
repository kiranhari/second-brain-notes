---
title: "Chapter 13 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 13
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 13 - Quiz - Answers

Answers to [[Chapter 13 - Quiz]].

## Medium

**M1. B.** No single tool handles every access pattern well, so applications end up combining specialized tools, each suited to a different part of the problem.

**M2. B.** A system of record is the single authoritative source every other derived data system (search index, cache, warehouse) ultimately traces back to.

**M3. A.** The kappa architecture runs both historical reprocessing and live event processing through the same engine, rather than maintaining two separate pipelines with duplicated logic.

**M4. A.** Federated databases unify reads across many underlying storage engines through one query interface. Unbundled databases unify writes across heterogeneous systems using CDC and event logs.

**M5. A.** The end-to-end argument holds that only the application at the true endpoints has enough information to completely and correctly implement a function like duplicate suppression; lower layers can only offer an incomplete, performance-improving version of it.

**M6. B.** Timeliness violations resolve on their own over time. Integrity violations are permanent and require explicit detection and repair, waiting alone never fixes them.

## Hard

**H1. B.** Two-phase commit coordinates between a database and its own transaction coordinator. It has no visibility into whether the end user's browser ever actually received a response, so it cannot prevent a client-side retry.

**H2. A.** Atomicity comes from the single, ordinary atomic write of the original request into one log shard. Everything downstream follows deterministically from that one atomic event, with no cross-shard transaction needed.

**H3. B.** When multiple concurrent requests claim the same unique value, the system must decide which one wins and which are rejected, deciding on one outcome among several conflicting proposals is exactly what consensus solves.

**H4. B.** Occasionally apologizing for a constraint violation (a refund, a discount, a rebooking) is often far cheaper than the cost of synchronous coordination needed to prevent that violation from ever happening in the first place.

**H5. B.** Even widely trusted databases like MySQL and PostgreSQL have shipped real bugs affecting uniqueness constraints and isolation guarantees in the past, so blind trust in any single system's promises is not warranted.

## Very Hard

**V1. A.** Logging what a user actually saw and queried, not just what was written, lets you later reconstruct the exact information that influenced a decision, supporting causality and provenance tracking.

**V2. B.** If friendship status and messages live in separately-ordered systems, the causal link between unfriending and the later message can be lost entirely, letting a notification service process the message-send event first, even though it genuinely happened after the unfriend event.

**V3. B.** The joke captures a real architectural pattern: keeping stateless application logic, echoing the lambda calculus's lack of mutable state, cleanly separate from stateful databases, rather than embedding arbitrary application code inside the database itself.
