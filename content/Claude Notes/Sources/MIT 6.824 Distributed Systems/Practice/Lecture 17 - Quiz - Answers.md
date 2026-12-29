---
title: "Lecture 17 - Quiz - Answers"
tags: [book-notes, practice, mit-6824, lecture17]
---

# Lecture 17 — Quiz — Answers

Quiz: [[Lecture 17 - Quiz]]. Note: [[Lecture 17 - COPS Causal Consistency]].

## Medium

**M1. B.** The lecture states directly: "what we really want is a system that can have local reads and local rights" — neither reads nor writes should ever require the client to wait on a remote datacenter. (A), (C), (D) are not goals discussed anywhere in the lecture.

**M2. C.** That's the literal definition given: "if things settle down... I'm an eventually consistent system ought to end up with the same value stored at all of the replicas." (A) and (B) are explicitly false — there's no order guarantee at all under eventual consistency. (D) is never stated.

**M3. A.** This is exactly the worked example: client C2 can see the photo_list already updated to reference the new photo, then `get` that photo key and find nothing there yet, because the photo write hasn't arrived at that datacenter. (B)-(D) don't match the scenario described.

**M4. B.** The context is "key-version pairs" the client has read or (per section 9) most recently written — not full value copies (A), not session metadata (C), and not a cryptographic structure (D).

**M5. B.** The low bits are "just to cause all pipe signs from different data centers or different servers to be [unique]" — a deterministic tiebreaker so two writes that land on the exact same timestamp don't collide. Not encryption (A), not shard ownership (C), not compression (D).

**M6. C.** The Lamport-clock/`Tmax` scheme exists precisely so a fast-clocked datacenter's inflated timestamps don't force every other datacenter to "wait for all the [other] servers['] [clocks] to catch up to the minute[s]-fast server's clock before anybody else can do the write." It doesn't eliminate version numbers (A), doesn't guarantee real-time ordering (B — causal consistency explicitly has no relationship to real time), and doesn't make replication synchronous (D).

**M7. C.** "The paper uses is the last Raider [writer] wins... datacenter 3 will simply throw away the data with the lower timestamp and accept the data with the higher." Not automatic merging (A — explicitly flagged as NOT what happens, e.g. the counter example), not rejection (B), and not "first received" (D — it's deterministic by version number, not arrival order, which is the whole point: every datacenter must reach the same answer regardless of arrival order).

## Hard

**H1. B.** `sync` "waits until all data centers['] copies of key K are at least up to date as of the specified version number" — a blocking barrier, not a deletion (A), not a non-blocking promise (C), and unrelated to leader election (D, which doesn't appear in this lecture at all).

**H2. C.** The lecture's stated reason for rejecting the log-server design: "as the system grows there get to be more and more shards a single log server may stop being fast enough to process all these [writes]." It does preserve order (contradicting A) and does avoid client blocking (contradicting B, since puts "can return as soon as the data is sitting in the log"), and clock sync (D) isn't the issue raised.

**H3. B.** Per section 9's optimization, after a `put`, the context collapses to just that put's own version — `{Y: v7}`. X doesn't need to be restated because Y's own write already carried X as a dependency, so any datacenter waiting on Y is transitively already waiting on X. (A) re-includes X redundantly (harmless but not what the optimization does); (C) and (D) are wrong — Y absolutely must appear since the put-then-put forms a program-order dependency.

**H4. C.** Genuinely concurrent, unrelated writes by different clients carry no ordering obligation under causal consistency — that's the entire point of the "concurrent operations get no guarantee" clause, and it's what gives COPS its parallelism (see VH3). (A), (B), and (D) are all explicitly covered by the program-order, reads-from, and transitivity rules respectively.

**H5. B.** The phone-call example exists specifically to show COPS "is sort of enforcing causal consistency but only for the... kinds of causation [it] is directly aware of" — it has no way to know about out-of-band channels. (A), (C), (D) mischaracterize the example; nothing about client count, phone reliability, or a central log server is the actual point.

**H6. B.** This is the core architectural distinction drawn in sections 6-7: the log-server design forces every write through one serializing point to establish order; COPS instead attaches dependency metadata directly to each write so order can be checked locally at the receiving shard, with no single bottleneck. (C) is backwards — neither design requires client-side waiting on puts (that's straw man 2's `sync`, a third design). (D) is false — both designs, as taught, aim at causal-style guarantees, not full linearizability vs. eventual consistency.

## Very Hard

**VH1. B.** The counter-example works specifically because causal consistency only orders operations connected by program order or reads-from; a reader's own prior `get(ACL)` has no causal relationship to a *different* client's subsequent, concurrent update that removes them from the ACL and adds a new photo — so nothing in the causal-consistency model prevents that update from landing in between the reader's two reads. (A) is false (reading two keys is fine in general); (C) and (D) misstate mechanisms not actually at play here.

**VH2. B.** This is precisely the "cascading dependency wait" the lecture names as a real, acknowledged cost: "if it's arrived if the update for X is arrived but itself is waiting for some other dependency then we may get these cascading dependency waits." Z's own dependency list only names X explicitly (per the section-9 optimization), but X's shard won't apply X until A arrives, so Z effectively cannot be revealed either, even though Z's own metadata never mentions A. This is by design, not a bug — (A), (C), and (D) all describe behaviors the lecture explicitly says do NOT happen (no shortcuts, no active fetching mechanism described, no stale-value substitution).

**VH3. B.** The lecture's own reasoning: "there's no causal relationship between the put of Y and any of the actions of client one and so the cops is allowed to do all the work associated with the put of Y completely independently" — whereas "in a linearizable system the fact that this put Y came after the put of X in real time actually imposes some requirements." The parallelism gain comes specifically from *not* coordinating unrelated operations, which linearizability's single global real-time order structurally cannot avoid. (A) misstates the tradeoff (lost writes are a separate, acknowledged cost of LWW, not the source of parallelism); (C) and (D) are not mechanisms discussed in the lecture.

**VH4. B.** Combining the note's section 10 (COPS only sees causality it can directly observe) and section 11 (real-world context-stitching across servers is a genuine deployment obstacle): resetting context on every reconnect means any causal relationship the client itself built up before the reconnect is silently forgotten by the library, even though, from the user's actual perspective, nothing about the real causal relationship between their own actions changed. This is a sharper, connection-churn-driven version of exactly the "different web servers across requests" problem the lecture raises as a real adoption obstacle — it is not full causal consistency (contradicting A), not an upgrade to linearizability (contradicting C, which would require strictly MORE ordering guarantees, not fewer), and it is a correctness/consistency issue, not merely a performance one (contradicting D).
