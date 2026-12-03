---
title: "Chapter 8 — Introduction and Overview (Distributed Systems)"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 8
tags: [book-notes, distributed-systems, fault-tolerance, consensus]
status: done
---

# Chapter 8 — Introduction and Overview (Distributed Systems)

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Part II opening material + Chapter 8: "Introduction and Overview," pages 167–194. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every hard problem in distributed systems traces back to one fact: a remote process's silence is ambiguous — you cannot tell "slow," "crashed," "message lost," and "response lost" apart — and nearly every abstraction in this chapter (links, failure models, synchrony assumptions) exists to make that ambiguity tractable rather than to eliminate it, because it cannot be eliminated.

## Why this matters
Part I built a single node's storage engine; Part II — opening with this chapter — builds the vocabulary for everything a *cluster* of such nodes needs: reliable-enough communication links, a precise notion of what "failure" even means, and the timing assumptions (synchronous/asynchronous/partially synchronous) that determine what's even theoretically solvable. Chapters 9–14 (failure detection, leader election, replication, anti-entropy, distributed transactions, consensus) are all specific answers built on exactly the definitions this chapter establishes.

## Direct quotes from the source
> [!quote] On the opening thought experiment
> "As soon as two execution threads are allowed to access the variable, the exact outcome of the concurrent step execution is unpredictable, unless the steps are synchronized... Even before we can cross a single node boundary, we encounter the first problem in distributed systems: concurrency."

> [!quote] On ambiguous silence
> "We do not know whether the database hasn't responded because it's overloaded, unavailable, or slow, or because of some problems with the network on the way to it."

> [!quote] On FLP Impossibility's actual scope
> "FLP Impossibility does not mean we have to pack our things and go home, as reaching consensus is not possible. It only means that we cannot always reach consensus in an asynchronous system in bounded time."

## The chapter in full (so you never need to go back to the source)

### From concurrency to distribution
The chapter opens with a single-node thought experiment: two threads racing to read-modify-write a shared variable `x` (one adds 2, one multiplies by 2) can produce four different final values (2, 3, 4, or 6) depending on interleaving (Figure 8-1) — concurrency alone, with no network involved yet, already produces this nondeterminism. **Consistency models** exist precisely to constrain which of these interleavings/outcomes are considered valid. The chapter draws a careful **concurrent vs. parallel** distinction (concurrent: multiple in-progress sequences, only one executing at any instant — "two queues to one coffee machine"; parallel: simultaneous execution across multiple processors — "two queues to two coffee machines"), while noting that in practice "concurrency" is used loosely to cover both.

The key structural difference between concurrent and distributed systems: concurrent systems can share memory directly; distributed systems cannot — each participant has only **local state**, and all coordination happens via **message passing**. Attempting to retrofit shared state onto a distributed system (e.g., "just put a database in the middle") doesn't dissolve the problem — it relocates it: you still need a notion of **synchrony** (how long is "too long" to wait for a response?) and a **failure model** (what does "it didn't respond" actually mean — crashed? slow? partitioned?). **Fault tolerance** — the ability to keep operating correctly despite failures — starts from accepting that failures are inevitable, not preventable.

### Fallacies of distributed computing
Peter Deutsch's 1994 list names the assumptions that are tempting to make and dangerous to rely on: the network is reliable, latency is zero, bandwidth is infinite, the network is secure, topology doesn't change, there is one administrator, transport cost is zero, and the network is homogeneous. The book works through several in depth:

- **Reliability/latency/bandwidth.** Connections can drop after being established; messages can be sent but their acknowledgment lost; remote calls are never as fast as local ones (every hop traverses software layers and a physical medium, none of it instantaneous — the book even cites high-frequency trading firms spending millions to shave milliseconds off latency, while noting research suggests the actual arbitrage advantage from that speed is debatable). Bandwidth is finite too, and this matters more as message rate/size/participant count grows.
- **Processing isn't instantaneous either.** A remote reply requires real local computation first, and that computation might not even *start* immediately — it may sit in a pending queue behind earlier messages. A multi-node parallel operation is only as fast as its slowest participant. **Backpressure** (slowing producers down to match consumer processing rate) is named as an underappreciated, often-bolted-on-after-the-fact technique — simply growing queue capacity doesn't increase throughput, and can actively worsen latency, since sitting in a bigger queue doesn't process anything faster. Process-local queues earn their keep via **decoupling** (receipt and processing happen independently in time), **pipelining** (different stages handled by independent parts of the system, without blocking on full end-to-end completion), and **absorbing bursts** (hiding variable inter-arrival times from the processing component, at some latency cost — usually still preferable to failing and retrying).
- **Clocks and time.** Assuming remote clocks are synchronized is dangerous, especially combined with the zero-latency/instant-processing fallacies — time-series aggregation across sources with different clock drift needs explicit normalization, not blind trust in source timestamps. This doesn't mean clocks are useless (every synchronous system leans on local clocks for timeouts) — but ordering/synchronization specifically needs either specialized high-precision time sources or an entirely different mechanism (the book flags Spanner's TrueTime API, which returns a timestamp *plus* an uncertainty bound, revisited in Chapter 13). Even "the current time" is a moving target between two successive reads of it — and whether a clock source is monotonic (never runs backward) matters for correctness.
- **State consistency.** It's tempting to assume *some* layer of a system is "obviously" strongly consistent even in an otherwise eventually-consistent design — e.g., assuming schema/cluster-topology metadata is always in sync even while explicitly tolerating replica divergence on the data itself. The book cites a real historical Apache Cassandra bug: schema changes propagate to nodes at different times, and reading mid-propagation could hit one node that encoded results under the old schema and another that decoded under the new one — silent corruption from an unexamined consistency assumption, not a logic bug in the read path itself. A second named bug class: nodes with a diverged view of the cluster topology (ring) disagreeing about which node owns a key, causing misplaced writes or false-empty reads despite the data being present somewhere else in the cluster.
- **Local vs. remote execution.** An API that makes a remote call look exactly like a local one is convenient but can actively mislead — a local iterator's behavior is predictable even over an unfamiliar storage engine, but a *remote* iterator implicitly drags in consistency semantics, delivery guarantees, reconciliation, paging, and concurrent-access effects that a same-looking local call simply doesn't have. The sharpest, most immediate cost of hiding this is latency: a remote call is categorically more expensive (round-trip network transport, serialization/deserialization) than a local one, and interleaving blocking remote calls with local ones carelessly can degrade performance in ways that are hard to see from the API surface alone.
- **The need to handle failures, explicitly.** It's fine to start development assuming all nodes are healthy, but dangerous to keep assuming this in a long-running production system — nodes get taken down for maintenance, or crash from software bugs, OOM kills, runtime errors, or hardware issues. Since a non-responding remote server's exact cause (crash vs. network issue vs. genuine slowness) usually can't be determined directly, many distributed algorithms instead use **heartbeat protocols** and **failure detectors** (Chapter 9) to form a working hypothesis about aliveness/reachability rather than certainty.
- **Network partitions and partial failures.** A **network partition** is when two (or more) sets of participants can't exchange messages — Gilbert & Lynch's CAP-theorem retrospective distinguishes a simple two-party communication failure from a full *split* into isolated groups that each keep operating independently, which is the scenario that can actually produce conflicting results. Network failures can even be **asymmetric** (messages flow A→B but not B→A). Designing for **partial failure** (part of the system down, the rest still trying to function correctly) is explicitly harder than designing for total failure, since failures aren't uniformly visible from every vantage point in the system. The book's prescribed remedy is adversarial **testing**, not just careful design: naming tools like **Toxiproxy** (network-condition simulation — latency, bandwidth limits, timeouts), **Chaos Monkey** (randomly killing production services), **CharybdeFS** (filesystem/hardware error simulation), and **CrashMonkey** (filesystem-agnostic record-replay-and-test for data/metadata consistency) — the framing being that a large enough cluster will eventually hit *every* possible failure mode, so deliberately manufacturing those failures in testing is the only realistic way to find them first.
- **Cascading failures.** Failures aren't always isolable — an overloaded node increases load on the rest of the cluster, raising the probability of further failures, sometimes triggered by good intentions (peers "helpfully" streaming a large backlog of missed updates to a just-recovered node, overwhelming it right as it comes back up). Mitigations the book names: **circuit breakers** (borrowed directly from electrical engineering — detect a failing dependency, stop calling it, give it time to recover, fail gracefully in the meantime rather than compounding the problem); **backoff** (waiting longer between retries rather than hammering an already-struggling server); **jitter** (randomizing backoff timing across clients specifically to avoid many clients retrying in lockstep, which would just recreate a synchronized load spike); **checksumming/validation** (to stop corrupted data — from hardware faults, bit rot, or software bugs — from silently propagating through replication and overwriting good data elsewhere); and **coordination** (a central planner allocating load based on known resource/capacity data, rather than letting peers act fully independently and risk pile-ups/hotspots).

### Distributed systems abstractions: links
The chapter builds up communication-link guarantees from the weakest to the strongest, each addressing a specific gap in the previous one:

- **Fair-loss link** — the baseline, roughly UDP-like: a sent message is either not-yet-delivered, irrecoverably lost, or delivered — and critically, **the sender has no way to find out which**. Its three formal properties: *fair loss* (if both ends are healthy and the sender retransmits infinitely, the message is eventually delivered), *finite duplication* (a sent message isn't delivered infinitely many times), *no creation* (a link never fabricates a message that was never sent).
- **+ Acknowledgments** — the recipient explicitly confirms receipt (`ACK(n)`, keyed by a monotonically increasing sequence number, or any sufficiently collision-resistant unique identifier) over a bidirectional channel. This narrows the sender's uncertainty: once an ACK arrives, delivery is confirmed — but the ACK itself can also be lost, so absence of an ACK still doesn't distinguish "lost message" from "lost ACK" from "still in flight."
- **+ Retransmits → stubborn link** — the sender resends on a timeout `T` until some stopping condition, without even waiting for acknowledgment per se. Assuming the link isn't permanently partitioned and not every packet is lost forever, this guarantees a message is either not-yet-delivered or delivered — never *irrecoverably* lost — at the cost of likely **duplicate deliveries**. This only becomes safe to build on if the receiving operation is **idempotent** (repeatable with no additional effect beyond the first application — "shut down the server" is naturally idempotent; "charge this credit card" is very much not). Since most real operations aren't naturally idempotent, **deduplication** (tracking which sequence numbers have already been processed) is the practical substitute for universal idempotence.
- **Message order** — sequence numbers additionally let a recipient reconstruct FIFO order despite reordering/duplication in transit, by tracking two watermarks: `n_consecutive` (highest sequence number such that *everything* up to it has been seen, i.e., safely reorderable) and `n_processed` (highest sequence number fully processed — used for deduplication). Out-of-order arrivals get buffered until the gap is filled; anything at or below `n_consecutive` can be safely discarded as a known-duplicate.
- **Perfect link** — combining all of the above yields reliable delivery (every message sent by a correct process to a correct process is eventually delivered), no duplication, and no creation. This is conceptually TCP-like (though TCP's reliability guarantee is explicitly scoped to a single session/connection, not indefinitely) — TCP's actual implementation (selective ACKs, flow/congestion control, packet-level retransmission) goes well beyond this simplified model, but the simplified model captures the essential guarantee shape.
- **Exactly-once delivery, precisely.** The chapter is careful about terminology: real systems typically offer **at-least-once** (retry until acknowledged; "not received" by definition until then) or **at-most-once** (send once, no confirmation expected) delivery, not literal exactly-once delivery at the transport level — TCP itself can transmit a given packet more than once and relies on sequence-number-based deduplication to make that invisible above the transport layer, and even that guarantee only holds within one session. What's actually achievable and useful is **exactly-once processing**: duplicate *deliveries* are harmless as long as the processing layer deduplicates, so the application only ever *acts on* a given message once, even though the underlying link may have delivered it more than once. True exactly-once delivery would require **common knowledge** (everyone knows a fact, and everyone knows that everyone else knows it too) between nodes — which the chapter flags as theoretically impossible in general (tied directly to the Two Generals' Problem, next), even though relaxed, practically-useful approximations of it are what real systems actually rely on.

### The Two Generals' Problem
A classic thought experiment: two generals, armies on opposite sides of a city, can only win by attacking **simultaneously**, and can only communicate via messengers who might be captured (Figure 8-4). General A proposes a time; General B must acknowledge; but that acknowledgment's messenger might also be captured, so B can never be sure A received the ACK without an ACK of the ACK — which has exactly the same problem, recursively, forever. **No finite chain of confirmations ever eliminates the last messenger's uncertainty** — and critically, this holds with **no timing assumptions at all** (fully asynchronous communication): it's not a problem of messages being slow, it's a structural impossibility of ever being fully certain over an unreliable channel with no time bound.

### FLP Impossibility
Fischer, Lynch, and Paterson (1985) formalize a stronger, more general result: in a fully **asynchronous** system (no shared clock, no bound on relative process speeds, no way to distinguish "slow" from "crashed"), **no deterministic consensus protocol can guarantee agreement in bounded time**, even tolerating just a single unannounced crash failure. A correct consensus protocol must satisfy: **agreement** (every correct process decides the same value), **validity** (the decided value must actually have been proposed by some participant — not fabricated, and not trivially a fixed default), and **termination** (every correct process eventually *does* decide). FLP's crucial caveat, which the chapter is careful to state explicitly: this is **not** "consensus is impossible" — it's "consensus is not always achievable within a bounded time under pure asynchrony." Real systems work around this by introducing at least partial timing assumptions, which is exactly what the next section formalizes.

### System synchrony
Three named models, forming a spectrum:
- **Asynchronous** — no bound on relative process speeds or message delivery time; FLP's setting; no basis for timeouts, since a slow-but-alive process is indistinguishable from a crashed one.
- **Synchronous** — processes progress at comparable, bounded rates; message delivery has a bounded delay; equivalently describable via synchronized local clocks with a bounded drift between them. This licenses the use of **timeouts**, and in turn lets you build leader election, consensus, and failure detection on top of that assumption — with a real cost: if the timing assumption is ever *wrong* (e.g., a genuinely slow-but-alive node gets treated as failed), the system can misbehave in specific, nameable ways — the chapter cites Raft's possibility of transient dual-leader beliefs (resolved once the lagging process observes and accepts the other's higher term) and failure detectors occasionally misclassifying a live process as dead or vice versa.
- **Partially synchronous** — a realistic middle ground: the system behaves synchronously *most of the time*, with bounds on delivery/clock-drift/relative speed that hold only most of the time, not absolutely. Most practical distributed algorithms are actually designed and reasoned about under this model, since both pure extremes are unrealistic in different ways (pure asynchrony is too pessimistic to build anything useful on top of per FLP; pure synchrony promises guarantees real networks can't actually always deliver).

### Failure models
A **failure model** specifies precisely *how* a process is allowed to fail — necessary because different models support (and rule out) very different kinds of algorithms:

- **Crash faults.** The simplest and most commonly assumed model: a process stops executing and sending messages entirely, and (under the **crash-stop** abstraction) never resumes. This doesn't claim recovery is literally impossible — only that the algorithm's correctness doesn't depend on it; a process that *does* recover can rejoin a *future* round, but can't un-fail its participation in the round during which it crashed. (Giving a recovered process a brand-new identity does *not* make this equivalent to crash-recovery below — most algorithms reason in terms of a fixed, known process list and precise tolerable-failure counts.) **Crash-recovery** is the distinct model where a process *can* resume executing from where it left off after crashing, which requires the system to maintain durable state and a recovery protocol — and from an external observer's perspective, a crashed-then-recovered process is indistinguishable from one that was merely unreachable for a while, so crash-recovery can also be treated as a special case of the next model.
- **Omission faults.** A process skips steps, fails to send/receive specific messages, or its execution isn't visible to others — without necessarily crashing outright. This directly captures network partitions (modeled as omitted messages between specific process pairs/groups) and can also model a fully crashed process (as "omits every message, forever"). A slow process that eventually responds out of sync with everyone else looks, to the rest of the system, almost exactly like a forgetful/omitting one.
- **Arbitrary (Byzantine) faults.** The hardest class: a process keeps participating, but in ways that actively **contradict** the algorithm (e.g., proposing a consensus value nobody actually suggested). This can arise from ordinary bugs or version mismatches (comparatively easy to find), or — the harder case — from a process under adversarial control, deliberately misbehaving. Real-world domains that must assume this: aerospace (subsystem outputs are never trusted at face value; they're cross-validated against each other) and cryptocurrencies (no central authority, and participants can have direct financial incentive to forge results).

**Handling failures, generally.** The chapter's closing practical point: failures can be *masked* (not prevented) via redundancy — process groups where one member's failure goes unnoticed by the end user — at some performance cost (normal/fast-path execution assumes responsiveness; the fallback/error-correction path is slower by necessity). Most of the algorithms the rest of the book covers specifically assume the **crash-fault** model, deliberately choosing a tractable, well-understood failure model over Byzantine generality, in exchange for simpler, more practical, better-understood algorithms.

### Summary (the book's own)
This chapter is entirely vocabulary- and framework-building: it names the unreliability inherent to links, processes, and timing, and gives the terms (fair-loss/stubborn/perfect links, synchrony models, crash/omission/Byzantine failure models) the rest of Part II builds directly on top of.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Concurrent vs. parallel | Overlapping in time, one executing at a time / simultaneously executing on multiple processors |
| Fault tolerance | A system's ability to keep operating correctly despite failures |
| Fallacies of distributed computing | Deutsch's list of dangerous default assumptions (reliable network, zero latency, infinite bandwidth, etc.) |
| Backpressure | Slowing producers to match consumer processing rate, instead of unboundedly queueing |
| Network partition | A subset (or subsets) of participants unable to exchange messages |
| Partial failure | Part of the system down while the rest continues trying to function |
| Circuit breaker | Stops calling a failing dependency, allows graceful fallback and recovery time |
| Backoff / jitter | Waiting longer between retries / randomizing that wait to avoid synchronized retry storms |
| Fair-loss link | Weakest link: delivered, lost, or pending — sender can't tell which |
| Stubborn link | Sender retransmits until some stopping condition; guarantees eventual delivery, risks duplicates |
| Perfect link | Reliable delivery + no duplication + no creation (conceptually TCP-like) |
| Idempotent operation | Repeatable with no additional effect beyond the first application |
| Two Generals' Problem | Proof that certainty of agreement is unattainable over an unreliable, asynchronous channel |
| FLP Impossibility | No deterministic consensus protocol guarantees agreement in bounded time under pure asynchrony |
| Agreement / Validity / Termination | The three properties a correct consensus protocol must satisfy |
| Asynchronous / Synchronous / Partially synchronous | The three system-timing models, from no guarantees to mostly-bounded guarantees |
| Crash fault | Process stops executing and sending messages, permanently (crash-stop) or recoverably (crash-recovery) |
| Omission fault | Process skips/misses specific steps or messages without necessarily crashing fully |
| Arbitrary (Byzantine) fault | Process actively contradicts the algorithm, by bug or by adversarial intent |

## Explain it simply (the Feynman test)
Imagine texting a friend to plan a meetup, but texts sometimes vanish into thin air with no error message — not "delivered," not "failed," just silence. If you don't hear back, you genuinely cannot tell whether your friend never got the text, got it but hasn't replied yet, or replied and *their* reply vanished instead. That exact ambiguity — "I don't know which of several very different things happened" — is the single root problem distributed systems have to design around, because there's no way to peek at your friend's phone to find out directly.

The **Two Generals' Problem** is why "just send a confirmation" doesn't fully fix this: if your friend texts back "got it, see you at 6," you still don't know if *they* know that *you* got that confirmation — so if being 100% sure mattered (like two armies needing to attack at the *exact* same moment or both lose), you'd need them to confirm your confirmation, and then you'd need to confirm *that*, forever, since every new confirmation has the exact same "did it arrive?" problem as the first message.

A **fair-loss link** is a text message with no delivery receipt at all. **Adding acknowledgments** is a "seen" receipt. **Adding retransmits** is you resending the text repeatedly until you get a reply, accepting your friend might get five copies of the same text (hence needing them to recognize "oh, this is the same thing he already told me"). A **perfect link** is a message app with reliable delivery guarantees, as long as you both stay logged into the same session.

## First-principles breakdown

**Claim: "You cannot distinguish a slow process from a crashed one using message timing alone, and this is a structural fact, not an engineering limitation."**

1. **State it plainly.** No amount of clever timeout tuning can turn "I haven't heard back yet" into "I know for certain what happened to the other process," because the *information needed to tell the difference* (is it dead, or just late?) isn't actually present in "silence" — both possibilities produce the exact same observable signal.
2. **Ground truths.** A remote process's internal state is, by definition, not directly observable — the only evidence you ever get is the messages that do (or don't) arrive. A message's absence is consistent with every one of: the process crashed, the process is slow, the outbound link lost the message, the inbound link would lose the *reply*. These are genuinely indistinguishable from the receiver's side with finite, time-bounded observation.
3. **What's empirical vs. assumed.** This is a logical/informational fact (a proof-style result, directly underlying both the Two Generals' Problem and FLP Impossibility), not an empirically-observed tendency that better technology might someday overcome — no future advance in networking hardware changes the underlying information-theoretic gap, because the gap isn't about speed, it's about what information is even in principle available to the observer.
4. **Rebuild.** Since certainty is unavailable, every real system instead makes a **timing assumption** (a guess, essentially, about how slow "too slow" is) and accepts the resulting false-positive/false-negative tradeoff as a cost of doing business — a synchronous-model system gets to use timeouts and build richer abstractions (leader election, consensus) on top, in exchange for occasionally misclassifying a live-but-slow process as dead, or vice versa.
5. **Boundary condition.** This is exactly why the book is careful to distinguish FLP's actual claim ("not always solvable in bounded time under pure asynchrony") from a common misreading ("consensus is impossible") — the real takeaway is that *some* timing assumption is unavoidable if you want bounded-time guarantees at all, and the entire rest of Part II is about choosing which assumption to make and what you get (and give up) for it.

## Visual representation

![Possible interleavings of concurrent executions](../Database%20Internals/Images/Ch8-Figure-8-1-Concurrent-Interleavings.png)
*Figure 8-1 (book's original). Four possible outcomes (x=2,3,4,6) from two unsynchronized concurrent operations on a shared variable.*

![Fair-loss link](../Database%20Internals/Images/Ch8-Figure-8-2-Fair-Loss-Link.png)
*Figure 8-2 (book's original). The simplest, unreliable form of communication — the sender cannot tell delivered from lost.*

![Message with acknowledgment](../Database%20Internals/Images/Ch8-Figure-8-3-Message-Acknowledgment.png)
*Figure 8-3 (book's original). Adding an ACK narrows (but doesn't eliminate) the sender's uncertainty.*

```mermaid
flowchart TD
    A[Fair-loss link:\nsender can't tell\nlost from pending] --> B[+ Acknowledgments:\nACK confirms delivery,\nbut ACK can also be lost]
    B --> C[+ Retransmits = Stubborn link:\nguarantees eventual delivery,\nrisks duplicates]
    C --> D[+ Sequence numbers\n+ Deduplication = Perfect link:\nreliable, no duplication, no creation]
```

![Two Generals' Problem illustrated](../Database%20Internals/Images/Ch8-Figure-8-4-Two-Generals-Problem.png)
*Figure 8-4 (book's original). Each new acknowledgment needs its own acknowledgment, with no finite chain ever reaching certainty.*

```mermaid
flowchart LR
    A[Asynchronous:\nno timing bound,\nFLP applies,\nno reliable timeouts] --> B[Partially synchronous:\nbounds hold most of the time]
    B --> C[Synchronous:\nbounded delay + drift,\ntimeouts are reliable]
```

## Worked example — built directly in your vault
This chapter is definitional/conceptual, so no runnable artifact was built. Chapter 9 (Failure Detection) is where these definitions turn into concrete, implementable algorithms — a more natural place for a first distributed-systems runnable example, if the cumulative toy-engine idea is extended into Part II.

## Real-world implementation guide
1. Next time you design a retry mechanism, explicitly check whether the operation it retries is idempotent — if not, add deduplication (an idempotency key, a sequence number check) rather than assuming retries are harmless.
2. If you're debugging a "the other service didn't respond" incident, resist collapsing "slow," "crashed," "network partition," and "my request was lost" into one mental bucket — each has different fixes, and conflating them is a common root cause of mis-targeted fixes.
3. If your retry logic doesn't already include backoff and jitter, treat that as a concrete, fixable gap — the chapter's reasoning for why naive immediate retries amplify, not fix, overload is directly actionable.
4. If you maintain a system that assumes "the schema/topology/config is always consistent across nodes" while tolerating eventual consistency on the actual data, explicitly verify that assumption — the Cassandra schema-propagation bug this chapter cites is a real, historical instance of exactly this gap causing silent corruption.

Checklist for this week:
- [ ] Audit one retry loop in your own systems for idempotence and deduplication.
- [ ] Check whether your retry logic includes both backoff and jitter, not just backoff alone.
- [ ] Identify one place in your own architecture where you implicitly assume "this metadata is always consistent" and verify whether that's actually enforced.

## What the source doesn't tell you — community perspective (2025–2026)
- **Chaos Monkey, one of the book's four named chaos-engineering tools, is no longer actively developed, while Toxiproxy — also named in the chapter — remains the most widely adopted tool in its category as of 2025.** A 2025 arXiv study analyzing chaos-engineering tool usage across GitHub repositories found Toxiproxy appearing in 370 repositories with continued, substantial recent growth, despite its own last official release dating to January 2019 — suggesting durability of the underlying technique even without active new releases. Chaos Monkey itself (Netflix's original tool, limited to VM/instance termination) is now considered historically significant but effectively superseded; the modern chaos-engineering ecosystem has grown substantially around Kubernetes-native tools like **Litmus/LitmusChaos** (with a managed SaaS offering via Harness) and **Chaos Mesh** (a CNCF project), alongside commercial platforms like **Gremlin** and **Steadybit**. The chapter's prescriptive point (test for failures deliberately, don't just design and hope) remains exactly as valid; the specific toolchain it names has partly aged, partly persisted. [Chaos Engineering in the Wild: Findings from GitHub (2025)](https://arxiv.org/html/2505.13654v1), [Best Chaos Engineering Tools (2025 guide)](https://steadybit.com/blog/top-chaos-engineering-tools-worth-knowing-about-2025-guide/)

## Deeper commentary — how this applies to your setup specifically
Same open item as every chapter so far: once you share which distributed systems you actually operate or build, I can map this chapter's abstractions directly onto them — e.g., which failure model your retry/timeout logic implicitly assumes, and whether chaos-testing tooling (old-school or newer Kubernetes-native) would be a reasonable next step for your actual stack.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why a non-responding remote process's cause (crash/slow/network issue) cannot be determined from timing alone.
- [ ] Be able to state FLP Impossibility's actual claim precisely (not achievable in bounded time under pure asynchrony — not "consensus is impossible").
- [ ] Identify which failure model (crash, omission, Byzantine) your own systems' algorithms implicitly assume, and whether that assumption is ever actually violated in practice (e.g., by buggy nodes behaving unexpectedly).

## Questions / things to decide for your own vault
- Should subsequent Part II chapters (failure detection, leader election, etc.) continue referencing back to this chapter's link/synchrony/failure-model vocabulary explicitly, or treat it as assumed background going forward?
- Would a short, standalone "distributed systems vocabulary cheat sheet" (links, synchrony models, failure models, consensus properties) be useful as its own quick-reference artifact, parallel to the book-wide Cheat Sheet already being built?

## Practice
- Exercises: [[Chapter 8 - Exercises]] · Answers: [[Chapter 8 - Exercises - Answers]]
- Quiz: [[Chapter 8 - Quiz]] · Answers: [[Chapter 8 - Quiz - Answers]]
- First-principles assignments: [[Chapter 8 - First-Principles Assignments]] · Answers: [[Chapter 8 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch8` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Chaos Engineering in the Wild: Findings from GitHub (2025)](https://arxiv.org/html/2505.13654v1)
- [Best Chaos Engineering Tools (2025 guide)](https://steadybit.com/blog/top-chaos-engineering-tools-worth-knowing-about-2025-guide/)

## Footnotes
[^1]: Weikum, Gerhard, and Gottfried Vossen. 2001. *Transactional Information Systems*. Cited for the concurrent-vs-parallel distinction.
[^2]: Bartlett, Robert P. III, and Justin McCrary. 2016. "How Rigged Are Stock Markets?: Evidence From Microsecond Timestamps." Cited for the stale-quote arbitrage counterpoint to the Flash Boys latency story.
[^3]: Waldo, Jim, Geoff Wyant, Ann Wollrath, and Samuel C. Kendall. 1996. "A Note on Distributed Computing." Source of the local-vs-remote-execution-are-not-the-same argument.
[^4]: Vinoski, Steve. 2008. "Convenience Over Correctness." *IEEE Internet Computing* 12, no. 4 (August): 89-92. Cited for the risks of interleaving local and blocking remote calls.
[^5]: Gilbert, Seth, and Nancy Lynch. 2012. "Perspectives on the CAP Theorem." *Computer* 45, no. 2 (February): 30-36. Source of the network-partition-vs-two-party-failure distinction.
[^6]: Gray, Jim, and Catharine van Ingen. 2005. "Empirical Measurements of Disk Failure Rates and Error Rates." Cited for simulating bit rot during failure testing.
[^7]: Cachin, Christian, Rachid Guerraoui, and Luis Rodrigues. 2011. *Introduction to Reliable and Secure Distributed Programming* (2nd Ed.). The primary source for this chapter's link definitions (fair-loss, stubborn, perfect) and crash-fault discussion.
[^8]: Halpern, Joseph Y., and Yoram Moses. 1990. "Knowledge and common knowledge in a distributed environment." Source of the common-knowledge concept underlying exactly-once delivery's theoretical limits.
[^9]: Fischer, Michael J., Nancy A. Lynch, and Michael S. Paterson. 1985. "Impossibility of distributed consensus with one faulty process." *Journal of the ACM* 32, 2 (April): 374-382. The original FLP Impossibility paper.
[^10]: Arjomandi, Eshrat, Michael J. Fischer, and Nancy A. Lynch. 1983. "Efficiency of Synchronous Versus Asynchronous Distributed Systems." Cited for synchronous-vs-asynchronous algorithm efficiency.
[^11]: Dwork, Cynthia, Nancy Lynch, and Larry Stockmeyer. 1988. "Consensus in the presence of partial synchrony." Source of the partially synchronous model.
[^12]: Skeen, Dale, and M. Stonebraker. 1983. "A Formal Model of Crash Recovery in a Distributed System." Source of the crash-recovery failure model.
[^13]: Cristian, Flavin. 1991. "Understanding fault-tolerant distributed systems." Cited for masking failures via redundancy.
[^14]: Gilad, Yossi, Rotem Hemo, Silvio Micali, Georgios Vlachos, and Nickolai Zeldovich. 2017. "Algorand: Scaling Byzantine Agreements for Cryptocurrencies." Cited for the cryptocurrency application of Byzantine fault tolerance.

## Claude's pick — what I'd flag as most important
- The "ambiguous silence" framing (you cannot tell crashed/slow/lost-message/lost-reply apart) is the single most load-bearing idea in this chapter — nearly every later Part II chapter is, in some way, a specific engineering answer to this one unavoidable fact.
- FLP Impossibility's precise scope (not "impossible," but "not always bounded-time under pure asynchrony") is one of the most commonly garbled results in distributed systems folklore, and worth being able to state exactly right.
- The link hierarchy (fair-loss → +ACK → stubborn → perfect) is a clean, buildable mental model for reasoning about any unfamiliar transport or messaging layer you'll encounter later — it's effectively a checklist of "what guarantee am I actually relying on here."

## Related
- Previous: [[Part I Conclusion]]
- Next: [[Chapter 9 - Failure Detection]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
