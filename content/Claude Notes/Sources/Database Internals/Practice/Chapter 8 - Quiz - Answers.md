---
title: "Chapter 8 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 8 — Quiz — Answers

Questions in [[Chapter 8 - Quiz]].

## Medium

1. **B.** Distributed systems lack shared memory; each participant only has local state, and all coordination happens via message passing — unlike concurrent systems, which can share memory directly.
2. **B.** A fair-loss link gives the sender no way to determine whether a given message was actually delivered, lost, or still pending — that's precisely its defining weakness.
3. **B.** Idempotence (repeatable with no additional effect) is what makes retries safe without extra machinery like deduplication.
4. **B.** Backpressure slows producers to match the rate consumers can actually handle, rather than letting an unbounded queue mask the mismatch.
5. **B.** FLP Impossibility specifically shows that no deterministic protocol can guarantee bounded-time agreement under pure asynchrony, even tolerating just one crash — not that consensus is impossible in general.

## Hard

6. **B.** The acknowledgment itself travels over the same unreliable link and can be lost; without retransmission (for guaranteed eventual delivery) and deduplication (to handle the duplicates retransmission causes), delivery still isn't reliable.
7. **B.** A partition specifically involves one or more groups of participants becoming fully isolated and continuing to operate independently (risking conflicting results), which is a qualitatively different and more serious problem than ordinary transient packet loss or latency.
8. **B.** The chapter cites a real Apache Cassandra bug where schema propagation timing caused some nodes to encode and others to decode under different schema versions, producing corruption — a direct consequence of assuming metadata consistency without actually enforcing it.
9. **B.** Crash-stop assumes a failed process never resumes (algorithm correctness doesn't depend on recovery); crash-recovery assumes it can resume and continue, which requires durable state and an explicit recovery protocol.
10. **B.** Synchrony's bounded delivery time and relative process speed make "no response within the timeout" a meaningful signal; under asynchrony, with no such bound, a slow-but-alive process produces the identical observable signature as a crashed one.

## Very Hard

11. **B.** Partial synchrony assumes timing bounds hold most of the time rather than absolutely always, which better matches real networks (usually well-behaved, occasionally not) than either pure extreme — making it the practical basis most real algorithms are actually designed under.
12. **B.** Most algorithms reason about a fixed, known process membership and exact tolerable-failure counts; substituting a "new" identity for a recovered process changes what the algorithm perceives as its membership, rather than genuinely modeling the same process resuming its prior role — so it isn't equivalent to true crash-recovery semantics.
13. **B.** Backoff increases the wait between a single client's retries (avoiding compounding an already-struggling server's load); jitter randomizes that wait across different clients specifically to prevent many clients retrying in a synchronized burst.
14. **B.** A link can deliver a message more than once, but if the processing layer deduplicates (so the application only acts on it once), the practical effect — exactly-once processing — is achieved without requiring the underlying transport itself to guarantee no duplication.
15. **B.** A node sending corrupted, self-contradictory, protocol-mimicking messages is actively contradicting the algorithm rather than simply going silent — this is a Byzantine fault, which an algorithm built only for the crash-fault model is not designed to handle and may behave incorrectly in response to.
