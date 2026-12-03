---
title: "Chapter 10 — Leader Election"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 10
tags: [book-notes, distributed-systems, leader-election, consensus]
status: done
---

# Chapter 10 — Leader Election

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 10: "Leader Election," pages 205–213. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every classic leader election algorithm in this chapter (bully, ring, invitation) buys lower coordination overhead by giving up the safety guarantee of at most one leader — they're all provably vulnerable to split brain under partitions — which is exactly the gap modern consensus protocols (Raft, Multi-Paxos) close by pairing leader election with quorum-based agreement.

## Why this matters
[[Chapter 9 - Failure Detection|Chapter 9]] gave the tools to *suspect* a process has failed; this chapter is the first concrete use of that suspicion — deciding *who replaces it*. It's also a direct, explicit setup for [[Chapter 14 - Consensus|Chapter 14]]: the book states outright that electing a leader IS a form of consensus, and the algorithms here are deliberately simpler (and weaker) than full consensus precisely because they trade safety for speed.

## Direct quotes from the source
> [!quote] On why leaders exist at all
> "To reduce synchronization overhead and the number of message round-trips required to reach a decision, some algorithms rely on the existence of the leader... responsible for executing or coordinating steps of a distributed algorithm."

> [!quote] On the safety problem every algorithm here shares
> "Unfortunately, all the algorithms we've discussed in this chapter are prone to the split brain problem: we can end up with two leaders in independent subnets that are not aware of each other's existence. To avoid split brain, we have to obtain a cluster-wide majority of votes."

> [!quote] On leader election's relationship to consensus
> "To elect a leader, we need to reach a consensus about its identity. If we can reach consensus about the leader identity, we can use the same means to reach consensus on anything else."

## The chapter in full (so you never need to go back to the source)

### Why leaders, and what they're for
A **leader** (coordinator) process executes or coordinates a distributed algorithm's steps, cutting down the communication overhead that would otherwise come from every process contacting every other process on every step — especially costly across large or geographically distributed networks. Any uniform process can potentially take on leadership; it's a temporary role (typically held until crash, not permanent), and on crash a new election round starts, with the winner continuing the failed leader's work. **Liveness** for an election algorithm means a leader eventually exists and elections eventually terminate (the system doesn't stay electionless forever). Ideal **safety** would mean at most one leader exists at any time, ruling out **split brain** (two leaders, each unaware of the other) — but the chapter is explicit up front that most practical leader-election algorithms *don't* actually guarantee this.

Typical leader responsibilities: imposing total message order in a broadcast, holding/disseminating global state, and coordinating reorganization after a failure, at startup, or on major state changes. Election triggers: system initialization (first-ever election) or current-leader failure/unresponsiveness. Election must be **deterministic** — exactly one leader emerges, and this result is effectively visible to every participant.

**Leader election vs. distributed locking.** These look structurally similar (both about exclusive/special status) but differ in a specific way: a lock holder's *identity* doesn't need to be known to everyone else — only that the lock will eventually be released (liveness) matters. A leader's identity *does* need to be broadcast and known, since other processes act differently based on who it is. Relatedly, a locking algorithm that's biased toward certain processes would eventually starve others (violating liveness) — but a leader *should* be long-lived and biased toward stability, since leader churn itself has a cost. A single leader can become a **bottleneck**; the chapter's named mitigation is partitioning data into independent replica sets, each with its *own* local leader (Spanner is the cited real-world example) rather than one global leader for the whole system.

Production consensus algorithms (ZAB, Multi-Paxos, Raft — all previewed here, detailed in Chapters 11 and 14) use temporary leaders specifically to cut down message counts needed for agreement, but each defines its *own* leader-election, failure-detection, and conflict-resolution mechanics — the algorithms in this chapter are the simpler, more classical predecessors, not what modern consensus systems actually use wholesale.

### Bully algorithm
Each process has a unique, fixed **rank**; the highest-ranked live process wins ("bullies" the rest into accepting it — also called **monarchial** election, since the highest-ranked sibling inherits the role). Triggered when a process notices no leader exists, or the current one stops responding. Three steps (the book uses the clarified, modified version):
1. The process sends `Election` messages to every process with a **higher** rank than itself.
2. It waits for responses. If no higher-ranked process replies, skip to step 3. If one does, that process (and only the highest-ranked responder) takes over from here.
3. Assuming no higher-ranked process is actually alive, the process declares itself leader and broadcasts `Elected` to every lower-ranked process.

Figure 10-1 walks a concrete example: leader 6 crashes; process 3 notices and sends `Election` to 4 and 5 (both higher-ranked); both reply `Alive`; 3 hands off to 5 (the highest responder); 5 declares itself leader and broadcasts `Elected` to everyone lower-ranked.

**Two named weaknesses.** First, under a **network partition**, different isolated subsets can each independently run this algorithm and each elect their own leader — textbook split brain, and the chapter flags this as a direct safety violation, not an edge case. Second, a strong, fixed bias toward high-ranked nodes becomes a liveness problem if the highest-ranked node is itself unstable: it wins, crashes shortly after, a new election promotes it again (or whichever is now highest), it crashes again — a repeating reelection loop. The suggested fix: incorporate actual host-quality metrics into rank, rather than a purely static identifier.

**Next-in-line failover** (an optimization): each elected leader publishes an ordered list of designated failover alternates. On detecting a failure, instead of running a full election, the detecting process contacts the *highest-ranked alternate from that list directly* — if alive, that alternate becomes leader immediately, skipping the full multi-step election. If the detecting process happens to itself be the top alternate, it can declare leadership immediately, with no further messages needed (Figure 10-2: leader 6, with alternates {5,4}, crashes; 3 contacts 5 directly; 5 confirms it's alive specifically to prevent 3 from needlessly contacting further alternates; 5 then broadcasts its own new leadership).

**Candidate/ordinary optimization.** Split all processes into two disjoint roles: **candidates** (eligible to become leader) and **ordinary** (never become leader, only participate in triggering/observing elections). An ordinary process notices the failure, contacts only the candidate set, collects responses, and picks the highest-ranked *alive candidate* as the new leader — fewer total processes need to be contacted than the full bully algorithm's "ask everyone higher-ranked." To avoid multiple ordinary processes triggering simultaneous, redundant elections, each process has a tiebreaker delay **δ** (deliberately larger than a typical message round-trip time, and smaller for higher-priority processes) before initiating its own election attempt — effectively letting the "most entitled to notice first" process trigger the election before others pile on (Figure 10-3: ordinary process 4 notices leader 6's failure, contacts the candidate set, gets responses, and announces 2 as the new leader).

### Invitation algorithm
A structurally different approach: instead of competing to *outrank* each other, processes **invite** each other to merge into shared groups — and, notably, this algorithm **allows multiple leaders by design**, since each group simply has its own. Every process starts as the sole member (and leader) of its own one-person group. Group leaders reach out to processes outside their group, inviting them in; if the invited process is itself a group leader, the two *groups* merge (rather than one process just joining the other); otherwise, the contacted (non-leader) process replies with its own group's leader ID, letting the two leaders establish direct contact and merge more efficiently than if every individual member had to be separately invited. Figure 10-4 walks a 4-process merge: processes 1 and 3 each invite a neighbor (2 and 4 respectively) into one-person groups, forming two 2-person groups; group leader 1 then contacts group leader 3 directly; the two groups merge into one, with group members (here, 4) notified of the new combined leader. To minimize the number of notification messages a merge requires, the leader of the *larger* group typically remains leader of the merged group, so only the smaller group's members need to be told about a leadership change.

### Ring algorithm
All nodes form a logical **ring**, each aware of its immediate predecessor/successor. On detecting the leader's failure, a process starts an election by forwarding an election message around the ring to its successor; if that successor is unreachable, it's skipped, continuing to the next reachable node — directly analogous to Chapter 9's timeout-free Heartbeat algorithm, which similarly appends identifiers to a path as a message propagates. Each node appends itself to the accumulated **live node set** as the message passes through, and once the message has traversed the *entire* ring and returned to its originator, the highest-ranked node from the collected live set is declared the new leader (Figure 10-5: leader 6 fails; 3 initiates traversal; node 5 can't reach 6, so it skips to 1; after the full loop, 5 — the highest-ranked node actually reached — is declared leader, and a second pass around the ring distributes that result). A space-saving variant tracks only the running maximum rank seen so far (not the full live set), exploiting the fact that `max` is commutative — equally correct, more compact. Since the ring itself can be **partitioned** into multiple disconnected arcs, each potentially completing its own independent traversal and electing its own leader, this algorithm **also lacks the safety property** — the same split-brain vulnerability as the bully algorithm, just via a different mechanism.

The chapter closes this section by tying back to Chapter 9 directly: none of these algorithms work at all without a way to *detect* that the current leader has actually failed, which is exactly what failure detectors provide.

### Summary (the book's own)
Leader election reduces coordination overhead, and while election rounds themselves cost messages, their infrequency keeps that cost low relative to overall system performance. A single leader risking bottleneck status is usually solved via partitioning with per-partition leaders. Every classical algorithm covered here is vulnerable to split brain under partitions — avoiding that requires a **cluster-wide majority (quorum)**, which these simple algorithms don't use but modern consensus protocols do. The chapter makes the equivalence explicit: electing a leader is itself a consensus problem (agreeing on the leader's identity), and the same machinery used to solve that generalizes to agreeing on *any* value. A further subtlety: even after a leader is elected, its identity can change without every process immediately knowing — so leader election has to be paired with ongoing failure detection to keep "who do I believe is the leader" valid over time (the book names Aguilera et al.'s **stable leader election** algorithm, which combines unique per-round stable leadership with timeout-based failure detection specifically to address this). Production consensus protocols explicitly accept the possibility of multiple simultaneous leaders as a performance optimization, resolving the resulting conflicts quickly rather than trying to prevent them outright: **Multi-Paxos** resolves competing proposers via a second quorum collection (ensuring only one proposer's values are ever actually accepted); **Raft** has a leader detect its own term is stale (implying a newer leader exists elsewhere) and step down, updating to the newer term. In both cases, allowing temporary multiple leadership trades safety for liveness/performance, with correctness restored through conflict detection and resolution rather than prevention.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Leader (coordinator) | Process executing/coordinating a distributed algorithm's steps to cut coordination overhead |
| Election liveness | A leader eventually exists; elections eventually terminate |
| Election safety | At most one leader at a time (frequently violated in practice) |
| Split brain | Two or more leaders elected independently, unaware of each other |
| Bully algorithm | Highest-ranked live process wins; election messages go to higher-ranked peers only |
| Next-in-line failover | Pre-published alternates list skips a full election round on failure |
| Candidate/ordinary optimization | Only candidate-role processes can become leader; tiebreaker delay δ avoids redundant elections |
| Invitation algorithm | Processes merge into groups via invitation; allows multiple leaders by design |
| Ring algorithm | Election message traverses a logical ring, collecting (or maxing) live ranks |
| Quorum (majority) | The mechanism needed to actually prevent split brain, absent from classical algorithms here |
| Stable leader election | Combines unique stable leadership per round with timeout-based failure detection |

## Explain it simply (the Feynman test)
Picture a classroom where the tallest kid is automatically "in charge" (the **bully algorithm**): whenever the current tallest kid leaves the room, everyone checks "is anyone taller than me still here?" — whoever discovers they're now the tallest kid present takes charge, and tells everyone shorter. The catch: if the class gets split into two rooms by a wall that suddenly appears (a network partition), each room independently crowns its own "tallest kid here," and now you have two kids both convinced they're in charge, with no way for either room to know about the other.

The **invitation algorithm** is more like forming friend groups instead of competing for one single "boss": each kid starts as their own one-person group, groups invite other groups to merge, and whichever group happens to be bigger keeps its existing leader after merging (so fewer kids need to be told "hey, your leader changed").

The **ring algorithm** is a game of telephone around a circle: a message saying "who's the tallest you've seen so far?" gets passed kid to kid around the circle, each one updating it if they're taller, skipping anyone who's stepped out of the room, until it comes all the way back around — whoever ends up listed as tallest is the new leader.

All three games share the same flaw: none of them actually check "did literally *everyone* agree to this, or just the people in my room/circle?" — that's exactly the ingredient (a cluster-wide majority vote, a quorum) that real production systems like Raft add on top to make sure only one leader can ever actually win, even if the network gets split.

## First-principles breakdown

**Claim: "Every classical leader election algorithm in this chapter is vulnerable to split brain, and this is structural, not a specific algorithm's flaw."**

1. **State it plainly.** None of bully, invitation, or ring actually checks whether a majority of the *whole* system participated in the decision — each only requires agreement among whichever processes happen to be mutually reachable at election time.
2. **Ground truths.** A network partition can split the full process set into two or more mutually-unreachable subsets, each of which can still fully execute its local copy of the election algorithm to completion, since none of these algorithms' termination conditions reference anything about the broader, unreachable portion of the system — they only require consensus among currently-reachable peers.
3. **What's empirical vs. assumed.** That partitions *happen* in real deployments is an empirical, well-documented fact (Chapter 8); but that *these specific algorithms* can't tell the difference between "I've heard from everyone" and "I've heard from everyone currently reachable" is a structural property of their own termination logic, true regardless of how rare partitions actually are in any given deployment.
4. **Rebuild.** To actually guarantee at most one leader, an election algorithm's termination condition has to require hearing from (or being approved by) a **majority of the total known membership**, not just "everyone who responded" — a majority is specifically chosen because two disjoint subsets of the same fixed membership can't *both* simultaneously contain a majority, which is the one property that structurally rules out two independent leaders emerging from a genuine partition.
5. **Boundary condition.** This is exactly the gap Raft and Multi-Paxos close, and exactly why the book flags "to avoid split brain, we have to obtain a cluster-wide majority of votes" as the chapter's single load-bearing conclusion — it's not an optional refinement, it's the specific missing ingredient that separates "a leader election algorithm" from "a leader election algorithm that's actually safe under partition," and it's the direct reason Chapter 14's consensus algorithms look meaningfully more complex than this chapter's classical ones.

## Visual representation

![Bully algorithm](../Database%20Internals/Images/Ch10-Figure-10-1-Bully-Algorithm.png)
*Figure 10-1 (book's original). Process 3 starts a new election after leader 6 fails; 5 emerges as the new leader.*

```mermaid
flowchart TD
    A[Process notices leader\nis unresponsive/absent] --> B[Send Election to\nall higher-ranked processes]
    B --> C{Any higher-ranked\nprocess responds?}
    C -- No --> D[Declare self leader,\nbroadcast Elected]
    C -- Yes --> E[Defer to highest\nresponding process]
    E --> B
```

![Bully algorithm with failover](../Database%20Internals/Images/Ch10-Figure-10-2-Bully-Failover.png)
*Figure 10-2 (book's original). Contacting a pre-published alternate directly skips the full election round.*

![Candidate/ordinary modification](../Database%20Internals/Images/Ch10-Figure-10-3-Candidate-Ordinary.png)
*Figure 10-3 (book's original). Only candidate-role processes are contacted; an ordinary process coordinates the result.*

![Invitation algorithm](../Database%20Internals/Images/Ch10-Figure-10-4-Invitation-Algorithm.png)
*Figure 10-4 (book's original). One-person groups merge via invitation; the larger group's leader persists after merging.*

![Ring algorithm](../Database%20Internals/Images/Ch10-Figure-10-5-Ring-Algorithm.png)
*Figure 10-5 (book's original). An election message traverses the ring, skipping unreachable nodes, collecting the live set.*

```mermaid
flowchart LR
    A["Group A partition:\nelects its own leader"] -.network partition.- B["Group B partition:\nelects its own leader"]
    A --> C[Split brain:\ntwo leaders, unaware of each other]
    B --> C
```

## Worked example — built directly in your vault
This chapter's bully algorithm is compact and self-contained enough to be a genuine candidate for a small runnable artifact (a simulated multi-process election with injected partitions, demonstrating split brain directly) — flagged alongside the open question of whether Part II gets its own toy implementations, parallel to Part I's toy B-Tree question.

## Real-world implementation guide
1. If you're evaluating or operating a leader-election-based system, check specifically whether it uses quorum-based election (safe against split brain) or a classical algorithm like this chapter's (not safe) — this is a concrete, checkable architectural property, not just a theoretical concern.
2. If you maintain a system with a single global leader and are seeing bottleneck symptoms, consider the chapter's named mitigation directly: partition data into independent replica sets with per-partition leaders, rather than scaling a single leader harder.
3. If you're designing failover logic, consider the next-in-line optimization explicitly — pre-publishing an ordered failover list can meaningfully cut reelection latency compared to a full election round every time.
4. If your system allows temporary multiple leadership as a performance tradeoff (like Multi-Paxos/Raft), make sure the conflict-resolution path (second quorum, term comparison) is actually tested under simulated partitions, not just assumed correct.

Checklist for this week:
- [ ] Identify which leader-election mechanism (if any) your production systems actually use, and whether it's quorum-based.
- [ ] If you operate a single-leader system showing bottleneck symptoms, evaluate whether partitioning with per-partition leaders is feasible.
- [ ] Check whether your failover logic has a next-in-line-style shortcut, or always runs a full election.

## What the source doesn't tell you — community perspective (2025–2026)
- **Raft, which this chapter only previews (detailed fully in Chapter 14), remains the dominant production leader-election mechanism as of 2025–2026, and the specific way it prevents split brain is now extensively documented in real operational incidents.** Raft prevents split brain through two mechanisms working together: requiring a **majority vote** to elect a leader (exactly the "cluster-wide majority" this chapter identifies as the missing ingredient), and **monotonically increasing terms**, which force a leader to step down the moment it observes a higher term elsewhere. In a network partition, only the side holding an actual majority of nodes can elect a leader at all; the minority side becomes unavailable (can't elect anyone) rather than incorrectly electing a second leader. This underlies etcd (Kubernetes' state store), where production guidance explicitly recommends odd-sized clusters (3 or 5 nodes) specifically because even-sized clusters add nodes without improving the majority-threshold math. A documented 2019 real-world incident describes a 3-node etcd cluster correctly avoiding split brain during a genuine network partition, specifically because Raft's term-based stepdown logic forced the stale leader to yield once connectivity was restored — a live, production-scale confirmation of exactly the quorum principle this chapter identifies as theoretically necessary. [Distributed Consensus in Production: Raft in etcd, CockroachDB, Kafka KRaft](https://cloudrps.com/blog/raft-consensus-production-distributed-systems/), [System Design: Distributed Consensus — Raft, Paxos, Split Brain, Quorum](https://www.techinterview.org/post/3233474129/system-design-distributed-consensus-raft-paxos-leader-election-log-replication-split-brain-quorum-linearizability/)

## Deeper commentary — how this applies to your setup specifically
Same open item as prior chapters. A concrete, checkable question this chapter raises directly: if you operate any etcd-, ZooKeeper-, or Raft-backed system (many Kubernetes deployments, many distributed databases), do you know whether your cluster size is actually odd (3, 5, 7) as the quorum math requires, or has it drifted to an even number that provides no additional fault tolerance?

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why the bully, invitation, and ring algorithms are all vulnerable to split brain, tracing the argument to their shared lack of a majority/quorum requirement.
- [ ] Be able to distinguish leader election from distributed locking, specifically on whether the winner's identity needs to be broadcast.
- [ ] Check your own production cluster sizes (etcd, ZooKeeper, Raft-based systems) for odd-numbered quorum-friendly sizing.

## Questions / things to decide for your own vault
- Should a small, runnable bully-algorithm simulation (with injectable network partitions demonstrating split brain) be built as a Part II toy artifact, paralleling Part I's open toy-B-Tree question?
- Given this chapter explicitly previews ZAB, Multi-Paxos, and Raft (detailed in Chapters 11 and 14), would a forward-looking cross-reference table (which later chapter resolves each of this chapter's named gaps) be useful once those chapters are done?

## Practice
- Exercises: [[Chapter 10 - Exercises]] · Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]] · Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]] · Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch10` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Distributed Consensus in Production: Raft in etcd, CockroachDB, Kafka KRaft](https://cloudrps.com/blog/raft-consensus-production-distributed-systems/)
- [System Design: Distributed Consensus — Raft, Paxos, Split Brain, Quorum](https://www.techinterview.org/post/3233474129/system-design-distributed-consensus-raft-paxos-leader-election-log-replication-split-brain-quorum-linearizability/)

## Footnotes
[^1]: Garcia-Molina, H. 1982. "Elections in a Distributed Computing System." *IEEE Transactions on Computers* 31, no. 1 (January): 48-59. The original bully algorithm paper.
[^2]: Kordafshari, M. S., M. Gholipour, M. Mosakhani, A. T. Haghighat, and M. Dehghan. 2005. "Modified bully election algorithm in distributed systems." Source of the clarified, three-step modified bully algorithm the chapter actually presents.
[^3]: Gholipour, Majid, M. S. Kordafshari, Mohsen Jahanshahi, and Amir Masoud Rahmani. 2009. "A New Approach For Election Algorithm in Distributed Systems." Source of the next-in-line failover optimization.
[^4]: Murshed, Md. Golam, and Alastair R. Allen. 2012. "Enhanced Bully Algorithm for Leader Node Election in Synchronous Distributed Systems." *Computers* 1, no. 1: 3-23. Source of the candidate/ordinary optimization and tiebreaker δ.
[^5]: Chang, Ernest, and Rosemary Roberts. 1979. "An improved algorithm for decentralized extrema-finding in circular configurations of processes." *Communications of the ACM* 22, no. 5 (May): 281-283. The original ring algorithm paper.
[^6]: Abraham, Ittai, Danny Dolev, and Joseph Y. Halpern. 2013. "Distributed Protocols for Leader Election: A Game-Theoretic Perspective." Cited for the leader-election-equals-consensus argument.
[^7]: Aguilera, Marcos Kawazoe, Carole Delporte-Gallet, Hugues Fauconnier, and Sam Toueg. 2001. "Stable Leader Election." *DISC '01*. Source of the stable leader election algorithm combining unique stable leadership with timeout-based failure detection.

## Claude's pick — what I'd flag as most important
- The split-brain vulnerability shared by all three classical algorithms is the single most important takeaway — it's the exact gap that explains why production systems don't actually use bully/ring/invitation directly, and sets up Chapter 14's consensus algorithms as the real answer, not an unrelated alternative topic.
- "Leader election is a form of consensus" is a genuinely clarifying reframe — it explains why the same machinery (quorums, terms) that solves leader election also solves general agreement problems, rather than these being two separate toolkits.
- The leader-election-vs-distributed-locking distinction (does the winner's identity need to be broadcast?) is a small but useful conceptual tool for correctly classifying a new problem you encounter later, rather than reflexively reaching for "leader election" whenever "some kind of exclusivity" is needed.

## Related
- Previous: [[Chapter 9 - Failure Detection]]
- Next: [[Chapter 11 - Replication and Consistency]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
