---
title: "Chapter 9 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 9 — Quiz

No answers here — see [[Chapter 9 - Quiz - Answers]].

## Medium

1. What is the difference between liveness and safety for a failure detector?
   - A) Liveness and safety are synonyms
   - B) Liveness requires that a real failure eventually be detected; safety requires that a process marked dead actually be dead
   - C) Liveness only applies to synchronous systems
   - D) Safety requires fast detection; liveness requires accuracy

2. What is the fundamental tradeoff a failure detector cannot escape?
   - A) Storage space vs. CPU usage
   - B) Accuracy vs. efficiency — it cannot be both perfectly accurate and maximally fast
   - C) Read latency vs. write latency
   - D) Compression ratio vs. decompression speed

3. What is the difference between a ping and a heartbeat?
   - A) They are identical mechanisms
   - B) A ping actively queries a peer and expects a reply; a heartbeat is the peer proactively announcing its own aliveness
   - C) Heartbeats only work in synchronous systems
   - D) Pings cannot be used for failure detection

4. What does SWIM's outsourced heartbeat mechanism add beyond a direct ping?
   - A) Encryption of heartbeat messages
   - B) Asking random other members to probe a suspected process indirectly before declaring it failed
   - C) A requirement that all processes know the full membership list
   - D) A guarantee of zero false positives

5. What does a phi-accrual failure detector output, instead of a binary up/down status?
   - A) A list of all known processes
   - B) A continuous suspicion score (φ) reflecting how confident the detector is that the process has failed
   - C) The exact cause of the suspected failure
   - D) A cryptographic proof of liveness

## Hard

6. Why does the timeout-free Heartbeat algorithm (Aguilera et al.) not rely on timeouts at all?
   - A) It assumes all processes share a perfectly synchronized clock
   - B) It uses propagated heartbeat counters over fair paths, operating correctly under pure asynchronous assumptions without needing a timing bound
   - C) It only works in networks with zero message loss
   - D) It replaces heartbeats with a central coordinator

7. Why can gossip-style failure detection correctly avoid marking a process dead when only a single direct link has failed?
   - A) Gossip does not use links at all
   - B) Liveness information propagates transitively through other cluster members, so a process's updated counter can still reach an observer through an indirect path even if the direct link is broken
   - C) Gossip only detects failures, never link issues
   - D) Gossip requires a fully connected network topology

8. What is the core mechanism FUSE uses to propagate a failure signal?
   - A) A dedicated reliable broadcast protocol
   - B) The absence of communication itself — a process that cannot reach a failed peer stops responding to its own incoming pings, cascading the appearance of failure outward
   - C) A centralized failure registry
   - D) Cryptographic failure certificates

9. Why is a single-observer, direct-ping failure detector's accuracy limited compared to outsourced or gossip-based approaches?
   - A) It uses more bandwidth than other approaches
   - B) It only reflects one process's direct view, with no way to incorporate corroborating or contradicting information from other processes' perspectives
   - C) It cannot be implemented over TCP
   - D) It requires Byzantine fault tolerance

10. What result does Chandra and Toueg's 1996 paper establish about failure detectors and consensus?
    - A) Consensus requires a perfectly accurate failure detector
    - B) Consensus is solvable even with a failure detector that makes an infinite number of mistakes, as long as it eventually stops suspecting at least one correct process forever
    - C) Failure detectors are unnecessary for consensus
    - D) Consensus is impossible in any asynchronous system, regardless of failure detectors

## Very Hard

11. A system uses a fixed, short timeout for failure detection to minimize detection latency. Under what specific network condition would this design produce the highest rate of false positives, and why?
    - A) Under perfectly stable, low-latency conditions
    - B) Under conditions with high, variable latency or transient congestion, since genuine (slow but real) responses are more likely to arrive after the short timeout has already elapsed
    - C) Under conditions with no network traffic at all
    - D) False positive rate is independent of network conditions

12. Why does the book frame FUSE's tendency to convert a single-link failure into a group-wide failure as potentially either a downside or an advantage, depending on the application?
    - A) Because FUSE never actually causes this behavior
    - B) Because some applications need strict isolation of individual failures (where this is a cost), while others specifically want conservative, "fail the whole group if anything looks wrong" behavior (where this is a desirable safety margin)
    - C) Because this only happens in synchronous systems
    - D) Because FUSE always correctly distinguishes link failures from process failures

13. A phi-accrual detector's sliding window of heartbeat arrival times is modeled using a particular statistical distribution to predict the next expected arrival. What is the direct consequence of this distribution poorly matching real-world arrival patterns?
    - A) The detector will refuse to operate
    - B) The computed suspicion score φ will be miscalibrated — either too sensitive (frequent false positives) or too lax (slow real-failure detection) relative to actual network behavior
    - C) The detector automatically switches to a timeout-free algorithm
    - D) This has no effect, since φ is computed independently of the distribution model

14. Why does the chapter emphasize that all the failure-detection algorithms discussed assume the absence of Byzantine failures?
    - A) Because Byzantine failures are impossible in distributed systems
    - B) Because these algorithms rely on processes honestly reporting their own and others' state (e.g., accurate heartbeat counters, honest relay of probe results); a process that deliberately lies could defeat the detection mechanisms described
    - C) Because Byzantine fault tolerance makes failure detection unnecessary
    - D) Because synchronous systems cannot have Byzantine failures

15. Comparing direct pinging, outsourced heartbeats (SWIM), and gossip-style detection, what is the general pattern in how each trades message overhead for detection reliability?
    - A) All three have identical message overhead and reliability
    - B) Direct pinging has the lowest overhead but is most vulnerable to single-link false positives; outsourced heartbeats add targeted indirect probes for better accuracy at moderate added cost; gossip spreads a shared view cluster-wide for the most robust detection at the highest (though still linearly-bounded) message cost
    - C) Gossip has the lowest overhead of the three
    - D) Outsourced heartbeats require no additional messages beyond direct pinging
