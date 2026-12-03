---
title: "Chapter 9 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 9 — Quiz — Answers

Questions in [[Chapter 9 - Quiz]].

## Medium

1. **B.** Liveness demands eventual detection of real failures; safety demands that any process marked dead actually is dead — the chapter's formal definitions for these two properties.
2. **B.** The chapter states it's provably impossible to build a failure detector that is both perfectly accurate and maximally efficient simultaneously.
3. **B.** A ping is an active query expecting a reply; a heartbeat is the monitored process proactively announcing its own liveness without being asked.
4. **B.** SWIM's outsourced heartbeats ask random other members to independently probe a suspected process, incorporating indirect reachability evidence before a failure is declared.
5. **B.** Phi-accrual outputs a continuous suspicion score φ rather than a binary alive/dead classification, letting the detector adapt to observed network conditions.

## Hard

6. **B.** The Heartbeat algorithm propagates counters over fair paths and works correctly under pure asynchronous assumptions, with no reliance on bounded delivery time or timeouts at all.
7. **B.** Because liveness information is relayed transitively through other members (not just the two directly affected processes), an observer can still learn a process is alive via an indirect path even when its own direct link to that process is broken.
8. **B.** FUSE propagates failure through quiescence itself — a process unable to reach a failed peer stops responding to its own pings, cascading the appearance of failure to whoever depends on it.
9. **B.** A single-observer direct-ping detector only has its own vantage point to go on, with no mechanism to incorporate what other processes independently observe about the same suspected peer.
10. **B.** Chandra and Toueg show consensus remains solvable even with a failure detector that makes infinitely many mistakes, as long as it eventually stops permanently (incorrectly) suspecting at least one correct process.

## Very Hard

11. **B.** Under high or variable latency/congestion, genuine (but delayed) responses are more likely to still be in transit when a short, fixed timeout expires, causing the detector to wrongly mark live processes as failed.
12. **B.** Different applications have different tolerances for false positives versus the risk of a partial, undetected failure — some want strict per-process isolation (where cascading to group failure is a cost), others prefer a conservative "treat any uncertainty as a full-group problem" stance (where the same behavior is a feature).
13. **B.** If the assumed distribution doesn't match real arrival patterns, the computed φ values will be systematically off — either triggering too many false positives (overly sensitive) or missing/delaying real failures (overly lax) relative to what's actually happening on the network.
14. **B.** These algorithms depend on processes honestly reporting heartbeat counters and probe results; a process that deliberately falsifies this information (a Byzantine fault) could defeat the detection logic these algorithms rely on, which is why they're explicitly scoped to exclude that failure mode.
15. **B.** Direct pinging is cheapest but most vulnerable to single-link false positives; SWIM adds a moderate number of targeted indirect probes for better accuracy; gossip spreads a shared cluster-wide view at higher (but still linearly bounded) message cost for the most robust detection — a clear overhead-vs-reliability progression across the three approaches.
