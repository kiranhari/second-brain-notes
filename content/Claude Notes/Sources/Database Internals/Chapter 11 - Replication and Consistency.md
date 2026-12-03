---
title: "Chapter 11 — Replication and Consistency"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 11
tags: [book-notes, distributed-systems, replication, consistency-models, crdt]
status: done
---

# Chapter 11 — Replication and Consistency

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 11: "Replication and Consistency," pages 215–242. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Consistency models exist on a precise spectrum from "every operation looks instantaneous and globally ordered" (linearizability) down to "it'll even out eventually, trust the reconciliation logic" (eventual consistency) — and every real system's position on that spectrum is a deliberate, nameable trade of synchronization cost against availability and latency, not an accident of implementation quality.

## Why this matters
This chapter is the conceptual bridge from [[Chapter 10 - Leader Election|Chapter 10]]'s single-value agreement problem to [[Chapter 13 - Distributed Transactions|Chapter 13]] and [[Chapter 14 - Consensus|Chapter 14]]'s full machinery: replication is *why* consistency models matter (multiple copies of data need rules for how they can legitimately disagree, and for how long), and this chapter gives the precise vocabulary — CAP, linearizability, sequential/causal consistency, session models, quorums, CRDTs — that every later distributed-database design decision in the book gets evaluated against.

## Direct quotes from the source
> [!quote] On why replication isn't trivial
> "Updating multiple copies of data atomically is a problem equivalent to consensus, [so] it might be quite costly to perform this operation for every operation in the database. We can explore some more cost-effective and flexible ways to make data look consistent from the user's perspective, while allowing some degree of divergence between participants."

> [!quote] On CAP's actual scope
> "Availability requirement is impossible to satisfy in an asynchronous system, and we cannot implement a system that simultaneously guarantees both availability and consistency in the presence of network partitions... CAP conjecture is sometimes illustrated as a triangle... However, while we can turn a knob and trade consistency for availability, partition tolerance is a property we cannot realistically tune or trade for anything."

> [!quote] On the real purpose of consistency models
> "Consistency models describe rules that operations on data have to follow, but their scope is limited to a specific system. Stacking systems with weaker guarantees on top of ones with stronger guarantees or ignoring consistency implications of underlying systems may lead to unrecoverable inconsistencies and data loss."

## The chapter in full (so you never need to go back to the source)

### Replication, availability, and CAP
**Fault tolerance** means continuing to operate correctly despite component failures — achieved via redundancy, usually made transparent to the user. **Data replication** maintains multiple copies specifically to enable this. The book flags a crucial scoping fact up front: atomically updating every replica on every single operation is equivalent in difficulty to solving **consensus** — so doing that on *every* write would be prohibitively costly, motivating the whole chapter's search for cheaper, more relaxed consistency guarantees. Geo-replication specifically buys both failure isolation (surviving a whole datacenter's loss) and latency reduction (placing data physically near clients).

**CAP** (Brewer's conjecture, formalized by Gilbert & Lynch): you cannot simultaneously guarantee full **Consistency** (linearizability) and full **Availability** (every non-failing node eventually responds) in the presence of **network Partitions** — and partition tolerance, unlike the other two, isn't really a dial you can turn down; real networks *will* partition, so the only genuine choice is between CP (fail requests rather than risk inconsistency) and AP (serve potentially inconsistent values rather than fail). The book is careful about CAP's actual scope: it addresses partitions specifically, not crashes or other failure types, and its definitions of "consistency" and "availability" are narrower and stricter than their colloquial/ACID usage (CAP consistency = linearizability specifically; CAP availability has no latency bound at all, unlike real-world "high availability"). **PACELEC** extends this: given a Partition, choose Availability or Consistency (PAC); Else (E, normal operation), you still have to choose between Latency and Consistency — consistency has a cost even when nothing is broken.

**Harvest and yield** (Fox & Brewer) relax CAP's binary framing into tunable, relative metrics: **harvest** (how complete is the returned data — e.g., 99 of 100 expected rows, rather than an all-or-nothing failure) and **yield** (fraction of attempted requests that actually complete, distinct from uptime — a busy-but-up node can still fail individual requests). Trading harvest for yield (e.g., serving from only the available partitions) is often preferable to a hard failure.

### Shared memory and register types
To a client, a replicated store looks like shared memory — an array of **registers**, each independently read/written. Operations are defined by invocation/completion events; two operations are **sequential** if one fully completes before the other starts, and **concurrent** if their execution windows overlap (Figure 11-1). Three register types, by increasing strength of guarantee under concurrent access:
- **Safe** — a read concurrent with a write can return *any* value in the register's range (even values never actually written) — a weak, mostly theoretical model.
- **Regular** — a concurrent read returns either the last *completed* write's value or the value of whichever write it overlaps with — some ordering exists, but writes aren't instantly visible to all readers simultaneously (e.g., a primary/replica system where replication lags).
- **Atomic** — the strongest: every write has a single, well-defined moment before which all reads see the old value and after which all reads see the new one. This is **linearizability**, and it's the foundation the rest of the chapter's strongest guarantees build on.

### Consistency models: single-operation
**Strict consistency** is the (impossible-to-implement) theoretical ideal: an instantaneous global clock, with any write at time t₁ visible to every read at any t₂ > t₁ — ruled out by the physical limits on how fast information can actually propagate.

**Linearizability** is the strongest *achievable* single-object, single-operation model. Every write becomes visible to everyone at exactly one point in time between its invocation and completion (the **linearization point**) — no client ever observes a partial or in-flight write. Concurrent (overlapping) operations may be ordered either way, but non-overlapping ones must respect real-time order, and once any read returns a value, every subsequent read must return that value or something newer — never older (no "stale" or "time-traveling" reads). Figure 11-2 walks a concrete 3-reader example showing exactly which values each read is and isn't allowed to return, given two overlapping writes. Figure 11-3/11-4 visualize the hard real-time bound (effects must land within the operation's own start/end window) and the linearization point as a before/after cutoff. A practical nuance: naive compare-and-swap-based implementations can suffer the **ABA problem** (value returns to A after passing through B, fooling a CAS check that only compares against A) — worth knowing when implementing linearizable primitives directly.

**Cost of linearizability.** It's expensive enough that even CPUs don't provide it by default for main-memory access (cross-core synchronization and cache invalidation cost), though it's achievable via low-level primitives (fences, CAS) in concurrent programming, and via **consensus** in distributed systems (a consensus module ensures every replica applies writes identically and each appears to take effect atomically). Linearizability is also a **local/composable** property: combining several independently-linearizable objects' histories is still linearizable — but only *within* a single object; cross-object operations still need their own additional synchronization. **RIFL** (Reusable Infrastructure for Linearizability) is the book's concrete mechanism for linearizable RPCs: unique client ID + monotonically increasing per-client sequence number, backed by leases (so a retried operation after a crash/timeout gets a stored **completion object** replayed back instead of being re-executed, preventing duplicate side effects like a lost concurrent write being overwritten by a stale retry) — leases expire and get garbage-collected if a client stops renewing them, bounding how long stale completion state needs to be retained.

**Sequential consistency** relaxes the real-time constraint while keeping ordering: all processes see operations in some single, consistent total order, and each process's *own* operations appear in that order exactly as it issued them — but that total order doesn't have to match wall-clock time, and different processes can observe different interleavings of *other* processes' operations, as long as each individual observer's view stays internally consistent (Figure 11-5: two different readers can see writes `1→2` and `2→1` in different orders, which is fine, as long as each reader is internally consistent about it). Crucially, unlike linearizability, sequentially consistent histories are **not composable** — combining two sequentially-consistent objects doesn't guarantee the combination is sequentially consistent. Like linearizability, modern CPUs don't provide this by default either (instruction reordering means memory barriers/fences are needed to enforce visible ordering across threads).

**Causal consistency** only orders operations that are actually **causally related** (one happened because of, or depends on, another) — concurrent, causally-unrelated writes can be observed in different orders by different processes with no violation (Figure 11-6). Causal order is established via **logical clocks**: a write can declare "ordered after t₁," and dependent writes aren't made visible until all their dependencies have actually arrived and been applied (Figures 11-7, 11-8) — a happened-before relationship reconstructed logically, without needing real/physical clocks. Causal consistency directly provides **session guarantees** (detailed below) even when a client's requests land on different, potentially-inconsistent replicas. **COPS** and **Eiger** are the book's named real implementations — COPS tracks dependencies via key versions, Eiger via full operation order (supporting cross-partition dependencies); both detect and resolve conflicts explicitly (COPS via key ordering + app-specific logic, Eiger via last-write-wins) rather than exposing raw out-of-order operations to the client the way plain eventual consistency might.

**Vector clocks** are the concrete mechanism for reconstructing causal order from out-of-order message delivery: one logical clock per process, incremented on each local event, merged (taking the per-process max) whenever a message carrying another process's vector arrives — letting a receiver buffer and reorder messages until all of a given operation's dependencies have actually arrived. Used by Dynamo and Riak. Because this model specifically allows **replica divergence** (not just stale reads, but genuinely conflicting, independently-evolving write chains), real systems built on vector clocks (Riak) expose divergent histories to the application for explicit reconciliation (Figure 11-9 shows two replicas' histories diverging after a shared prefix) — vector clocks can tell you *that* a conflict occurred, but never *how* to resolve it, since resolution is inherently application-specific. Some eventually consistent systems (Cassandra) skip causal ordering entirely and just use last-write-wins instead, trading away the extra reconciliation complexity for simplicity.

### Session (client-centric) models
Rather than describing global visibility, **session models** describe guarantees from **one client's own perspective** across its own sequential operations (even if it connects to different replicas over time): **read-own-writes** (a client always sees its own prior writes); **monotonic reads** (once a client has seen a value, it never later sees something older); **monotonic writes** (a client's own writes become visible to others in the order the client issued them — without this, data can be "resurrected"); **writes-follow-reads** (a.k.a. session causality — a client's write is ordered after whatever it most recently read, preserving its own observed causal chain). Combining monotonic reads + monotonic writes + read-own-writes yields **PRAM (Pipelined RAM) / FIFO consistency**: writes from one process propagate everywhere in that process's own order, but writes from *different* processes can still be seen in different relative orders by different observers — a strictly weaker guarantee than sequential consistency (which would force a single consistent cross-process order for everyone).

### Eventual and tunable consistency
**Eventual consistency**: if no further updates occur, *eventually* every read returns the latest written value — with "eventually" carrying no hard time bound at all, which sounds unreliable in principle but works well enough in practice for a huge swath of real production systems. Many such stores implement **tunable consistency** via three knobs: **N** (replication factor — how many nodes hold a copy), **W** (write consistency — how many nodes must ack a write), **R** (read consistency — how many nodes must respond to a read). Choosing **R + W > N** guarantees overlap between every possible read set and every possible write set, so at least one contacted replica in any read is guaranteed to have seen the most recent completed write — e.g., N=3, W=2, R=2 tolerates one node down on both reads and writes, with any read/write combination guaranteed to intersect. A coordinator submits to all N but only *waits* for W (or R) acknowledgments; remaining replicas catch up asynchronously or via anti-entropy ([[Chapter 12 - Anti-Entropy and Dissemination|Chapter 12]]). Extreme configurations (W=1,R=N or W=N,R=1) trade cheap writes for expensive, fragile reads or vice versa. Raising R/W raises latency and node-availability requirements; lowering them raises availability at consistency's expense. Critically: quorum reads/writes alone do **not** guarantee monotonicity after an incomplete write (a dropped/partial write can leave different replicas answering differently across repeated reads) — true read monotonicity needs **blocking read-repair** (Chapter 12), at an availability cost.

**Quorums.** A **quorum** is ⌊N/2⌋+1 — a strict majority. A system with 2f+1 nodes tolerates up to f simultaneous failures while still achieving quorum. This is the exact majority principle [[Chapter 10 - Leader Election|Chapter 10]] identified as the missing ingredient to prevent split brain, reapplied here to reads/writes.

**Witness replicas** cut storage cost: split replicas into **copy** replicas (hold full data, as normal) and **witness** replicas (normally store only a marker that a write occurred, not the actual data) — e.g., 3 copies + 2 witnesses instead of 5 full copies. If too many copy replicas are unavailable, a witness can be temporarily **upgraded** to hold the actual record until the real copy replica recovers and catches up. The general rule making this safe: as long as reads/writes use majorities, and **at least one replica in every quorum is a genuine copy replica**, n copy + m witness replicas provide the same availability guarantee as n+m full copies — because the data is always guaranteed to live on *some* replica in any quorum, whether a copy or a (possibly-upgraded) witness. Spanner and Cassandra both implement variants of this.

### Strong eventual consistency and CRDTs
A middle ground between strong models and plain eventual consistency: **strong eventual consistency (SEC)** allows updates to arrive late or out of order, but guarantees that once everything *has* propagated, all replicas converge to the identical, correctly-merged state — no manual reconciliation needed. The concrete mechanism: **Conflict-Free Replicated Data Types (CRDTs)** — data structures specifically designed so that **any** arrival order of operations produces the same final result. For **operation-based CRDTs (CmRDTs)**, operations must be: **side-effect-free** at the point of application (no state change from merely receiving/propagating), **commutative** (x•y = y•x — merge order never matters), and **causally ordered** (an operation only applies once its logical preconditions have actually been met).

Worked examples the book walks through:
- **Grow-only counter** — each node owns one slot in a shared state vector, only ever incrementing its *own* slot; merging two vectors takes the per-slot max (exactly the vector-clock merge rule) — the worked example shows three nodes' vectors converging to `[1,0,1]` regardless of propagation order, summing to the correct total count of 2.
- **PN-Counter** (Positive-Negative) — supports both increment and decrement by maintaining two separate vectors (P for increments, N for decrements), each independently merge-safe the same way.
- **LWW (last-write-wins) register** — attaches a globally-ordered timestamp to every value; conflicting writes keep only the higher-timestamped one; merge (max-by-timestamp) is commutative by construction. A **multivalue register** is the alternative when values can't be safely discarded: it keeps *all* conflicting values and lets the application pick.
- **G-Set (grow-only set)** — union is inherently commutative; a two-set variant (one "additions" set, one "tombstone/removals" set, with the invariant that only already-added elements can be removed) supports both adds and removes while staying mergeable.
- More complex structures (conflict-free replicated JSON, supporting nested inserts/deletes/assignments on lists and maps) extend the same principles to real application data models, with merges resolved client-side and no required propagation order.

**Super-peers** are named as an optimization for large systems, replicating counter/CRDT state on behalf of many peers to avoid full peer-to-peer chatter at scale.

### Summary (the book's own)
Single-operation consistency models, from strongest to weakest: **linearizability** (instantaneous-looking, real-time-ordered) → **sequential consistency** (total order consistent with each process's own order, but not necessarily real time) → **causal consistency** (only causally-related operations ordered) → **PRAM/FIFO** (only same-origin writes ordered). Session models (read-own-writes, monotonic reads, monotonic writes, writes-follow-reads) describe the same landscape from a single client's perspective instead of the whole system's. The chapter's load-bearing warning: these guarantees are *local* to whichever system provides them — layering a weaker-guarantee system underneath a stronger-guarantee one (or ignoring what the underlying layer actually promises) is a real, concrete way to silently lose data or introduce unrecoverable inconsistency. Eventual and tunable consistency, quorums, and witness replicas round out the practical toolkit for trading consistency against availability deliberately rather than accidentally.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| CAP | Consistency + Availability impossible simultaneously under a network Partition |
| PACELEC | CAP's extension: even without a partition, Latency vs. Consistency is still a tradeoff |
| Harvest / Yield | Completeness of a response / fraction of attempted requests that succeed |
| Safe / Regular / Atomic register | Arbitrary value / last-completed-or-overlapping value / fully linearizable value under concurrent access |
| Linearizability | Strongest achievable model: real-time-ordered, instantaneous-looking operations |
| Linearization point | The single instant a write's effects become visible to everyone |
| Sequential consistency | Single total order consistent with each process's own order; no real-time bound |
| Causal consistency | Only causally-related operations are ordered; concurrent ones can differ by observer |
| Vector clock | Per-process logical clock vector used to reconstruct causal order |
| Session models | Read-own-writes, monotonic reads, monotonic writes, writes-follow-reads |
| PRAM/FIFO consistency | Same-origin writes ordered; cross-origin writes may differ by observer |
| Eventual consistency | No further updates ⇒ eventually all reads converge; no hard time bound |
| Tunable consistency (N, W, R) | Replication factor, write quorum, read quorum; R+W>N guarantees overlap |
| Quorum | ⌊N/2⌋+1 — strict majority, needed to prevent split-brain-style conflicts |
| Witness replica | Stores only a write marker, not full data; upgradable when copy replicas fail |
| Strong eventual consistency (SEC) | Converges to identical merged state once all updates propagate, no manual reconciliation |
| CRDT | Data type whose merge is commutative/order-independent, guaranteeing SEC |

## Explain it simply (the Feynman test)
Think of a chain of coffee shops that all need the same loyalty-point balance for every customer. **Linearizability** is like every shop checking with a single central ledger before telling you your balance — slow, but you can never get a wrong or outdated answer, and the moment a shop updates the ledger, every other shop instantly sees it. **Sequential consistency** is looser: every shop agrees on the *same order* of events, but that order doesn't have to match the actual clock time they happened — like agreeing "customer A's purchase counted before customer B's" even if B actually walked in first, as long as every shop tells the same consistent story. **Causal consistency** only insists that *directly related* events stay in order — if you redeemed points and then immediately spent them, every shop has to agree you redeemed before you spent — but two totally unrelated customers' purchases can appear in any order at different shops, no problem. **Eventual consistency** is the loosest: "don't worry, it'll all sync up eventually" — fine for a loyalty program, much scarier for your bank balance.

A **CRDT** is like a tally system designed so that no matter what order different cashiers' register tapes get added up in, you always get the same final total — each cashier just keeps incrementing their *own* running count, and combining any set of those counts (in any order) always produces the one correct sum. That's exactly why "each process only updates its own slot, merge takes the max" works: no cashier's tape can ever contradict another's, because they never touch the same number.

## First-principles breakdown

**Claim: "Quorum reads and writes (R+W>N) guarantee you'll read the latest write, but do NOT guarantee monotonic reads over time."**

1. **State it plainly.** Overlap between the read set and write set guarantees you'll *touch* a replica holding the latest value during any single read — it does not guarantee *which* replica's value you'll actually end up returning, nor that the same replica gets picked on your next read.
2. **Ground truths.** R+W>N guarantees set *intersection* (at least one replica is common to any given read and write quorum), but says nothing about which value the read operation actually surfaces when the contacted replicas disagree, nor does it force any particular conflict-resolution/reconciliation behavior as part of the read itself.
3. **What's empirical vs. assumed.** The intersection guarantee is a provable, combinatorial fact (any two majorities of the same N must overlap); the monotonicity failure is also a provable consequence of allowing a *different* subset of nodes to be contacted on each successive read, absent additional machinery.
4. **Rebuild.** If a write only partially completes (reaches 1 of 3 replicas before failing), a subsequent read might, by chance, contact that one stale-but-written replica and return the new value — and then a *later* read might contact a different quorum that doesn't include it, returning the old value instead. Both reads individually satisfy "R out of N replicas responded," but the sequence of answers isn't monotonically non-decreasing.
5. **Boundary condition.** The chapter's own fix is explicit: **blocking read-repair** (detailed in Chapter 12) actively reconciles divergent replicas *during* a read before returning a result, specifically closing this gap — at the direct cost of additional latency/availability, exactly the kind of RUM/CAP-style tradeoff this whole chapter has been building toward. The lesson generalizes: a consistency property that sounds implied by a mechanism's name ("quorum" sounding like it should imply "consistent") often needs to be checked against the mechanism's actual formal guarantee, not assumed from the name.

## Visual representation

![Sequential and concurrent operations](../Database%20Internals/Images/Ch11-Figure-11-1-Sequential-Concurrent-Ops.png)
*Figure 11-1 (book's original). Sequential vs. overlapping (concurrent) operation pairs.*

![Example of linearizability](../Database%20Internals/Images/Ch11-Figure-11-2-Linearizability-Example.png)
*Figure 11-2 (book's original). Which values each of 3 reads can validly return, given 2 overlapping writes.*

```mermaid
flowchart LR
    W1["write(x,1)"] -. overlaps .- R1[read 1: can return ∅, 1, or 2]
    W2["write(x,2)"] -. overlaps .- R1
    W1 --> R2["read 2: can return 1 or 2"]
    W2 -. overlaps .- R2
    W1 --> R3["read 3: can only return 2"]
    W2 --> R3
```

![Time bounds of a linearizable operation](../Database%20Internals/Images/Ch11-Figure-11-3-Time-Bounds-Linearizable.png)
*Figure 11-3 (book's original). A linearizable operation's effects must land within its own real-time start/end window.*

![Linearization point](../Database%20Internals/Images/Ch11-Figure-11-4-Linearization-Point.png)
*Figure 11-4 (book's original). The instant that cuts "old value visible" from "new value visible," for everyone at once.*

![Ordering in sequential consistency](../Database%20Internals/Images/Ch11-Figure-11-5-Sequential-Consistency-Ordering.png)
*Figure 11-5 (book's original). Two readers can see writes in different orders, as long as each reader is internally consistent.*

![Writes with no causal relationship](../Database%20Internals/Images/Ch11-Figure-11-6-No-Causal-Relationship.png)
*Figure 11-6 (book's original). Concurrent, causally-unrelated writes can propagate to different readers in different orders.*

![Causally related write operations](../Database%20Internals/Images/Ch11-Figure-11-7-Causally-Related-Writes.png)
*Figure 11-7 (book's original). A logical-clock dependency links one write to a prior one, establishing a happened-before order.*

![Writes with causal relationship](../Database%20Internals/Images/Ch11-Figure-11-8-Causal-Relationship-Writes.png)
*Figure 11-8 (book's original). Causally related writes propagate in their dependency order to every reader, unlike Figure 11-6.*

```mermaid
flowchart TD
    A[Linearizability:\nreal-time + total order] --> B[Sequential consistency:\ntotal order, no real-time bound]
    B --> C[Causal consistency:\nonly causally-related ops ordered]
    C --> D[PRAM/FIFO:\nonly same-origin writes ordered]
    D --> E[Eventual consistency:\nno ordering guarantee, converges eventually]
```

![Divergent histories under causal consistency](../Database%20Internals/Images/Ch11-Figure-11-9-Divergent-Histories.png)
*Figure 11-9 (book's original). Two replicas' histories sharing a prefix, then diverging into independent chains.*

## Worked example — built directly in your vault
This chapter's CRDT examples (grow-only counter, PN-counter, LWW register, G-Set) are small, self-contained, and genuinely runnable — a strong candidate for a Part II toy artifact (e.g., a 10-20 line simulated 3-node grow-only counter with out-of-order merge, demonstrating convergence directly), flagged alongside the open toy-implementation questions from earlier chapters.

## Real-world implementation guide
1. Next time you pick a database's consistency setting, map it explicitly onto this chapter's model hierarchy (linearizable? sequential? causal? eventual?) rather than trusting a vendor's marketing label — see Chapter 5's note on isolation-level naming for a parallel caution.
2. If you're debugging "sometimes I read stale data right after writing it," check specifically whether your system guarantees read-own-writes — many eventually consistent stores don't, by default.
3. If you operate a tunable-consistency store (Cassandra-like), verify your actual R/W/N configuration satisfies R+W>N for the consistency properties you're assuming — this is a concrete, auditable setting, not a vague property.
4. If you're building a feature that needs conflict-free merges across replicas or offline clients (collaborative editing, distributed counters, shopping carts), evaluate CRDTs directly rather than hand-rolling a reconciliation strategy — the field has mature, well-tested implementations now (see "What the source doesn't tell you" below).

Checklist for this week:
- [ ] Identify your primary datastore's actual consistency model (not its marketing description) using this chapter's hierarchy.
- [ ] Check your tunable-consistency configuration (if applicable) against R+W>N.
- [ ] If you've hand-rolled conflict resolution for replicated/offline data anywhere in your systems, evaluate whether an existing CRDT library would be a more robust replacement.

## What the source doesn't tell you — community perspective (2025–2026)
- **CRDTs have gone from a promising research idea (as the book presents them) to mature, widely-adopted production infrastructure behind real-time collaborative software, with specific, measurable performance breakthroughs since 2019.** Yjs, the dominant CRDT library for collaborative editing, reports over 3 million weekly npm downloads as of 2026 and powers editors in Tiptap, ProseMirror, CodeMirror, and products like AFFiNE and Evernote; Automerge underwent a full Rust rewrite with columnar storage (2024-2025) specifically to close a historical performance gap, improving from roughly 2 seconds per keystroke to about 600ms for a 260,000-keystroke document. Figma uses a server-authoritative, CRDT-inspired architecture (per-property last-write-wins for most design properties), and specifically adopted a more sophisticated event-graph approach ("Eg-walker") for collaborative text editing in code layers in June 2025, after finding plain LWW insufficient for that specific data type — a concrete, real-world instance of the book's own point that the right CRDT (simple LWW vs. something more structured) depends on the specific data type and its conflict semantics. [CRDTs for Collaborative Systems](https://sujeet.pro/articles/crdt-for-collaborative-systems), [History of CRDTs: Lamport to Yjs, Automerge, Peritext](https://www.taskade.com/blog/crdt-history)
- **Riak, the book's own named example for vector clocks and divergent-history exposure, remains a real (if now more niche) production CRDT success story, alongside newer multi-master use in Redis Enterprise.** Riak's CRDT support (Riak DT, since 2014) was famously used by Riot Games for League of Legends' chat system, handling roughly 7.5 million concurrent users and 11,000 messages per second — a concrete, large-scale validation of the exact divergent-history-plus-reconciliation model this chapter describes. Redis Enterprise's Active-Active geo-distribution feature now uses operation-based CRDTs (OR-Sets, PN-Counters, LWW registers) for multi-master deployments, extending the same family of techniques into a widely-used general-purpose datastore rather than a specialist one. [CRDTs for Collaborative Systems](https://sujeet.pro/articles/crdt-for-collaborative-systems)

## Deeper commentary — how this applies to your setup specifically
Same open item as every chapter so far. A concrete, checkable question this chapter raises directly: do you know your production database's actual consistency model (not its marketing label), and have you verified — rather than assumed — whether it provides read-own-writes or monotonic reads for your specific access pattern?

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to order linearizability, sequential consistency, causal consistency, and PRAM/FIFO from strongest to weakest, and state the one defining difference between each adjacent pair.
- [ ] Be able to explain why quorum reads/writes (R+W>N) guarantee reading the latest value but not monotonicity across successive reads, and name the fix (blocking read-repair).
- [ ] Check one real system's CRDT or conflict-resolution strategy (if any) against the book's commutative/side-effect-free/causally-ordered CmRDT requirements.

## Questions / things to decide for your own vault
- Should a small runnable CRDT demo (grow-only counter or G-Set, with simulated out-of-order merge) be built now as a Part II toy artifact?
- This chapter sets up vocabulary (quorums, witness replicas, vector clocks) that Chapter 12 (Anti-Entropy and Dissemination) builds on directly — would a short bridging note be useful once Chapter 12 is done, tying the two together explicitly?

## Practice
- Exercises: [[Chapter 11 - Exercises]] · Answers: [[Chapter 11 - Exercises - Answers]]
- Quiz: [[Chapter 11 - Quiz]] · Answers: [[Chapter 11 - Quiz - Answers]]
- First-principles assignments: [[Chapter 11 - First-Principles Assignments]] · Answers: [[Chapter 11 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch11` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [CRDTs for Collaborative Systems](https://sujeet.pro/articles/crdt-for-collaborative-systems)
- [History of CRDTs: Lamport to Yjs, Automerge, Peritext](https://www.taskade.com/blog/crdt-history)

## Footnotes
[^1]: Milosevic, Z., M. Hutle, and A. Schiper. 2011. "On the Reduction of Atomic Broadcast to Consensus with Byzantine Faults." Cited for atomic replica updates being consensus-equivalent.
[^2]: Brewer, Eric. 2000. "Towards robust distributed systems." *PODC '00*. The original CAP conjecture talk.
[^3]: Gilbert, Seth, and Nancy Lynch. 2002. "Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services." The formal CAP proof.
[^4]: Abadi, Daniel. 2012. "Consistency Tradeoffs in Modern Distributed Database System Design: CAP is Only Part of the Story." Source of the PACELEC conjecture.
[^5]: Hale, Coda. 2010. "You Can't Sacrifice Partition Tolerance." Cited for partition tolerance not being a realistically tunable knob.
[^6]: Fox, Armando, and Eric A. Brewer. 1999. "Harvest, Yield, and Scalable Tolerant Systems." Source of the harvest/yield framework.
[^7]: Lee, Collin, et al. 2015. "Implementing linearizability at large scale and low latency." *SOSP '15*. The RIFL paper.
[^8]: Herlihy, Maurice P., and Jeannette M. Wing. 1990. "Linearizability: a correctness condition for concurrent object." The foundational linearizability paper.
[^9]: Lamport, Leslie. 1979. "How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs." The original sequential consistency paper.
[^10]: Lamport, Leslie. 1978. "Time, Clocks, and the Ordering of Events in a Distributed System." Source of logical clocks underlying causal consistency and vector clocks.
[^11]: Lloyd, W., M. J. Freedman, M. Kaminsky, and D. G. Andersen. 2011/2013. COPS and Eiger papers. The two named causal-consistency system implementations.
[^12]: Terry, Douglas B., et al. 1994. "Session Guarantees for Weakly Consistent Replicated Data." The original session-models paper.
[^13]: DeCandia, Giuseppe, et al. 2007. "Dynamo: amazon's highly available key-value store." Cited for vector clock usage.
[^14]: Vogels, Werner. 2009. "Eventually consistent." *Communications of the ACM* 52, no. 1 (January): 40-44. Source of the formal eventual consistency definition.
[^15]: Corbett, James C., et al. 2012. The Spanner paper, cited for witness replicas.
[^16]: Shapiro, Marc, Nuno Preguiça, Carlos Baquero, and Marek Zawirski. 2011a/2011b. The foundational CRDT papers.
[^17]: Kleppmann, Martin, and Alastair R. Beresford. 2014. "A Conflict-Free Replicated JSON Datatype." Source of the JSON CRDT example.

## Claude's pick — what I'd flag as most important
- The consistency-model hierarchy (linearizable → sequential → causal → PRAM → eventual) is the single most reusable mental model in this chapter — nearly every later distributed-systems or database marketing claim about "consistency" can be precisely located on this ladder rather than taken at face value.
- "Quorum reads/writes guarantee reading the latest value but not monotonicity" is the sharpest, most commonly-missed nuance in this chapter — R+W>N sounds like it should imply more than it actually does.
- CRDTs' three defining properties (side-effect-free, commutative, causally ordered) are a precise, checkable checklist worth applying directly whenever you're evaluating or designing a conflict-resolution strategy, rather than reinventing ad hoc merge logic.

## Related
- Previous: [[Chapter 10 - Leader Election]]
- Next: [[Chapter 12 - Anti-Entropy and Dissemination]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
