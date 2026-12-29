---
title: "Lecture 6 - Exercises"
tags: [practice, exercises, mit-6824, lecture6]
---

# Lecture 6 — Exercises

No answers here — see [[Lecture 6 - Exercises - Answers]].

1. **Trace the split-brain scenario.** Using the lecture's two-server replicated test-and-set example (both start at state 0), walk through exactly what happens if the network partitions and client A talks only to server 1 while client B talks only to server 2, both issuing `TestAndSet`. Explain precisely what each client believes afterward, and why this would be catastrophic if this test-and-set service were backing VMware FT.

2. **Design a 7-server quorum system.** For `N=7` servers, what is the majority size? How many simultaneous server failures can the system tolerate while still being able to elect a leader and commit entries? Explain, in your own words, why a network partition can never produce two groups that both reach that majority size.

3. **Explain the piggybacked commit index.** Why doesn't Raft send a separate, explicit "this entry is now committed" RPC to followers? Walk through what could go wrong (in terms of extra messages or round-trips) if it did, and what the actual mechanism is instead.

4. **Trace the `Start()` / apply-channel interface for a `Get` request.** A client sends a `Get(key)` request to the leader. Walk through, step by step, everything that happens from the moment the RPC arrives at the key-value layer to the moment the client receives a reply — being explicit about exactly when (if ever) the key-value layer is allowed to read its own local table and reply.

5. **Design a flow-control fix.** The lecture states that base Raft has no flow-control mechanism to stop an overloaded follower's unexecuted backlog from growing unboundedly. Sketch (in plain English, no code required) one additional message type or field that could let the leader detect this and slow down.

6. **Reason about election timeout tuning.** Suppose heartbeats are sent every 50ms, and the average RPC round-trip time between any two servers is about 5ms. Propose a minimum and maximum election timeout value, and justify each choice using the two tuning considerations the lecture describes (heartbeat-interval safety margin, and split-vote avoidance via gap-over-round-trip-time).
