---
title: "Lecture 17 - Quiz"
tags: [book-notes, practice, mit-6824, lecture17]
---

# Lecture 17 — Quiz (COPS, Causal Consistency)

No answers here — see [[Lecture 17 - Quiz - Answers]]. Back to the note: [[Lecture 17 - COPS Causal Consistency]].

## Medium

**M1.** What is the primary performance goal that motivates COPS's entire design, as stated at the start of the lecture?
A. Minimizing total storage used across all datacenters
B. Making both reads AND writes purely local to a datacenter, with no client-side wait on remote datacenters
C. Eliminating the need for version numbers entirely
D. Guaranteeing that every datacenter has identical clocks

**M2.** Under plain eventual consistency (straw man 1), what guarantee does the system actually make?
A. All writes are applied in the exact order clients issued them, everywhere
B. Reads always return the most recently written value system-wide
C. If writes stop and all pending messages eventually arrive, all replicas will eventually hold the same data
D. Writes to different keys are always applied in alphabetical key order

**M3.** In the photo/photo-list anomaly (straw man 1), what specifically can a remote reader observe?
A. The photo list updated to include a new photo, but the photo itself not yet present
B. The photo present, but the photo list permanently missing the entry
C. Two different versions of the same photo simultaneously
D. The write being rejected with an error

**M4.** What does a COPS client's "context" actually consist of?
A. A full copy of every value the client has ever read
B. A list of key-version pairs the client has read or written, used to build dependency lists for future writes
C. The client's own IP address and session ID only
D. A cryptographic hash of all prior operations

**M5.** What is the purpose of appending a datacenter ID to the low bits of a wall-clock-based version number?
A. To encrypt the version number
B. To break ties deterministically when two writes get the same timestamp
C. To identify which shard owns the key
D. To compress the version number for network transmission

**M6.** What problem do Lamport clocks (the `Tmax` scheme) solve that plain wall-clock timestamps don't?
A. They eliminate the need for any version numbers at all
B. They guarantee writes are applied in real-time order
C. They prevent a datacenter with a fast clock from forcing every other datacenter's writes to stall waiting to "catch up"
D. They make replication fully synchronous

**M7.** What is COPS's policy for resolving two genuinely concurrent (non-causally-related) writes to the same key?
A. Both writes are merged automatically into a combined value
B. The write is rejected and the client must retry
C. Last-writer-wins, using the (Lamport-clock-based) version number as the deterministic tiebreaker
D. Whichever datacenter receives the write first always wins

## Hard

**H1.** In straw man 2 (sync barriers), what does `sync(key, version)` actually do?
A. It deletes all older versions of the key from every datacenter
B. It blocks until every datacenter's copy of that key is known to be at least as new as the given version
C. It returns immediately with a promise that resolves later
D. It forces a new leader election among the datacenters

**H2.** Why did the lecture reject the single-per-datacenter-log-server design (an intermediate idea on the way to COPS)?
A. It couldn't guarantee any ordering at all
B. It required clients to block on every write
C. A single log server (on both sending and receiving ends) becomes a scalability bottleneck as shard count and write rate grow
D. It required perfectly synchronized clocks across datacenters

**H3.** A client does `get(X)` (returns v2), then `put(Y, ...)` (assigned v7). Per the section-9 optimization, what dependency list is attached to a *subsequent* `put(Z, ...)` by the same client, assuming no further gets occurred in between?
A. `{X: v2, Y: v7}` — both prior operations
B. `{Y: v7}` only — X is implied transitively through Y
C. `{X: v2}` only — Y is irrelevant since it was a write, not a read
D. An empty dependency list, since Z is unrelated to X and Y

**H4.** Which of the following is explicitly NOT something plain (non-GT) causal consistency, as defined by the lecture's dependency rules, requires ordering?
A. Two writes by the same client, one after the other
B. A write by one client and a later read of that value by another client
C. Two writes by two different clients with no reads-from relationship between them (genuinely concurrent)
D. A chain of three operations connected transitively through dependency rules

**H5.** Why does the lecture's "phone call" example show a limitation of COPS's causal consistency?
A. Because COPS cannot track dependencies across more than two clients
B. Because COPS only tracks causality conveyed through its own get/put API, and is blind to causality conveyed through channels (like a phone call) it never observed
C. Because phone calls are inherently unreliable compared to network messages
D. Because COPS requires all communication to go through a central log server

**H6.** What is the core difference between how COPS (non-GT) and a central-log-server design both solve the ordering problem?
A. They are functionally identical in every respect
B. COPS conveys order via per-write dependency metadata attached to the data itself, avoiding any single serializing bottleneck; the log-server design serializes all writes through one server/log
C. COPS requires clients to wait; the log-server design does not
D. The log-server design is causally consistent; COPS is only eventually consistent

## Very Hard

**VH1.** In the photo-list + ACL example (section 10), why does reading the ACL first and then the photo list fail to guarantee safety, even under causal consistency?
A. Because causal consistency doesn't support reading two different keys at all
B. Because a concurrent update (removing the reader from the ACL and adding a new private photo) can land between the two reads, and neither operation is causally dependent on the client's own prior read of the ACL — so causal consistency imposes no ordering preventing this race
C. Because the ACL and photo list are always stored on different shards and can never be read consistently
D. Because COPS always applies writes in last-writer-wins order regardless of dependencies

**VH2.** Suppose key Z depends on key X, and X itself (unbeknownst to Z's dependency list, due to the section-9 optimization) depends on key A. A remote datacenter has received Z's write (with dependency only on X) and X's write (with dependency on A), but NOT A's write yet. What happens, and why is this consistent with — not a violation of — the model as taught?
A. Z is applied immediately since its own explicit dependency (X) technically "arrived"; this is correct behavior
B. Z must remain held, because X itself cannot be applied until A is applied, so transitively Z cannot be applied until A arrives either — this cascading wait is an acknowledged, intentional cost of the design, not a bug
C. The system detects the missing A and immediately requests it from the origin datacenter before continuing, resolving the wait instantly
D. Z is applied using a default/stale value for X until A arrives

**VH3.** Why does the lecture argue that causal consistency can offer *more* parallelism than a linearizable system, using the "put(X), put(Z) by client 1" vs. "put(Y) by client 2" example?
A. Because causal consistency allows writes to be lost without consequence
B. Because linearizability requires a single global order for ALL operations regardless of relatedness, forcing coordination even between operations with no actual relationship; causal consistency only orders operations that are actually causally related, letting unrelated operations (like put(Y)) proceed with zero coordination against the others
C. Because causal consistency uses more datacenters than linearizable systems
D. Because linearizable systems cannot use sharding

**VH4.** A system claims to offer "causal consistency" but its client library resets its tracked context to empty every time the underlying HTTP connection is re-established (which happens frequently due to load balancing). Combining this lecture's section 10 and section 11 material, what is the most precise characterization of the resulting guarantee?
A. The system still offers full causal consistency, since the API contract hasn't changed
B. The system offers, at best, causal consistency only within the lifetime of a single unbroken connection — across reconnects, causality the client itself experienced can be silently lost, which is exactly the real-world adoption obstacle (context-stitching across servers) the lecture identifies, compounded by the connection churn making it worse than the lecture's own web-server example
C. The system has actually upgraded to linearizability, since resetting context forces stronger ordering
D. This has no effect on consistency, only on performance
