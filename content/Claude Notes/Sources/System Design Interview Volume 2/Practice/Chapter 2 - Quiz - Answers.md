---
title: "Chapter 2 — Quiz — Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 2 — Quiz — Answers

Back to quiz: [[Chapter 2 - Quiz]]

## Medium

**M1. B.** Maintaining a persistent direct connection to every nearby friend simultaneously is impractical on a battery- and connectivity-constrained mobile device. (A, C, D are not reasons the book gives.)

**M2. B.** The TTL marks the cached location as expired (and the user as inactive) if not refreshed; every location update resets it. (A, C, D are unrelated to what TTL does here.)

**M3. B.** The feature only cares about a user's *current* location; a brief gap while the cache refills after a crash is an acceptable tradeoff for the simplicity and speed of a non-durable cache. (A is false — Redis supports persistence options, just unused here for this purpose; C is false; D conflates the live cache with the separate history database, which serves a different purpose.)

**M4. B.** Draining means no new connections are routed to the node while letting its existing persistent connections finish naturally (or closing after a bounded wait) before removal — necessary because WebSocket servers are stateful. (A, C, D are not what draining refers to.)

## Hard

**H1. B.** A ring resize changes key-to-server assignment for a meaningful fraction of existing channels (not just the new servers' share), so many already-established subscriptions must be migrated via resubscription; replacing one dead server only affects that server's own channels. (A, C, D are false — consistent hashing specifically avoids needing a "full migration," and replacing a dead node is explicitly described as low-risk, not equivalent to a resize.)

**H2. B.** ~13M pushes/sec against a conservative ~100K/sec-per-server estimate implies needing on the order of 130 servers for CPU/throughput, while the ~200GB memory need fits in about 2 servers of 100GB each — the throughput requirement dominates by roughly two orders of magnitude. (A overstates the memory constraint relative to CPU; C is false — pub/sub messages aren't persisted; D ignores the chapter's explicit calculation.)

**H3. B.** Since creating a pub/sub channel is cheap and memory for inactive subscriptions is small, always-subscribe avoids the complexity of detecting when a friend comes online/offline and dynamically managing subscriptions — a clean simplicity-for-memory tradeoff the chapter states explicitly. (A, C, D are not reasons given in the text.)

## Very Hard

**V1. B.** The subscriber list per channel is state that lives on a specific server; resizing the ring moves many channels to different servers, and every affected subscriber must be coordinated through an unsubscribe/resubscribe cycle — this coordination requirement is what makes the cluster behave like stateful infrastructure despite stateless message payloads. (A is false; C and D are not relevant claims from the chapter.)

**V2. B.** A follower-model channel (one celebrity's updates, millions of followers) concentrates enormous fan-out onto whichever single server hosts that one channel on the hash ring — the chapter's bounded-friend-cap argument specifically relies on *symmetric, capped* relationships spreading load across many channels/servers; a single high-fan-in channel breaks that assumption entirely, which is exactly why the chapter explicitly excludes the follower model ("We are not talking about a follower model in which a celebrity could have millions of followers"). (A, C, D are false or irrelevant.)

**V3. B.** Erlang/OTP's runtime is purpose-built for large numbers of lightweight, distributable, supervised processes with native subscription primitives — meaning the hard problems the Redis-based design solves with custom infrastructure (consistent hashing, a separate service discovery component, manual resubscription orchestration) are closer to built-in, battle-tested capabilities of the Erlang ecosystem itself, potentially reducing (not eliminating) the bespoke operational burden described earlier in the chapter. (A is false — Erlang processes distribute across servers routinely; C and D misstate what Erlang actually removes.)
