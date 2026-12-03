---
title: "Chapter 9 — The Trouble with Distributed Systems"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, distributed-systems, networks, clocks, ddia]
status: done
---

# Chapter 9 — The Trouble with Distributed Systems

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition — Martin Kleppmann & Chris Riccomini. Chapter 9: "The Trouble with Distributed Systems." Source: the user's uploaded file.

> [!summary] One-line takeaway
> A distributed system has no shared memory and no reliable clock, only an unreliable network carrying messages with unbounded delay, so a node can never truly know the state of another node — it can only make a guess, and every algorithm this chapter's successor (Chapter 10) builds has to be designed around that fundamental uncertainty rather than around it.

## Prerequisite concepts (read this first if you are new to this topic)

Before reading about distributed failures, keep these four basics in mind:

- **Packet.** Data sent over a network is chopped into small chunks called packets. Each packet can be delayed, lost, or arrive out of order.
- **Timeout.** A timer your code sets when waiting for a reply ("if I don't hear back in 2 seconds, give up").
- **Garbage collection (GC) pause.** Languages like Java, Go, Python, and JS periodically pause your program for milliseconds (or sometimes seconds!) to clean up unused memory.
- **NTP (Network Time Protocol).** The background service computers use to sync their wall clocks over the internet — accurate to milliseconds at best, not microseconds.

## Why this chapter matters

Chapters 6-8 described techniques (replication, sharding, transactions) that quietly assumed coordination across nodes works. This chapter turns pessimism all the way up and catalogs everything that can actually go wrong: networks, clocks, and process pauses. It directly motivates Chapter 10's consensus algorithms, since nothing in this chapter can be fixed by cleverness alone — it has to be fixed by formalizing what you can and can't assume (system models) and building algorithms that stay correct even under those assumptions.

## Direct quotes from the book

> [!quote] On the defining feature of distributed systems
> "In a distributed system, there may well be some parts of the system that are broken in an unpredictable way, even though other parts of the system are working fine. This is known as a partial failure."

> [!quote] On why you can't tell what went wrong
> "If you send a request to another node and don't receive a response, it is impossible to tell why."

> [!quote] On the two points of no return for clocks
> "It doesn't make sense to think of a clock reading as a point in time. It is more like a range of times, within a confidence interval."

> [!quote] On fencing tokens
> "We can then require that every time a client sends a write request to the storage service, it must include its current fencing token."

> [!quote] On the hidden cost of assuming otherwise
> "A node in a distributed system must assume that its execution can be paused for a significant length of time at any point, even in the middle of a function."

## The chapter in full (so you never need to re-read it)

### Faults and partial failures

A single computer is, by deliberate design, either fully working or completely broken — hardware faults usually cause a total crash rather than a silently wrong answer, because a crash is easier to reason about than corrupted results. A distributed system has no such luxury: because it is made of many computers connected by a network, some parts can be broken in an unpredictable way while others work fine. This is called **partial failure**, and it is fundamentally **nondeterministic** — the exact same operation might succeed, fail, or hang unpredictably on different attempts, and you may never even learn whether it ultimately succeeded. Coda Hale's anecdote, quoted directly in the book, lists real failures one ops engineer has personally seen: long-lived network partitions within one datacenter, power-unit failures, switch failures, accidental power cycling of whole racks, whole-datacenter backbone and power failures, and a driver crashing a truck into a datacenter's HVAC system. Yet this same nondeterminism, once tolerated, is what makes rolling upgrades possible — rebooting one node at a time while the system as a whole stays up. Fault tolerance is how you build a system more reliable than any of its individual parts.

### Unreliable networks

The internet and most datacenter networks are **asynchronous packet networks**: a node can send a message, but the network makes no promise about when, or whether, it arrives. If you send a request and get no response, Figure 9-1 enumerates the genuinely indistinguishable possibilities: the request was lost, it's queued somewhere and will arrive late, the remote node failed, the remote node is just slow (e.g. a long GC pause) and will respond eventually, the response was lost, or the response is merely delayed. The sender fundamentally cannot tell which. The only practical tool is a **timeout** — give up waiting after some period — but a timeout tells you nothing about whether the remote node actually processed your request.

**TCP** is often called "reliable," since it retransmits dropped packets, reorders out-of-order ones, and checksums for corruption, plus provides congestion/flow control. But TCP's reliability only covers a single connection: it can't tell whether an acknowledged packet was actually handled by the *application* (only that the OS kernel received it), it can't guarantee a retransmission will succeed if the cable is physically unplugged, and if a connection drops and you reconnect and resend, data can be duplicated. If you need certainty that a request succeeded, you need a positive response from the application itself, not just from TCP.

**Network faults in practice** are not rare, even inside a single company's own datacenter: one study found about 12 network faults per month in a medium-sized datacenter, roughly half disconnecting a single machine and half an entire rack; adding redundant networking gear doesn't help as much as you'd hope, because it doesn't guard against human misconfiguration, a major cause of outages; wide-area fiber interruptions have real documented causes including cows, beavers, and sharks; round-trip times of several minutes have been observed across cloud regions at high percentiles; and communication can be **asymmetric** — node A can reach B, B can reach C, but A cannot reach C, or a network interface can drop all inbound packets while still successfully sending outbound ones. A network partition (netsplit) is just one part of the network being cut off; it's conceptually no different from any other network interruption, and it has nothing to do with sharding (also sometimes called "partitioning," confusingly, see Chapter 7). Poorly tested network-fault handling can produce arbitrarily bad outcomes: a cluster that deadlocks permanently even after the network recovers, or (in one real case the book cites) a system that deletes all of its own data.

**Fault detection** is harder than it sounds. You sometimes get explicit feedback (an OS-level RST/FIN if no process is listening on a port, a script notifying peers of a clean crash, a switch-management-interface query, an ICMP "destination unreachable" from a router), but none of these are guaranteed, and a router's own unreachability signal is itself subject to every limitation that applies to any other network participant. Mostly, you're left with timeouts, and timeouts force a trade-off: too short, and healthy-but-slow nodes get falsely declared dead; too long, and the system waits needlessly before recovering from an actually-dead node.

**Timeouts and unbounded delays**: in a hypothetical network with a guaranteed maximum packet delay *d* and a guaranteed maximum node response time *r*, you could safely use 2d + r as your timeout. Real networks and real servers provide neither guarantee — delays are genuinely unbounded, driven mostly by **queueing**: packets queue at a congested switch (Figure 9-2), at the receiving machine's OS if all CPU cores/threads are busy, inside a VM monitor if the VM itself is paused while sharing a core, and at the sender because TCP's own congestion control limits outbound rate. UDP sidesteps some of this (no retransmission, no flow control) and is the right choice when stale data is worthless — a dropped VoIP packet is better filled with silence than retransmitted late. Public clouds and multitenant datacenters add "noisy neighbor" variability, since network links, switches, and even per-machine CPUs are shared with other customers whose usage you can't see. In practice there is no theoretically "correct" timeout value — it must be determined experimentally, ideally with a system (like the Phi Accrual failure detector used in Akka and Cassandra) that continuously measures response-time variability and adjusts automatically, rather than a fixed constant.

**Synchronous vs. asynchronous networks**: the traditional telephone network is synchronous — a call reserves a fixed circuit with guaranteed bandwidth for its entire duration, so there's no queueing and a fixed, bounded maximum latency. Datacenter networks and the internet use packet switching instead, precisely because most traffic (web pages, email, file transfers) is bursty and doesn't have a fixed bandwidth requirement the way a phone call does — packet switching maximizes utilization of the wire at the cost of queueing and unbounded delay. This is a genuine cost/benefit trade-off, not a law of nature: static resource partitioning (like a phone circuit, or a dedicated CPU core) buys predictable low latency at the cost of lower utilization (and thus higher cost per byte/cycle), while dynamic sharing (like TCP, like multitenant CPU scheduling) buys better utilization at the cost of variable delay. Quality-of-service mechanisms can approximate circuit-like guarantees on packet networks, but they are not enabled in multitenant public clouds or over the open internet today, so unbounded delay has to be assumed.

### Unreliable clocks

Modern computers have **two distinct kinds of clocks** that must never be confused:
- A **time-of-day clock** (`CLOCK_REALTIME` on Linux, `System.currentTimeMillis` in Java) reports the actual calendar date/time, synchronized via NTP against external time sources. It can jump — forward or backward — if it's too far out of sync and gets forcibly reset, or around a leap second, which makes it unsuitable for measuring durations.
- A **monotonic clock** (`CLOCK_MONOTONIC`, `System.nanoTime`) is guaranteed to only move forward and is suitable for measuring elapsed time (like a stopwatch), but its absolute value is meaningless and can never be compared across machines.

Clock synchronization is far less reliable than most engineers assume: quartz clocks genuinely drift (Google assumes up to 200 ppm drift for its own servers, equivalent to roughly 17 seconds of drift per day without resync); misconfigured firewalls can silently cut a node off from NTP for a long time before anyone notices; NTP accuracy over the public internet is typically tens of milliseconds at best, and can spike past a second under congestion; some NTP servers are simply wrong, sometimes by hours; and leap seconds have crashed real production systems because many implementations assume every minute is exactly 60 seconds. Clock faults are especially dangerous specifically because they're silent — a broken CPU or network usually fails loudly and gets fixed quickly, while a drifting clock just quietly, invisibly corrupts whatever depends on it being accurate.

Figure 9-3 shows the concrete danger of **using timestamps to order events across nodes**: client A writes `x = 1` on node 1, which is later overwritten with an increment to `x = 2` by client B on node 3, but because of a small clock skew between nodes 1 and 3, the earlier write (`x=1`) ends up tagged with a *later* timestamp (42.004s) than the causally-later write (`x=2`, tagged 42.003s). Under last-write-wins (LWW) conflict resolution, a node receiving both writes will keep the wrong one and silently lose the increment — even though the clock skew here (under 3ms) is better than most real deployments achieve. Using client-supplied timestamps for LWW (as Cassandra and ScyllaDB can) has three concrete failure modes: writes can silently vanish if a lagging-clock node can't overwrite a faster-clock node's value until the skew elapses; LWW can't distinguish a truly concurrent write from one that causally happened after another; and two nodes can independently produce identical timestamps, especially at millisecond resolution, requiring a random tiebreaker that can itself violate causality. No amount of NTP tightening fully fixes this, since you'd need clock error smaller than network delay, which is not achievable. **Logical clocks** (incrementing counters, not oscillating crystals) are the safer tool for pure event ordering, covered in Chapter 10.

The book's own clock-reading advice: never treat a clock reading as a single precise point in time — treat it as a **confidence interval** (an earliest-possible and latest-possible value), since the true error depends on drift since last sync plus NTP server uncertainty plus round-trip time. Most APIs don't expose this interval at all. Google Spanner's **TrueTime API** (and Amazon's ClockBound) explicitly return `[earliest, latest]`, and Spanner uses this to implement cross-datacenter snapshot isolation: if two transactions' confidence intervals don't overlap, their relative order is certain; Spanner deliberately *waits out the length of the confidence interval* before committing a read/write transaction specifically to guarantee this non-overlap, which is why Google deploys GPS receivers and atomic clocks in every datacenter — not because exotic hardware is strictly required, but because it keeps the confidence interval (and thus the forced wait) as small as possible.

**Process pauses** are the third danger, illustrated by a naive leader-leasing loop that checks `lease.expiryTimeMillis - System.currentTimeMillis() < 10000` before processing a request. Two bugs: first, it compares a lease expiry set by a different machine's clock against the local clock (a synchronized-clocks assumption); second, even using a purely local monotonic clock, it assumes negligible time passes between the check and `process(request)` actually running — an assumption that a long enough pause silently breaks. Such pauses are not exotic: thread contention, a stop-the-world garbage collection pause (historically minutes long, though modern collectors are far better), a suspended/resumed VM (sometimes deliberately, for live migration), a suspended laptop, an OS context switch of arbitrary length under load, blocking synchronous disk I/O (sometimes triggered invisibly, like Java's classloader lazily loading a class file), memory-pressure paging/thrashing, or even an operator accidentally sending SIGSTOP. **A node must assume its own execution can be paused at literally any point, for an unbounded time, without being told.** Hard real-time systems (flight control, airbags) solve this with an entirely different stack (real-time OS, documented worst-case execution times, restricted/no dynamic memory allocation) at the cost of lower throughput and much higher engineering expense — not a realistic option for most server-side data systems, which must instead just tolerate pauses and clock instability as a fact of life. (Garbage-collection impact specifically can be mitigated — object pooling, off-heap allocation, treating an upcoming GC pause like a brief planned outage by draining traffic first, restarting processes before long-lived garbage accumulates — but none of these eliminate pauses entirely.)

### Knowledge, truth, and lies

Since a node can never be certain of another node's true state, and can't even fully trust its own judgment (a node that's been paused for a minute has no way of knowing that from the inside), distributed algorithms lean on **quorums** — decisions require agreement from a minimum number of nodes, most commonly an absolute majority, rather than trusting any single node's opinion. A majority quorum tolerates a minority of faulty nodes (1 of 3, 2 of 5) and is inherently safe, since two conflicting majorities can never both exist simultaneously in the same system.

**Distributed locks and leases** are a classic place this goes wrong. A lease is a lock with a timeout, reassignable to a new holder if the old one stops responding. The book's own real-world example: a buggy HBase implementation let a paused "zombie" client (Figure 9-4) believe it still held a valid lease after it had actually expired, so it kept writing and corrupted a file once another client had legitimately taken over — a real, previously shipped bug, not a hypothetical. Figure 9-5 shows an equally dangerous variant with no pause at all: a client's write is simply delayed in the network for a long time (packets really can be delayed by a minute or more), arriving after its lease has already expired and been reassigned.

The term for a client that doesn't yet know it has lost its lease is a **zombie**, and defending against it is called **fencing it off**. Attempting to fence zombies by forcibly shutting them down (STONITH, "shoot the other node in the head") doesn't actually work: it can't stop a write that's already in flight and merely delayed in the network, nodes can end up shutting each other down, and by the time a zombie is detected and killed it may already be too late. The book's recommended, more robust solution (Figure 9-6): every time the lock service grants a lease, it also returns a monotonically increasing **fencing token** (called a sequencer in Chubby, an epoch number in Kafka, a ballot/term number in consensus algorithms). The storage service then requires every write to include its current token and rejects any write carrying an older token than one it has already accepted — so even a zombie's delayed write is safely refused. This same technique extends to leaderless, LWW-based replicated stores by embedding the fencing token in the most-significant bits of the write timestamp, guaranteeing the new leaseholder's timestamps always sort higher than the old one's, regardless of actual clock time.

**Byzantine faults** — nodes that actively lie, send contradictory messages, or behave maliciously — are a strictly harder problem (the Byzantine Generals Problem), but the book is explicit that they're out of scope for the systems this book is about: in a company-controlled datacenter, nodes can be trusted not to maliciously lie (even if they can fail or pause), and Byzantine fault tolerance is prohibitively expensive to engineer in practice, only justified in aerospace (radiation-induced memory corruption) or genuinely trustless multi-party settings like blockchains. A software bug deployed identically to every node isn't fixed by Byzantine fault tolerance either, since the same bug would hit every replica of the "independent" check. What *is* worth defending against, even in a trusted datacenter, are **weak forms of lying** that aren't malicious: corrupted network packets that slip past TCP/UDP checksums (defend with application-level checksums or TLS), malformed or malicious *client* input (defend with input validation/sanitization, since end-user devices genuinely are untrusted), and misconfigured NTP servers reporting wildly wrong time (defend by querying several servers and discarding outliers, as NTP clients already do).

### System model and reality

To design algorithms independent of any one hardware/software configuration, you formalize a **system model** — the explicit assumptions an algorithm is allowed to make. Three timing models are in common use: the **synchronous model** (bounded network delay, bounded pauses, bounded clock error — unrealistic for most real systems), the **asynchronous model** (no timing assumptions at all, not even a clock — extremely restrictive to design for), and the **partially synchronous model** (behaves synchronously most of the time, but sometimes exceeds all bounds) — the one the book calls the most realistic description of real systems. Separately, node-failure models range from **crash-stop** (a node fails by crashing and never returns), through **crash-recovery** (a node may crash and later restart, with stable storage surviving the crash but memory state lost), to **degraded performance / limping nodes** (a node that's alive and even responds to health checks, but is too slow to do real work — arguably harder to handle than a clean crash), up to full **Byzantine (arbitrary) faults**. The partially synchronous model combined with crash-recovery faults is, per the book, generally the most useful combination for modeling real systems.

Correctness for a distributed algorithm is defined by stating its required **properties**, which split into two categories:
- **Safety properties** ("nothing bad happens") — if violated, the violation is permanent and traceable to one exact moment; a correct algorithm must guarantee these hold in *every* situation the system model allows, even total failure.
- **Liveness properties** ("something good eventually happens," note the word "eventually" — eventual consistency is itself a liveness property) — these are allowed caveats, like "a response is guaranteed only if a majority of nodes haven't crashed and the network eventually recovers."

Even a provably correct algorithm meets messy reality: a crash-recovery model assumes stable storage survives a crash, but real disks can be corrupted or wiped by firmware bugs or misconfiguration, which breaks quorum algorithms that depend on nodes faithfully remembering what they claim to have stored. Real implementations often end up handling the theoretically-impossible case anyway, even if the handling is just an error message and a human operator cleaning up the mess — which the book notes is exactly the gap between computer science (the idealized model) and software engineering (making the idealized model survive contact with reality).

### Formal methods and randomized testing

Because concurrency, partial failure, and network delay together create an enormous space of possible states, several complementary verification techniques have emerged:
- **Formal proof / model checking**: describing an algorithm mathematically (e.g. in TLA+, Gallina, or FizzBee) and systematically exploring its state space to check invariants. Model checkers can't cover an infinite state space exhaustively, but they've found real, nonobvious bugs in production systems (CockroachDB, TiDB, Kafka), including an ambiguity-caused data-loss bug in Viewstamped Replication found via TLA+.
- **Fault injection**, including production "chaos engineering" (Netflix's Chaos Monkey is the canonical example): deliberately injecting real faults (killed processes, unmounted disks, severed network connections) into a running system, often via a framework like Jepsen, which the book credits with finding critical bugs in many widely used systems.
- **Deterministic simulation testing (DST)**: runs your actual code (not an abstract model) through a huge number of randomized executions, with network, I/O, and clock all replaced by controllable mocks, so a failing run can be *exactly replayed* once discovered — something fault injection alone can't do, since it doesn't control timing precisely. The book names three implementation strategies: application-level (FoundationDB's Flow framework, TigerBeetle's single-event-loop state machine), runtime-level (patching an async runtime to force sequential execution, like FrostDB on Go or Rust's MadSim), and machine-level (a custom deterministic hypervisor, as Antithesis builds).

The chapter closes by naming **determinism itself** as a recurring, powerful idea across distributed system design generally — not just in DST, but also in event sourcing (deterministically replaying an event log to rebuild a view), durable execution/workflow engines (which require workflow code to be deterministic to replay safely), and state-machine replication (independently executing the same deterministic sequence of operations on every replica, whether via statement-based replication or stored-procedure serial execution). Full determinism is harder to achieve than it sounds, though — even with I/O, network, clocks, and RNGs all mocked, residual nondeterminism can creep in from things like unordered hash-table iteration or whether a resource limit (OOM, stack overflow) happens to get hit.

### Summary

The chapter's central message: whenever software does anything involving another node, it may fail, go slow, or simply not respond, and you will usually have no reliable way to tell which. Detecting a fault at all is hard (timeouts can't distinguish a dead node from a slow network, and a "limping" node that's alive-but-too-slow is harder still to handle than a clean crash); and once detected, acting on it safely is harder yet, since there's no shared memory or global clock to coordinate with. Chapter 10 picks up directly from here, building consensus algorithms that provide real guarantees despite exactly these constraints.

## Core concepts (quick-scan version)

| Term | One-line definition |
|---|---|
| Partial failure | Some parts of a distributed system break unpredictably while others keep working |
| Asynchronous packet network | A network that gives no guarantee about message delivery time or whether it arrives at all |
| Timeout | The only practical (imperfect) way to detect that a remote node or message might have failed |
| Network partition / netsplit | Part of the network cut off from the rest; not the same as sharding |
| Queueing | The main source of variable network delay — at switches, receiving OS, VM monitors, and the sender's own TCP stack |
| Time-of-day clock | Wall-clock time, NTP-synchronized, can jump forward or backward |
| Monotonic clock | Only ever moves forward; good for measuring elapsed time, meaningless to compare across machines |
| Clock confidence interval | The honest representation of a clock reading: a range, not a single precise point |
| TrueTime / ClockBound | APIs that expose a clock's confidence interval explicitly, used by Spanner for cross-datacenter snapshot isolation |
| Process pause | An unbounded, unannounced suspension of a node's execution (GC, VM pause, swapping, SIGSTOP, etc.) |
| Quorum | A majority-vote mechanism so no single unreliable node's opinion is trusted alone |
| Lease | A lock with a timeout, reassignable if the holder stops responding |
| Zombie | A client that doesn't yet know it lost its lease and still believes it's the current holder |
| Fencing token | A monotonically increasing number issued with each lease, used to reject writes from an outdated holder |
| Byzantine fault | A node that actively lies or behaves maliciously, not just fails or slows down |
| System model | The explicit, formalized assumptions an algorithm is allowed to rely on |
| Safety property | "Nothing bad happens," must hold in every situation the system model allows |
| Liveness property | "Something good eventually happens," allowed caveats like "if a majority survives" |
| Deterministic simulation testing (DST) | Running real code through many randomized, fully replayable simulated executions |

## Explain it simply (the Feynman test)

Imagine mailing a letter to a friend asking "Please delete my photo," and waiting by your mailbox. After a week, no reply arrives. Why? Maybe the mail truck crashed (request lost), maybe your friend deleted it and their reply got lost (response lost), or maybe your friend is just on vacation and will open it next Tuesday (slow node). From your mailbox, **all three look identical: silence.** That is the core problem of distributed systems.

Now imagine your friend has a **lease** (a temporary permission slip) to edit a shared notebook from 1:00 to 1:05. At 1:04, your friend falls asleep (a **process pause**), wakes up at 1:07 thinking it's still 1:04, and writes in the notebook — clobbering someone else's work! That's a **zombie** client. The fix is a **fencing token**: every new permission slip gets a higher number (#33, #34...). The notebook itself checks the number and refuses to accept a page from #33 once it has already seen #34.

## First-principles breakdown

**Claim: "A timeout means the remote node is dead."** Decompose this claim to its root: a timeout is defined purely as "I have not received a response within time T." That is a statement about *your own observation*, not about the remote node's actual state. The only thing a timeout can ever tell you is the absence of evidence, and absence of evidence is consistent with at least five entirely different underlying realities the chapter enumerates (request lost, response lost, node crashed, node merely slow, response merely delayed) — a timeout cannot distinguish among them because the information needed to distinguish them (what actually happened on the other end) never reaches you by definition of the failure. The deeper, more general principle hiding here: in an asynchronous network, "no answer yet" and "no answer ever" are fundamentally indistinguishable from the sender's side, which is exactly why every fault-detection mechanism in this chapter (timeouts, leases, quorums) is a probabilistic risk trade-off (false positive vs. false negative) rather than a definitive test — there is no clever engineering fix for this, because it is a structural limit of what information can cross an asynchronous channel, not a limit of current technology.

**Claim: "If we just synchronize clocks well enough, timestamp-based ordering will be reliable."** Rebuild this from fundamentals rather than take the intuition at face value. Ordering two events correctly by timestamp requires that the *difference* between their true timestamps exceeds the *combined clock error* of both machines involved — otherwise, you cannot tell from the numbers alone which one actually happened first. Clock error, as the chapter shows, is itself bounded from below by network round-trip time to whatever reference clock is being used to synchronize, since synchronization messages must themselves cross the same unreliable, variable-delay network described earlier in the chapter. This produces a genuine logical dependency, not just an engineering inconvenience: to guarantee correct ordering via timestamps, you'd need clock error smaller than network delay, but clock synchronization accuracy is itself *limited by* network delay — the thing you're trying to beat is also the ceiling on how well you can ever do. This is exactly why the chapter introduces logical clocks as a genuinely different solution category (ordering derived from message causality, not from measuring elapsed physical time) rather than a better version of the same physical-clock idea — no amount of incremental clock-accuracy engineering closes this gap, because it's circular by construction.

## Visual representation

![Figure 9-1: request/response ambiguity](Images/Ch9-Figure-9-1-request-response-ambiguity.png)
*The book's own Figure 9-1 — three outcomes (lost request, dead node, lost response) that look identical from the sender's point of view.*

![Figure 9-3: timestamp ordering failure](Images/Ch9-Figure-9-3-timestamp-ordering.png)
*The book's own Figure 9-3 — a causally-later write ends up with an earlier timestamp due to clock skew, so last-write-wins silently drops it.*

![Figure 9-4: the distributed lock bug](Images/Ch9-Figure-9-4-distributed-lock-bug.png)
*The book's own Figure 9-4 — a real bug class (previously present in HBase): a paused zombie client believes its lease is still valid and corrupts storage.*

![Figure 9-6: the fencing-token fix](Images/Ch9-Figure-9-6-fencing-tokens.png)
*The book's own Figure 9-6 — a monotonically increasing fencing token lets the storage service safely reject a zombie's outdated write.*

```mermaid
flowchart TD
    A["You sent a request, got no response in time"] --> B{"Was it a request, a response,\nor the node itself that was lost/delayed?"}
    B --> C["Impossible to know from the sender's side alone"]
    C --> D["Only option: pick a timeout"]
    D --> E{"Timeout too short?"}
    E -->|Yes| F["False positive: healthy-but-slow node\ndeclared dead, risk of cascading overload"]
    E -->|No, too long| G["False negative: slow recovery,\nusers wait unnecessarily"]
```

```mermaid
sequenceDiagram
    participant LockService as Lock service
    participant C1 as Client 1 (zombie)
    participant C2 as Client 2
    participant Storage
    C1->>LockService: Get lease
    LockService-->>C1: OK, token 33
    Note over C1: Long pause / crash
    LockService-->>LockService: Lease expires
    C2->>LockService: Get lease
    LockService-->>C2: OK, token 34
    C2->>Storage: Write (token 34)
    Storage-->>C2: OK
    C1->>Storage: Write (token 33, stale)
    Storage-->>C1: Rejected: old token
```

## Worked example — built directly in your vault

See [[Chapter 9 - Fencing Token Simulation]] for a small, runnable Python simulation reproducing the exact lock-corruption bug from Figure 9-4 (a paused "zombie" client overwriting another client's write) and showing how a monotonically increasing fencing token, checked by the storage layer, prevents it.

## Real-world implementation guide

When building or operating services that talk over a network:

1. **Never use wall-clock timestamps (`Date.now()` / `time.time()`) to order events across two machines.** Use a **monotonic clock** (`time.monotonic()`) for measuring durations on one machine, and logical clocks or database sequences for ordering across machines.
2. **Always pair distributed locks/leases with fencing tokens.** If your storage layer doesn't check a monotonically increasing token/version number, a GC pause on a lock holder can still corrupt data.
3. **Design retries with idempotency + exponential backoff + jitter.** Never retry immediately in a tight loop, or you will cause a retry storm when a dependency slows down.
4. **Test failure modes before production.** Use timeouts in local tests, or tools like Toxiproxy / Jepsen-style fault injection to see what happens when packets hang for 30 seconds.

## What the book doesn't tell you — community perspective (2026)

- **Deterministic simulation testing has become its own engineering discipline since the book's last major revision.** TigerBeetle's August 2026 post on ["Protocol-Aware Deterministic Simulation Testing"](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/) argues that black-box fault injection (Jepsen-style) and hypervisor-level determinism (Antithesis-style) both test a system from the outside in, and that foundational infrastructure additionally needs protocol-aware, inside-out simulation to catch bugs those outside-in approaches miss. This is a genuinely newer argument than the book's own framing of DST as one largely interchangeable option among several.
- **DST has reached a scale the book doesn't quantify.** Per the same community reporting, FoundationDB's team has historically run 5-10 million simulated hours per night, and TigerBeetle's largest DST cluster (1,000 CPU cores, running continuously) now churns through roughly 2,000 years of simulated runtime per day — a concrete sense of just how exhaustively "randomized" these test suites actually are in production practice, beyond the book's more general description.

## Deeper commentary — how this applies to your setup specifically

Any time you write code that calls another service and then acts on "did it succeed," this chapter's lesson applies directly: a caught exception, a timeout, or a non-200 response does not mean "the operation didn't happen," it means "I don't know whether it happened." If that operation isn't naturally idempotent (charging a card, sending an email, incrementing a counter), you are relying on an assumption this chapter explicitly warns against. The fencing-token pattern is also worth recognizing outside of lock services specifically — any place your system assigns "the current owner of X" (a leader, a lease, a distributed lock) and later lets that owner write somewhere, ask whether a stale, paused, or delayed owner could still get a write through, and whether there's a monotonic token the receiving side could check.

## In your own words (fill this in yourself)

Without looking above, explain in 2–4 sentences: why can't a distributed lock alone (even with a timeout/lease) prevent a paused client from corrupting a file, and how does a fencing token fix it?

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Audit any code path that assumes "no response within N seconds" means "the remote operation failed" — confirm whether a retry there is safe (idempotent) or could duplicate a side effect.
- [ ] For any leader-election or leasing mechanism in your systems, check whether writes against shared storage are fenced with a monotonically increasing token, or only trust the lease's wall-clock expiry.
- [ ] Before relying on timestamp-based conflict resolution (LWW) across nodes, confirm your actual observed clock skew, don't assume NTP keeps it negligible.
- [ ] If your system has hit a bug under real production load that "should have been impossible," consider whether fault injection or a deterministic simulation approach would have caught it before release.

## Questions / things to decide for your own vault

- Does any service you operate use wall-clock timestamps to decide which of two writes "wins"? What would an out-of-sync clock actually do to that logic?
- Have you ever tested what your own system does when a dependency responds slowly (not down, just slow) rather than cleanly failing?

## Glossary (chapter-specific, beginner-oriented)

- **Monotonic clock**, a stopwatch inside one computer that only ticks forward, never backward (unlike wall-clock time).
- **Quartz crystal drift**, physical imperfection in every computer's clock hardware causing it to run slightly fast or slow.
- **Lease**, a lock with an expiration time so a crashed node doesn't hold it forever.
- **Swapping / Thrashing**, when a computer runs out of RAM and starts painfully copying memory to/from disk, freezing processes.
- **Fault injection**, deliberately breaking networks or killing processes in tests to verify the system handles partial failure safely.

## Practice

- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this chapter: tagged `#flashcards/ddia/ch9` in [[Designing Data-Intensive Applications - Flashcards]]

## Video

- ["Call Me Maybe: Carly Rae Jepsen and the Perils of Network Partitions" — Kyle Kingsbury, RICON 2013 (YouTube)](https://www.youtube.com/watch?v=vFDjTd9G6Xo) — a foundational talk, by the creator of the Jepsen testing framework the book itself cites, on exactly the network-partition and fault-detection problems this chapter covers; confirmed as a real, correctly titled video before including it.

## Sources (external, beyond the book)

- ["Protocol-Aware Deterministic Simulation Testing" — TigerBeetle blog, August 2026](https://tigerbeetle.com/blog/2026-08-20-protocol-aware-dst/)

## Footnotes

[^3]: The anecdote about real network fault scenarios (netsplits, PDU failures, a truck hitting a datacenter's HVAC system) is attributed in the book's own references to: Coda Hale, as quoted in community discussion of distributed systems failure modes, cited by the book as reference [3] in Chapter 9.

## Claude's pick — what I'd flag as most important

- The single most transferable idea in this chapter is that a timeout is a statement about what *you* observed, never a statement about what actually happened on the other end — this reframes almost every "it should have retried safely" assumption engineers make about distributed calls.
- The fencing-token pattern deserves to be recognized as a general technique, not a lock-service-specific trick: any "current owner of X" abstraction in a distributed system has the same zombie risk, and the same fix.
- The chapter's closing point about determinism as a recurring, powerful idea (event sourcing, workflow engines, state-machine replication, and now DST) is worth carrying forward explicitly into how you read Chapters 10-13.

## Related

- Previous: [[Chapter 8 - Transactions]]
- Next: [[Chapter 10 - Consistency and Consensus]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Worked example: [[Chapter 9 - Fencing Token Simulation]]
- Practice: [[Chapter 9 - Exercises]], [[Chapter 9 - Quiz]], [[Chapter 9 - First-Principles Assignments]]
