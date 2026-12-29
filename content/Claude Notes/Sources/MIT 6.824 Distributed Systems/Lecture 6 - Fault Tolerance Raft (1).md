---
title: "Lecture 6 — Fault Tolerance: Raft (1)"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 6
tags: [book-notes, distributed-systems, raft, consensus, leader-election, mit-6824]
status: done
---

# Lecture 6 — Fault Tolerance: Raft (1)

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 6: "Fault Tolerance: Raft (1)." Source: YouTube, `https://www.youtube.com/watch?v=64Zp3tzNbpE` (fetched via auto-generated transcript, full 1:19:46 lecture). Course site: https://pdos.csail.mit.edu/6.824/.

> [!summary] One-line takeaway
> Raft solves split-brain — the recurring single-point-of-failure problem hiding inside MapReduce's master, GFS's master, and VMware FT's test-and-set server — by requiring every decision (who's leader, what's committed) to be approved by an overlapping majority of an odd-sized server set, so no two decisions can ever disagree.

## Why this matters
Lectures 1–5 each quietly depended on *some* single entity to break ties during failures (MapReduce's master, GFS's master, VMware FT's test-and-set server). This lecture names that pattern explicitly and replaces it with a majority-vote mechanism that has no single point of failure of its own — Raft. This is the algorithm behind Lab 2/3 of the course, and the material from here through Lecture 7 is the conceptual core of the whole course.

## Direct quotes from the source
> [!quote] On the recurring pattern
> "in all three of these cases sure there was a replication system but sort of tucked away in a corner in the replication system there was some scheme where a single entity was required to make a critical decision about who the primary was"

> [!quote] On majority overlap, the key safety argument
> "any two majorities overlap in at least one server and it's really that property more than anything else that raft is relying on to avoid split brain"

> [!quote] On why Raft keeps a log at all
> "why is the system so focused on logs... the log is the kind of mechanism by which the leader orders operations... it's vital for these replicated state machines that all the replicas apply... the same operations in the same order"

> [!quote] On why Raft uses a leader at all (vs. leaderless Paxos)
> "it's possible to build a more efficient system if you have a leader because with a designated leader everybody knows who the leader is you can basically get agreement on requests... with one round of messages per request"

> [!quote] On randomized election timeouts
> "the way Raft makes this possibility of split votes unlikely but not impossible is by randomizing these election timers"

## The chapter in full (so you never need to go back to the source)

### 1. The recurring pattern: a single point of failure hiding inside "replicated" systems
Every fault-tolerant system covered so far quietly relied on one single entity to make the critical failover decision:
- **MapReduce** — a single master decides which worker re-runs a failed task.
- **GFS** — a single master decides who the primary chunkserver is for every chunk.
- **VMware FT** — a single test-and-set server decides which VM (primary or backup) takes over after a suspected failure.
In each case the replication itself is fine, but the *decision about who's in charge* is pushed into one unreplicated corner. A single decider can't disagree with itself (good), but it's a single point of failure (bad). Raft's whole point is to make *that* decision itself fault-tolerant, without re-introducing a single point of failure.

### 2. Split-brain, illustrated via a broken replicated test-and-set service
To make the danger concrete, the lecture walks through trying to build a replicated test-and-set (lock) service from two servers, both starting at state 0, where `TestAndSet` sets the flag to 1 and returns the old value.
- **Rule A — "client must talk to both servers."** This is *worse* than a single server: now the system can't make progress if either one of the two servers is down or unreachable, even though nothing has failed. Replication just added a new way to be unavailable.
- **Rule B — "client talks to whichever one it can reach."** This looks fault-tolerant, but is **unsafe**: if the network partitions (the two servers can still run, but can't talk to each other), one client can talk to server 1 only and acquire the "lock" there (old value 0 → sets to 1), while a *different* client at the same moment talks to server 2 only and *also* acquires the lock there (0 → 1). Both clients now believe they hold the lock. If this were VMware FT's test-and-set server, both the primary and backup VM would believe they're allowed to take over — **both become primary simultaneously**. This is split-brain: two parts of the system independently believe they are the sole authority, and both act on it.
- With only two servers, there is no way to pick between "wait for both" (not fault-tolerant) and "proceed with one" (not safe). This is a genuine impossibility with 2 servers and no further information.

### 3. Pre-Raft era: human beings and unbreakable networks
Before automated solutions, 1980s-era systems (phone switches, banks) avoided split-brain two ways:
1. **Build a network that cannot fail** — expensive, physically controlled cabling (the lecture compares this to the CPU–DRAM bus inside a laptop). If the network truly cannot fail, then "can't reach server 2" *must* mean "server 2 is dead," which restores safety to Rule B.
2. **Use a human as tie-breaker** — pager goes off, a person walks to the machine room, manually confirms which replica is actually dead (or kills one to make sure). The human is the single point of decision, just a slow one.
Both work, but are expensive or slow. The breakthrough — discovered independently around 1990 by **Paxos** and **View-Stamped Replication (VSR)**, the latter invented at MIT and the one Raft is architecturally closer to despite Paxos being more famous — is that you can build a fully automated system that tolerates network partitions, using **majority voting**.

### 4. Majority voting / quorum systems
- Use an **odd number of servers** (e.g. 3, or more generally `2F+1`). An odd count breaks the symmetry that made the 2-server case impossible: a partition can never split an odd-sized cluster into two equal halves.
- To take **any** action (elect a leader, commit a log entry), you must assemble a **majority** — strictly more than half of **all** servers, not just the live ones. With 3 servers, majority is always 2-out-of-3, even if you know one has crashed.
- **Why this prevents split-brain:** a single network partition can produce at most one side with a majority. If one side has 2 of 3 servers, the other side has only 1 — which can never assemble a majority on its own. At most one partition can ever make progress at a time.
- **The deeper property — majority overlap:** because every majority is strictly more than half, *any two majorities, chosen at different times, must share at least one server*. This is the property Raft actually leans on for correctness: a newly elected leader's majority necessarily overlaps the previous leader's majority in at least one server, so the new leader is guaranteed to learn about the old leader's term number and about anything the old leader might have committed (since a commit also required a majority, by the same overlap argument).
- **Fault tolerance in general:** a system of `2F+1` servers tolerates up to `F` failures while still able to assemble a majority (`F+1` servers). 3 servers tolerate 1 failure; 5 tolerate 2; and so on.
- **Reconfiguration** (changing which servers are in the cluster) is possible but genuinely hard — the Raft paper devotes a whole section (Section 6, not covered in this lecture) to doing it safely during a long-running system's lifetime (hardware replacement, machine-room migration, etc.).
- Majority-voting systems (Paxos, VSR, Raft) only became widely used in production roughly 15 years after their invention — the ideas took a long time to reach deployed big distributed systems.

### 5. Raft's software architecture
Raft is a **library**, meant to be linked into a replicated application:
- **Top layer — application code** (e.g. a key-value server for Lab 3): holds the actual replicated state (e.g. a table of keys/values).
- **Middle layer — the Raft library**: on each replica, maintains a **log** of operations (the most important piece of Raft's own internal state, per Figure 2 of the paper) plus term/role/vote-tracking state.
- Three replicas run **identical copies** of this two-layer stack. Clients are external to all of it, and are meant to experience the replicated service as if it were a single ordinary server — they don't need to know it's replicated.
- **Clients always talk to the current leader's application layer.** For a key-value service, that means `Put`/`Get` requests.

### 6. Normal-case operation (no failures)
1. A client sends a request (e.g. `Put`) to the leader's **application layer**.
2. The application layer does **not** execute it immediately. Instead it calls down into Raft's `Start()` function: "please get this into the replicated log, and tell me when it's done."
3. Raft's leader appends the command to its own log, then sends an `AppendEntries` RPC to each other replica.
4. The leader waits for **AppendEntries replies from a majority** (including itself — so with 3 servers, it only needs *one* other reply). It does **not** wait for all replicas — waiting for all would destroy fault tolerance, since any one down replica would then block all progress.
5. Once a majority has the entry in their logs, the leader considers the entry **committed**, executes it against its own application state, and replies to the client.
6. **Followers don't yet know it's committed** at this point — a follower only knows "I got this entry from the leader," not whether the leader actually heard back from enough replicas to call it committed. There is deliberately **no extra explicit "commit" message** in Raft; instead the leader's updated **commit index is piggybacked onto the next `AppendEntries` RPC it sends anyway** (the next heartbeat, or the next real request) — avoiding one extra message type and extra round trips. (A student question raised the consequence of this: if client requests are rare, the leader may need to send a heartbeat "early" just to propagate the commit index — an implementation choice, not something Figure 2 specifies tightly.)
7. When a follower's local commit index catches up (via that piggybacked value), **it then executes the operation** against its own application-layer state, via an "apply" notification delivered upward.
8. **Timing nuance:** on the leader, replica execution of committed entries isn't actually time-critical from the client's perspective — the client is only waiting for the *leader's* own execute-and-reply, not for followers to catch up. A time diagram (client → leader, leader → AppendEntries to both followers, leader waits for majority replies, leader executes + replies to client, commit index later piggybacked to followers) is the course's standard notation for this flow for the rest of the term.

### 7. Why Raft is "obsessed with logs" — four distinct jobs the log does
1. **Ordering** — the log's numbered slots are literally how the leader assigns a single, agreed-upon order to concurrently arriving client operations (10 clients might send requests to the leader "at the same time"; the log is what linearizes them).
2. **Holding tentative entries on followers** — between "I received this entry" and "the leader told me it's committed," a follower has to park the entry somewhere without executing it yet, since it might later need to be thrown away. The log is that holding area.
3. **Retransmission buffer on the leader** — the leader needs to be able to resend entries to any follower that missed them (brief network hiccup, etc.), so it must keep a durable copy of everything it has sent, even already-executed entries.
4. **Crash recovery / replay** — each Raft server persists its log to disk (one of Figure 2's non-volatile-state rules). After a crash and restart, a server rebuilds its application state by replaying its log from the beginning. Crucially, immediately after a reboot a server does **not** know how much of its own log was actually committed (it might have, say, 1000 uncommitted entries and 0 known-committed ones) — that information only gets re-established once a new leader is elected and, through the normal `AppendEntries` mechanism, forces all replicas' logs to agree; at that point, by the majority-overlap argument, the leader knows that whatever is now identical across a majority must have been committed, and can safely advance its own commit index and let everyone execute from scratch. (Lecture 7 covers the more efficient, checkpoint-based alternative to full from-scratch replay.)

### 8. Flow control is NOT built into base Raft
A sharp student question: what if the leader can sustain 1000 ops/sec but a follower can only *execute* 100 ops/sec? Followers can *acknowledge* (append to their own log) faster than they can *execute*, since acknowledging doesn't require applying the command to application state. If this persists, a follower's unexecuted backlog grows **unboundedly**, eventually exhausting memory. Raft's base protocol, as taught here, has **no flow-control mechanism** to fix this — a real production system would need an additional message type (a follower reporting its own execution progress back to the leader) so the leader can throttle itself. This is presented as a real, acknowledged gap in the base algorithm, not resolved in this lecture.

### 9. The `Start()` / apply-channel interface (what Lab 3 actually looks like in code)
- **Downward call — `Start(command)`**: the key-value (application) layer calls this on Raft, passing the client's command. It **returns immediately** with the **log index** the command would occupy *if* committed (not a guarantee it will be), plus the current term. The caller does *not* block inside `Start()` waiting for commitment.
- **Upward notification — the apply channel**: by and by, Raft delivers an `ApplyMsg{index, command}` on a Go channel that the application layer reads from. This is how *every* replica — leader and followers alike — learns "this command is now committed, go apply it to your state." The index lets the leader (specifically) match an apply message back to the right client request, since many `Start()` calls can be outstanding before any of them commit.
- **The subtlety for client replies:** when a client's `Put`/`Get` RPC arrives, the key-value layer calls `Start()`, which returns right away — but the key-value layer must **not** reply to the client yet, since it doesn't know if the command will actually commit (e.g., the leader could crash moments after `Start()` returns, before any `AppendEntries` even goes out). The key-value layer only replies to the client once the **matching** `ApplyMsg` shows up on the apply channel later.

### 10. Log divergence between replicas (teed up, resolved in Lecture 7)
Even in correct Raft, replicas' logs can transiently disagree at the very end — e.g. if a leader crashes partway through sending a round of `AppendEntries`, some replicas got the new entry appended and others didn't. Raft's normal operation eventually forces all logs to become identical again (the leader overwrites a follower's divergent tail), but only *after* a leader re-establishes agreement; entries are only executed once that agreement is reached. The lecture poses (but does not yet answer — this is the cliffhanger into Lecture 7) a specific puzzle: given logs that look like `[server1: term3, —] [server2: term3, term3] [server3: term3, term3]` (server 1 missing slot 2), could this configuration actually arise, and if so, what must a newly elected leader do about it? A second, harder example adds a slot with conflicting terms 4 vs. 5 across replicas after two successive leader crashes. The lecture establishes the ground rules for reasoning about these cases — **an entry present on a majority of replicas could have been committed and must never be thrown away; an entry on a minority (or alone) might never have been committed and Raft is entitled, but not required, to discard it** — but the actual resolution procedure (how a new leader forces consistency) is explicitly left for Lecture 7 ("let's continue this on Thursday").

### 11. Leader election
- **Why have a leader at all?** You don't strictly need one (the original Paxos had none), but a designated leader lets requests be agreed upon in **one round trip** instead of two (one round to agree on a temporary leader/proposer, one to actually propose) — roughly a 2x speedup in the common case, and conceptually simpler to reason about.
- **Terms.** Raft divides time into **terms**, each with **at most one leader** (there might be zero, if an election fails, but never two). Followers don't need to know *who* the leader is, only the current term number.
- **Election timer.** Every server keeps a timer; if it elapses without hearing from the current leader, the server assumes the leader is dead and starts an election: it increments its term, votes for itself, and sends `RequestVote` RPCs to the other `n-1` servers.
- **At-most-one-leader-per-term is enforced purely by voting rules**, not by any special coordination: each server casts **at most one vote per term**, first-come-first-served. Since a majority is required to win, and votes are exclusive, **at most one candidate can win any given term** (two candidates can't both collect a majority of a fixed set of exclusive votes).
- **An election can fail two ways:** (a) not enough live/reachable servers to ever assemble a majority — no leader is ever elected, system stalls; (b) a **split vote** — multiple candidates become candidates at nearly the same moment, each votes for itself, nobody collects a majority, and (because no one became leader, no heartbeats go out) every server's election timer will eventually expire again, risking a repeat.
- **Randomized timeouts solve split votes probabilistically, not absolutely.** By choosing each new election timeout from a **fresh random value every time the timer resets** (never reuse the same number — otherwise two unlucky servers could collide on the *same* value forever), servers' timers naturally desynchronize: the first one to expire usually has enough of a head start to collect a full round of votes before a second server's timer also expires.
- **Tuning the timeout range is "a bit of an art":**
  - **Minimum** must be noticeably larger than the heartbeat interval (a couple of multiples of it), since the network may occasionally drop a heartbeat packet — e.g. 100ms heartbeats → minimum election timeout around 300ms.
  - **Maximum** trades off two things: (a) a larger maximum means *slower real-world recovery* after a genuine leader failure (the whole system is frozen, dropping client requests, until some timer fires), so in a system expecting frequent failures you want it smaller; (b) the **gap** between the two smallest random timeout draws across servers must reliably exceed one full RPC round-trip time, or the first candidate won't finish collecting votes before the second one also starts — too narrow a random range reintroduces split votes.
  - Practically, for the course's labs, the maximum needs to be small enough that leader-failure recovery completes within a few seconds (the test harness expects this), which is a loose constraint in practice.
- **An old leader stuck in a minority partition is harmless, mostly.** If a network partition separates the old leader (with a minority of servers and possibly some clients) from a new majority partition that re-elects a new leader, the old leader will keep trying to serve client requests but will **never be able to assemble a majority of `AppendEntries` replies**, so it can never commit anything and will never reply to any client — no client is ever fooled into thinking the stale leader succeeded. (The trickier case — what happens if the old leader *had* managed to send entries to a subset of replicas before the partition/crash — is exactly the Lecture 7 cliffhanger from section 10 above.)
- **A genuinely unresolved network pathology** (raised and acknowledged by the lecturer, not fixed in base Raft as taught here): if a leader's *outgoing* network still works (so its heartbeats suppress other elections) but its *incoming* network is broken (so it can't actually hear client requests or election challenges), the system can get stuck — alive-looking but unable to make progress — until some additional mechanism (e.g. requiring heartbeats to be two-way acknowledged, with a leader stepping down if it stops hearing acks) is added.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| Split-brain | Two parts of a replicated system independently believe they are the sole authority and act on it | The exact failure Raft's majority-vote design exists to prevent |
| Quorum / majority | Strictly more than half of *all* configured servers, not just live ones | At most one partition can ever assemble one at a time |
| `2F+1` servers | General formula for tolerating `F` failures | 3 servers → tolerate 1 failure; 5 → tolerate 2 |
| Majority overlap | Any two majorities chosen at different times share ≥1 server | The actual mechanism Raft safety proofs lean on |
| Term | A span of time with at most one leader | Lets followers detect "there's a new leader" without knowing who |
| Log | Ordered list of client commands per replica | Ordering, tentative-entry holding, retransmission buffer, crash-recovery replay |
| Commit | An entry present on a majority of logs | Only then is it safe to execute and reply to the client |
| Piggybacked commit index | No separate "commit" RPC; commit info rides the next `AppendEntries` | Saves a whole message type/round-trip |
| `Start()` | App → Raft call to propose a command | Returns immediately with a (possibly-future) log index; not a commitment guarantee |
| Apply channel | Raft → app notification once committed | How *every* replica, leader included, learns to execute a command |
| Election timer | Per-server timeout that triggers a new election | Randomized to desynchronize candidates and avoid repeated split votes |
| Split vote | Multiple simultaneous candidates, no majority winner | Resolved only probabilistically, by randomized timeouts |

## Explain it simply (the Feynman test)
Imagine three friends who have to agree on where to eat lunch every single day, forever, even if one friend sometimes doesn't show up or their phones die. The rule they invent: **nothing counts unless at least two of the three say yes**. If two friends are together and agree, that's good enough — they don't need the third. If the group ever splits into two separate pairs that can't talk to each other (like a bad phone signal), *at most one* of those pairs can ever have two people in it, so only one pair can ever make a "two of three" decision at once — the other pair, being just one person, can't do anything by themselves. That's the whole trick behind avoiding chaos: never let a decision count unless more than half of the whole group approved it, because then two different "more than half" groups, even picked on two totally different days, are mathematically guaranteed to have at least one friend in common — so they can never *disagree* without that shared friend noticing the contradiction.

The "leader" is just whichever friend currently has the job of calling everyone and writing down the decision in a shared notebook (the log) in order, so nobody's confused about what happened when.

## First-principles breakdown

**Claim 1 — "With an odd quorum system, split-brain is structurally impossible, not just unlikely."**
1. Strip the framing: this isn't about trusting software to behave correctly; it's a counting argument.
2. Ground truths it depends on: (a) a majority is *strictly* more than half of a *fixed, known* total server count; (b) a server only ever casts one vote (or accepts one committed value) per decision round; (c) a network partition, by definition, can't let two sub-groups both exceed half of the *same* fixed total simultaneously — that's arithmetically impossible (if `A + B = N` and `A > N/2`, then `B < N/2`, always).
3. What's empirically grounded vs. assumed: the arithmetic is airtight *given* the total server count is fixed and known to all participants. It silently assumes servers don't lie about their vote or forge messages (a Byzantine-fault assumption violation, acknowledged by Wikipedia's coverage of Raft: base Raft explicitly assumes crash failures, not malicious ones).
4. Rebuilt plainly: you can't have two different groups both be "more than half" of the same fixed pie at the same time — this is just fractions, not an engineering achievement.
5. Boundary condition this reveals: the guarantee evaporates the instant the "fixed, known total" assumption breaks — e.g. during a live cluster-membership change (adding/removing servers), which is exactly why Raft's reconfiguration mechanism (Section 6 of the paper, not covered here) is flagged by the lecturer as unusually hard, and per Wikipedia has had at least one real safety bug found in 2014 and no completed formal proof.

**Claim 2 — "Randomized election timeouts make split votes merely unlikely, not impossible."**
1. Plain claim: picking a random wait time per server, instead of a fixed one, tends to desynchronize who becomes a candidate first.
2. Ground truths: this only works if (a) the random values are drawn independently per server, (b) the range is wide enough that the *expected gap* between the two smallest draws reliably exceeds one full message round-trip time, and (c) each server draws a *fresh* random number every time its timer resets (reusing the same number risks the exact same two servers colliding forever).
3. What's empirically grounded vs. merely probabilistic: this is a genuinely probabilistic guarantee, not an absolute one — the lecture is explicit that a split vote is still *possible* even with randomization, just increasingly unlikely as the timeout range widens relative to round-trip time. There's a real engineering tradeoff, not a clean constant.
4. Rebuilt: you're trading a tunable amount of "unlucky-coincidence risk" for a tunable amount of "recovery latency" (wider range = slower failover, on average, when the leader really has died).
5. Boundary/hidden assumption surfaced: the whole scheme assumes the heartbeat interval and RPC round-trip time are themselves fairly stable and well-characterized — on a highly congested or bursty network, the "two to three times the heartbeat interval" minimum and the round-trip-based maximum sizing both become unreliable, and split votes (or worse, no progress at all) become more likely exactly when the system is already struggling.

## Visual representation

```mermaid
flowchart TB
    subgraph Replica1["Replica 1 (Leader)"]
        KV1[Key-Value / App layer]
        RL1[Raft layer: log + term + vote state]
        KV1 <--> RL1
    end
    subgraph Replica2["Replica 2 (Follower)"]
        KV2[Key-Value / App layer]
        RL2[Raft layer: log + term + vote state]
        KV2 <--> RL2
    end
    subgraph Replica3["Replica 3 (Follower)"]
        KV3[Key-Value / App layer]
        RL3[Raft layer: log + term + vote state]
        KV3 <--> RL3
    end
    Client[Client] -->|Put/Get request| KV1
    RL1 -->|AppendEntries RPC| RL2
    RL1 -->|AppendEntries RPC| RL3
```

```mermaid
sequenceDiagram
    participant C as Client
    participant L as Leader (Raft)
    participant F1 as Follower 1 (Raft)
    participant F2 as Follower 2 (Raft)
    C->>L: Put(k, v)
    L->>L: Start() appends to own log
    L->>F1: AppendEntries(entry)
    L->>F2: AppendEntries(entry)
    F1-->>L: reply (ack)
    Note over L: Majority reached (L + F1) — entry committed
    L->>L: execute, apply to state
    L-->>C: reply
    Note over L,F2: Commit index piggybacked on NEXT AppendEntries (no extra message)
    L->>F2: AppendEntries(next entry, commitIndex)
    F2->>F2: execute previously-committed entry
```

```mermaid
flowchart LR
    A[Leader sends heartbeats] -->|heartbeats keep arriving| A
    A -->|leader dies / partitioned away| B[Follower election timers running, each a FRESH random duration]
    B -->|Server X's timer fires FIRST, with enough gap| C[Server X becomes candidate: term++, votes self, sends RequestVote]
    C -->|gets majority votes before anyone else times out| D[Server X becomes Leader, sends heartbeats]
    B -->|two timers fire close together| E[Split vote: no majority, new term starts, timers reset with NEW random values]
    E --> B
```

## Worked example — built directly in your vault
See `Examples/Lecture6-majority-quorum-sim.go` — a small Go program simulating 5 servers and two majority sets chosen at different simulated "times" (e.g. {1,2,3} and {3,4,5}), proving by brute-force enumeration that *every* possible pair of majority sets out of 5 servers shares at least one member. This is the concrete, checkable version of the "majority overlap" argument this lecture's entire safety case rests on.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth, the direct translation is:
1. **Map this onto what you already know about Oracle RAC / database failover clusters.** Oracle RAC and similar clustered-DB setups use a **voting disk / quorum device** mechanism that is conceptually identical to Raft's majority vote — it exists specifically to prevent two nodes from both believing they own the same database files (the exact split-brain scenario from section 2 above). If you've ever configured a voting disk count (must be odd) or debated 2-node vs. 3-node RAC quorum, you've already made the "2F+1" decision in production, just under a different vocabulary.
2. **The next time you design a leader-election or distributed-lock feature (e.g. a Spring Boot service using Hazelcast's CP Subsystem, or ZooKeeper/etcd for leader election), ask explicitly: "what's my quorum size, and what happens to my minority partition?"** Both Hazelcast's CP Subsystem and etcd use Raft internally (confirmed by Wikipedia's "production use" list) — understanding this lecture means you can read their docs about "quorum loss" and actually know what's happening underneath, rather than treating it as a black box.
3. **When you next write a distributed cache invalidation or session-replication feature, consciously decide: does a write need to be acknowledged by a majority of replicas before I tell the caller it succeeded (Raft-style, strong but slower), or is "fire and forget" to all replicas acceptable (weaker, faster)?** This lecture's AppendEntries/majority-ack pattern is the template for the first option.
4. **Practice the mental model of "term numbers" the next time you debug a stale-leader bug in any leader-election library** — a monotonically increasing term/epoch number attached to every decision is the standard fix for "an old leader doesn't realize it's been replaced," and it recurs across ZooKeeper (`zxid`), Kafka (`epoch`), and Kubernetes leader-election leases.

Checklist for this week:
- [ ] Open Oracle RAC's (or your current employer's clustered DB's) documentation on voting disks/quorum and map each term onto this lecture's vocabulary (quorum = majority, voting disk count = `2F+1`).
- [ ] If you use ZooKeeper, etcd, or Hazelcast anywhere in your stack, look up whether it's Raft-based (several are, per this note's Sources section) and read one page of its leader-election docs with this lecture's model in hand.
- [ ] Trace through, on paper, what happens to a 3-node Raft-based service you use (or etcd/ZooKeeper) if exactly 1 node is network-partitioned away — confirm for yourself that the remaining 2-node majority keeps serving.

## What the source doesn't tell you — community perspective (Wikipedia, 2026)
- **Raft is explicitly NOT Byzantine fault tolerant** — it assumes crash failures only, never malicious/lying servers. A 2023 academic study (cited on Raft's Wikipedia page) found blockchain systems built on Raft are vulnerable to Byzantine attacks specifically because client-side requests aren't authenticated — a limitation this lecture doesn't mention because it's entirely out of scope for the course's trust model.
- **The single-leader design is also Raft's main criticized weakness**: all reads, writes, and log replication funnel through one leader, creating both a performance bottleneck and (ironically) a conceptual single point of contention even though it's not a single point of *failure*. A 2019 paper ("In Search of a Scalable Raft-based Replication Architecture," cited on Wikipedia) specifically targets this scalability ceiling.
- **Cluster reconfiguration (changing server membership) was never formally proven safe** — one of the original paper's own co-authors (Diego Ongaro) attempted a formal safety proof in his PhD dissertation and didn't complete it due to the complexity; a real safety bug in single-server membership changes was found and reported in 2014 on the official raft-dev mailing list.
- **Raft is used far more widely in production than this 2020 lecture would suggest**, six years later: CockroachDB, etcd, Hazelcast's CP Subsystem, IBM MQ, MongoDB (a variant), Neo4j, RabbitMQ (quorum queues), ScyllaDB, Splunk, TiDB/TiKV, YugabyteDB, ClickHouse Keeper, Redpanda, and even Apache Kafka's newer KRaft mode (replacing ZooKeeper) all use Raft or a Raft variant for exactly the majority-vote log-replication pattern taught in this lecture.
- **Production Raft implementations commonly add two extensions** the base paper (and this lecture) don't cover: **Pre-Vote** (check informally with other servers before actually incrementing the term and triggering a disruptive election, avoiding unnecessary elections when a server rejoins after a network blip) and **leadership transfer** (an orderly-shutting-down leader can explicitly hand off leadership rather than making everyone wait for a timeout).

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background and the DSA/systems-architect roadmap, this lecture is the clearest bridge yet between "distributed systems theory" and things you may have already configured without the underlying theory: Oracle RAC voting disks, Kubernetes leader-election leases (which also use a term-like "lease" and majority-like etcd backing), and any Spring Cloud service that leans on ZooKeeper/etcd/Hazelcast for leader election. The open question worth deciding for yourself: when you eventually design your own distributed component, will you *build* your own Raft-style consensus (rarely the right call — it's notoriously easy to get subtly wrong, as this lecture's own Lecture-7 cliffhanger foreshadows), or will you *depend on* an existing Raft-based system (etcd, ZooKeeper, a Raft library) for coordination? This lecture's content is really the case for "understand this deeply enough to use it correctly, but don't reimplement it" for all but the Lab 3 assignment itself.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, why majority-overlap (not just "majority" alone) is the property that actually prevents split-brain.
- [ ] Be able to draw the `Start()` → `AppendEntries` → majority ack → commit → apply-channel flow from memory, including where the commit index gets piggybacked.
- [ ] Be able to explain, out loud, why an old leader stuck in a minority partition is safe (can't commit) but why this reasoning does NOT yet cover what happens to entries it sent before the partition — that's Lecture 7.
- [ ] Review the election-timeout tuning tradeoffs (minimum ≥ few heartbeat intervals; maximum trades recovery speed vs. split-vote risk) before implementing Lab 3's election timer.

## Questions / things to decide for your own vault
- Do you want a dedicated "Raft mental model" cheat-sheet entry (in the course's eventual Cheat Sheet, Step 5b) consolidating this lecture's and Lecture 7's rules into one page once Lecture 7 is done?
- Is it worth building a small Go simulation of the full election-timeout-randomization split-vote scenario (beyond the majority-overlap one already built), to see the probability of a split vote empirically for different timeout ranges? Flagged here as optional — not built in this pass.

## Practice
- Exercises: [[Lecture 6 - Exercises]] · Answers: [[Lecture 6 - Exercises - Answers]]
- Quiz: [[Lecture 6 - Quiz]] · Answers: [[Lecture 6 - Quiz - Answers]]
- First-principles assignments: [[Lecture 6 - First-Principles Assignments]] · Answers: [[Lecture 6 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture6` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Raft (algorithm) — Wikipedia](https://en.wikipedia.org/wiki/Raft_(algorithm)) — used throughout the community-perspective and first-principles sections (Byzantine-fault limitation, leader-bottleneck criticism, reconfiguration safety history, production adopters, Pre-Vote/leadership-transfer extensions)
- [Raft Consensus Algorithm — official site](https://raft.github.io/) — the paper's home, "In Search of an Understandable Consensus Algorithm" (Ongaro & Ousterhout, 2013/2014)

## Footnotes
[^1]: Ongaro, Diego; Ousterhout, John (2014). "In Search of an Understandable Consensus Algorithm" (Extended Version). https://raft.github.io/raft.pdf — the paper this lecture (and the course's assigned reading through Section 5) is based on.
[^2]: Deyerl, Christian; Distler, Tobias (2019). "In Search of a Scalable Raft-based Replication Architecture," PaPoC '19 — cited by Wikipedia as the source for the single-leader bottleneck criticism.
[^3]: "bug in single-server membership changes," raft-dev mailing list (2014), referenced via Wikipedia's Raft article — the real safety bug found in Raft's cluster-reconfiguration mechanism.

## Claude's pick — what I'd flag as most important
- The **majority-overlap property** (section 4) is the single idea this entire lecture builds toward — if you only remember one thing, remember that two majorities chosen at different times are mathematically guaranteed to share a server, and that's the entire reason Raft is safe.
- The **piggybacked commit index** (no separate commit RPC) is a small but very real engineering lesson: avoiding an extra message type by riding information on a message you were already going to send is a pattern worth recognizing elsewhere in distributed systems design.
- The lecture **deliberately ends on an unresolved puzzle** (log divergence after a crash) — resist the urge to guess the answer before Lecture 7; the ground rules given (majority-held entries can't be discarded; minority-held ones can be) are enough to reason about it, but the actual leader-side algorithm for forcing consistency is genuinely non-obvious and worth getting from Lecture 7 rather than inventing yourself.

## Related
- Previous: [[Lecture 5 - Go, Threads, and Raft]]
- Next: [[Lecture 7 - Fault Tolerance Raft (2)]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
