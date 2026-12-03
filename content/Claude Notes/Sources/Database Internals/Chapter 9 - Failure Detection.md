---
title: "Chapter 9 — Failure Detection"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 9
tags: [book-notes, distributed-systems, failure-detection]
status: done
---

# Chapter 9 — Failure Detection

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 9: "Failure Detection," pages 195–203. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Failure detection is not a binary yes/no fact you can discover — it's a provably unavoidable tradeoff between accuracy and efficiency, and every algorithm in this chapter (pings, timeout-free heartbeats, outsourced heartbeats, phi-accrual, gossip, FUSE) is a different point chosen on that same accuracy/efficiency dial, not a way to escape the dial entirely.

## Why this matters
[[Chapter 8 - Introduction and Overview (Distributed Systems)|Chapter 8]] established that a non-responding process's silence is fundamentally ambiguous. This chapter is the first concrete answer to that ambiguity: a **failure detector**, the local subsystem nearly every later Part II algorithm (leader election, consensus, replication) depends on to decide which peers to even bother coordinating with.

## Direct quotes from the source
> [!quote] On the core impossibility
> "It is provably impossible to build a failure detector that is both accurate and efficient. At the same time, failure detectors are allowed to produce false-positives."

> [!quote] On why this isn't fatal to consensus
> "One of the significant findings in this area, proving the usefulness of failure detectors... shows that solving consensus is possible even with a failure detector that makes an infinite number of mistakes."

## The chapter in full (so you never need to go back to the source)

### The core problem and vocabulary
Detecting failure in a genuinely asynchronous system (Chapter 8's FLP setting) is fundamentally hard: a crashed process and a merely slow one produce identical silence. The chapter's terminology convention: **dead/failed/crashed** describes a process that has *actually* stopped; **unresponsive/faulty/suspected/slow** describes a process that *might* be dead, from an observer's limited point of view — the entire chapter lives in the gap between these two categories. Failures can occur at the **link level** (messages lost/delayed) or the **process level** (the process itself crashes or slows), and the two are frequently indistinguishable from outside.

This produces an unavoidable tradeoff: wrongly suspecting a live process (a **false positive**) versus delaying too long before suspecting a genuinely dead one (a **false negative**, giving excessive benefit of the doubt). A **failure detector** is the local subsystem that decides which peers to treat as failed, so algorithms can exclude them and keep making progress — explicitly balancing **liveness** (a required event *must eventually* occur — if a process fails, the detector must eventually detect it) against **safety** (an unintended event *must never* occur — if the detector marks a process dead, it actually has to be dead). Two more specific quality axes: **completeness** (every real failure is eventually noticed by every correct member) and **accuracy** (no live process is ever falsely accused). The chapter states a provable result directly: **no failure detector can be both perfectly accurate and maximally efficient (fast) at the same time** — false positives are an accepted, unavoidable cost, not an implementation bug. All algorithms in this chapter also assume **no Byzantine failures** — processes don't deliberately lie about their own or others' state.

### Heartbeats and pings
Two basic querying patterns: a **ping** (process A actively asks "are you alive?" and expects a timely reply) or a **heartbeat** (process B proactively, periodically announces "I'm still here" without being asked). Each process tracks peers' last-seen times and marks a nonresponsive peer as **suspected** past some threshold (Figure 9-1 shows normal, undelayed ping/ack traffic; Figure 9-2 shows the exact same mechanism misfiring — a delayed-but-genuine acknowledgment arriving *after* the next ping already went out, risking a false suspicion). Akka's **deadline failure detector** is the book's named concrete example: heartbeat-based, hard fixed-interval timeout. The core weakness of this simple approach: its precision is entirely a function of how carefully ping frequency and timeout are tuned, and it only reflects *one observer's* direct view — it has no way to incorporate what *other* processes see about the same suspected peer (addressed below by outsourced heartbeats and gossip).

### Timeout-free failure detection (Heartbeat algorithm, Aguilera et al.)
A genuinely different approach: detect failure **without timeouts at all**, operating correctly even under pure asynchrony. This assumes every pair of correct processes is connected by a **fair path** (a path made entirely of fair-loss links — Chapter 8's definition — guaranteeing eventual delivery if retried infinitely) and that every process knows about every other process in the network. Each process tracks a counter per known peer; heartbeat messages carry the **path already traveled**, and a receiving process increments counters for every process already named in that path, then forwards the (now-extended) message onward to any processes *not yet* in the path — propagation stops once a message has touched every known process. Because this is propagated transitively through intermediate processes rather than relying purely on a direct link, a process can correctly be marked alive even when the *direct* link to it is broken, as long as some indirect path still carries its heartbeat through. The real weakness: heartbeat *counters* only give a relative, comparative signal between processes — picking a reliable interpretation threshold for "this counter looks too low" is itself a tricky calibration problem, and getting it wrong still produces false suspicions, just via a different mechanism than timeouts.

### Outsourced heartbeats (SWIM)
SWIM (Scalable Weakly-consistent Infection-style Process Group Membership protocol) improves reliability by incorporating **other processes' view** of a suspected peer, rather than relying solely on one process's direct observation — and doesn't require full-network knowledge, only a subset of connected peers. Mechanism (Figure 9-3): P1 pings P2 directly; if P2 doesn't respond, P1 asks several **random other members** (P3, P4) to try reaching P2 themselves and relay back whatever they find. This captures both **direct** and **indirect** reachability — P2 might be unreachable from P1 specifically (a localized link problem) while still being perfectly healthy and reachable from P3/P4. Because these indirect probes can run in parallel, SWIM gathers corroborating (or contradicting) evidence quickly without needing to broadcast to the whole cluster, directly improving decision accuracy without full flooding-scale message cost.

### Phi-accrual failure detector
Rather than treating liveness as binary (up/down), a **phi-accrual (φ-accrual)** failure detector (Hayashibara et al.) outputs a **continuous suspicion level φ** — how confident the detector currently is that the process has failed, dynamically adapting to actual observed network conditions rather than a fixed static threshold. Mechanism: maintain a sliding window of recent heartbeat **arrival times**; from that sample, estimate a distribution (the book describes this as normally/Gaussian distributed) and use it to predict *when the next heartbeat should arrive*; compare the actual elapsed time since the last heartbeat against that prediction to compute φ — crossing a configured φ threshold marks the process as suspected. Architecturally, the book frames this as three subsystems: **monitoring** (collect liveness samples via pings/heartbeats/request-response), **interpretation** (decide suspected-or-not from those samples), and **action** (a callback fired once a process is marked suspected). Both Cassandra and Akka use phi-accrual detectors in production (Akka alongside its separate deadline detector).

### Gossip-style failure detection
Rather than relying on one process's (even if indirectly corroborated) view, **gossip-based detection** (van Renesse et al.) spreads liveness information cluster-wide via periodic random pairwise exchange. Each member keeps a table of every other member's heartbeat counter and the timestamp it last saw that counter change; periodically, each member increments its own counter and sends its whole table to one random neighbor, which merges the received table into its own (keeping whichever counter value is more recent per member). A member whose counter hasn't advanced in too long is considered failed. Figure 9-4 walks through three processes (P1, P2, P3): (a) all communicating normally; (b) P3 can no longer reach P1 directly, but P3's updates still propagate to P1 *through* P2; (c) P3 actually crashes, stops updating entirely, and is eventually detected as failed by everyone via the stalled counter. Because information is gossiped transitively, a direct link failure between two specific processes doesn't necessarily cause either of them to be falsely marked dead — the rest of the cluster's relayed view can route around it. The explicit cost: more total messages in the system than a pure direct-ping scheme, bounded to grow at most linearly with cluster size, in exchange for more reliable, harder-to-fool-by-a-single-bad-link detection.

### Reversing the problem: FUSE
FUSE (failure notification service, Dunagan et al.) inverts the usual framing: instead of trying to reliably propagate "X has failed" as positive information (expensive, and itself vulnerable to the exact delivery problems failure detection exists to work around), it uses the **absence of communication itself** as the propagation mechanism, converting any individual process failure into a **group-wide** failure signal. Processes are arranged in groups; each member periodically pings other members; if a member can't get a response from someone it's pinging (crash, partition, link failure — the cause doesn't matter), **that member itself stops responding to its own incoming pings** — deliberately propagating the appearance of failure outward rather than just recording it locally. Figure 9-5 walks through this cascade: (a) all four processes healthy; (b) P2 crashes and stops responding; (c) P4, unable to reach P2, itself stops responding to pings; (d) P1 and P3 both eventually notice P1... wait, re-reading: P1 and P3 notice that P4 (and transitively P2) are non-responsive, and the "failure" (really: non-responsiveness) has now propagated to the entire group. Every member is *guaranteed* to eventually learn about a group failure this way, including in the presence of arbitrary partition/disconnect patterns — the explicit tradeoff is that a failure affecting only a single link (not an actual process crash) can still cascade into being treated as a whole-group failure; the book frames this as sometimes a downside and sometimes actually a desirable safety margin, depending on the application's own tolerance for false positives.

### Summary (the book's own)
Failure detectors exist precisely because FLP Impossibility rules out a perfect, universal answer — they're the practical mechanism that lets consensus-style algorithms make progress anyway, by accepting a tunable accuracy/completeness tradeoff. The chapter's closing, important citation: Chandra & Toueg's result that **consensus is solvable even with a failure detector that makes infinitely many mistakes**, as long as it eventually stops suspecting at least one correct process forever — a surprisingly weak requirement that explains why "good enough, imperfect" failure detectors are sufficient building blocks for the stronger abstractions (leader election, consensus) built in later chapters. The algorithms surveyed span direct communication (pings/heartbeats), indirect/relayed communication (outsourced heartbeats, gossip), and quiescence-based propagation (FUSE) — each trading simplicity, accuracy, or precision differently.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Failure detector | Local subsystem deciding which peers to treat as failed/excluded |
| Liveness | A required event (e.g., detecting a real failure) must eventually occur |
| Safety | An unintended event (e.g., falsely marking a live process dead) must never occur |
| Completeness | Every real failure is eventually noticed by every correct process |
| Accuracy | No live process is ever falsely accused |
| Accuracy/efficiency tradeoff | Provably cannot maximize both simultaneously |
| Ping | Actively asking a peer "are you alive?" and awaiting a timely reply |
| Heartbeat | A peer proactively, periodically announcing its own aliveness |
| Timeout-free (Heartbeat algorithm) | Detects failure via propagated counters over fair paths, no timeouts, works under pure asynchrony |
| Outsourced heartbeats (SWIM) | Ask random peers to probe a suspected process indirectly before declaring it dead |
| Phi-accrual (φ-accrual) | Continuous suspicion score from a sliding window of heartbeat arrival times, vs. binary up/down |
| Gossip-style detection | Periodic random pairwise exchange of a shared liveness table across the whole cluster |
| FUSE | Converts individual failure into group-wide failure by propagating non-responsiveness itself |

## Explain it simply (the Feynman test)
Imagine a group chat where everyone is supposed to send a "still here 👍" message every minute. A **ping** is you directly messaging one specific person asking "you there?" and waiting for a reply. A **heartbeat** is everyone just posting "👍" on their own, without being asked.

A basic **timeout-based** detector is: "if I haven't heard from Alex in 2 minutes, I'll assume Alex is gone" — simple, but if Alex's message was just stuck in a slow connection and arrives 2 minutes and 5 seconds later, you've already wrongly written Alex off.

**Outsourced heartbeats (SWIM)** is: "I haven't heard from Alex — hey Sam, hey Jordan, can you two check if *you've* heard from Alex?" — maybe your own connection to Alex is just bad, while Alex is fine and chatting happily with everyone else.

A **phi-accrual** detector is more like: "Alex usually posts every 58-62 seconds; it's now been 90 seconds, which is unusual but not impossible for Alex specifically — I'm, say, 70% suspicious, not 100% sure" — a dial, not a switch, and the dial's calibration adjusts to each person's normal rhythm.

**Gossip-style detection** is the whole group periodically comparing notes pairwise ("here's everyone's last-seen time, as far as I know") so that even if your own connection to Alex is bad, you can learn from someone else in the group who *does* still hear from Alex.

**FUSE** is the strangest and cleverest: instead of trying to reliably announce "Alex is gone" (which itself could get lost!), the moment you can't reach Alex, *you* go quiet too — and whoever can't reach *you* goes quiet next, and so on, until the silence itself has rippled through the whole group as the "something's wrong" signal, which is much harder to lose in transit than any single explicit announcement would be.

## First-principles breakdown

**Claim: "No failure detector can be both perfectly accurate and maximally efficient, and this is a proof, not a limitation of current algorithms."**

1. **State it plainly.** Being faster to react to a real failure necessarily means reacting on thinner evidence, which necessarily increases the chance that "thin evidence" sometimes comes from a merely-slow (not actually dead) process — speed and certainty are in direct, structural tension, not just engineering tension.
2. **Ground truths.** As established in Chapter 8, a remote process's silence is intrinsically ambiguous between several distinct causes. Any detector that wants to react *quickly* to a real failure must therefore also react quickly to the same observable signal when it's caused by mere slowness — there is no threshold setting that is simultaneously "short enough to react fast to real failures" and "long enough to never misfire on slow-but-alive ones," because both scenarios produce identical evidence up to that threshold.
3. **What's empirical vs. assumed.** This tradeoff is a logical consequence of the ambiguity itself (same category of result as FLP Impossibility, not an empirical finding about current algorithms' quality) — no future engineering improvement removes it, because the information needed to perfectly distinguish the two cases simply isn't available within any finite waiting period.
4. **Rebuild.** Since perfect accuracy-and-efficiency is unavailable, every real detector design is really a choice of *where on the tradeoff curve* to sit, justified by the actual cost of each kind of mistake in context — a system where false positives are cheap (e.g., retrying a read against a different replica) can afford to be fast and occasionally wrong; a system where false positives are expensive (e.g., triggering a costly failover) should sit further toward cautious/slow.
5. **Boundary condition.** The chapter's own Chandra & Toueg citation is the sharp, almost counterintuitive punchline: you don't even need a *good* failure detector to build correct consensus on top of one — a detector that's wrong infinitely often is still sufficient, as long as it's eventually right about *at least one* correct process forever. This reframes the whole chapter's tradeoff: the bar isn't "build a highly accurate detector," it's "build a detector whose mistakes are bounded in a specific, structured way that the layer above (consensus) can tolerate" — which is a much more achievable target than perfection.

## Visual representation

![Pings, normal functioning](../Database%20Internals/Images/Ch9-Figure-9-1-Ping-Normal.png)
*Figure 9-1 (book's original). Normal ping/acknowledgment traffic with no delays.*

![Pings, delayed response](../Database%20Internals/Images/Ch9-Figure-9-2-Ping-Delayed.png)
*Figure 9-2 (book's original). A delayed (but genuine) acknowledgment risks a false suspicion.*

![Outsourced heartbeats](../Database%20Internals/Images/Ch9-Figure-9-3-Outsourced-Heartbeats.png)
*Figure 9-3 (book's original). SWIM: random peers probe a suspected process indirectly before it's declared down.*

```mermaid
flowchart TD
    A[P1 pings P2] --> B{P2 responds?}
    B -- Yes --> C[P2 is alive]
    B -- No --> D[P1 asks random peers P3, P4\nto probe P2 indirectly]
    D --> E{Any indirect probe\nreaches P2?}
    E -- Yes --> C
    E -- No --> F[P2 marked suspected/failed]
```

![Replicated heartbeat table](../Database%20Internals/Images/Ch9-Figure-9-4-Replicated-Heartbeat-Table.png)
*Figure 9-4 (book's original). Gossip-propagated heartbeat counters route around a single broken link (b), while a real crash (c) is still detected.*

![FUSE failure detection](../Database%20Internals/Images/Ch9-Figure-9-5-FUSE-Failure-Detection.png)
*Figure 9-5 (book's original). Non-responsiveness itself propagates outward until the whole group reflects the failure.*

```mermaid
sequenceDiagram
    participant P1
    participant P2
    participant P3
    participant P4
    Note over P2: P2 crashes
    P4->>P2: ping
    P2--xP4: no response
    Note over P4: P4 stops responding to pings
    P1->>P4: ping
    P4--xP1: no response
    P3->>P4: ping
    P4--xP3: no response
    Note over P1,P3: Failure has propagated to the whole group
```

## Worked example — built directly in your vault
This chapter's phi-accrual arithmetic (maintaining a sliding window, estimating a distribution, computing φ) is a concrete, self-contained candidate for a runnable artifact, independent of the storage-engine track — flagged alongside the open cumulative-toy-engine question from Part I, now extended to "does Part II also want a toy distributed-systems component?"

## Real-world implementation guide
1. If you operate Cassandra or an Akka-based system, both already ship a phi-accrual detector — check your configured threshold (`phi_convict_threshold` in Cassandra, the akka failure-detector config) against your actual network's observed jitter, rather than leaving it at a default tuned for a different environment.
2. If you're building custom health-checking between services, consider whether a single-observer ping/timeout is actually sufficient, or whether an outsourced/SWIM-style corroboration step would meaningfully reduce false positives for your specific topology.
3. If your system currently treats "can't reach node X" as an immediate hard failure, check whether a continuous suspicion score (phi-accrual-style) instead of a binary cutoff would reduce unnecessary failovers during transient network blips.
4. If you're designing a system where a single bad link should not be allowed to cause a false failover, prefer gossip-style or outsourced detection over plain direct pinging — both specifically route around single-link failures by using the cluster's collective view.

Checklist for this week:
- [ ] Check which failure-detection mechanism (if any) your production systems actually use, by name, not by assumption.
- [ ] If using a phi-accrual detector, check its configured threshold against observed network jitter in your own environment.
- [ ] Identify one place in your own systems where a single-link failure could currently cause an entire node to be falsely marked dead, and consider whether outsourced/gossip-style corroboration would help.

## What the source doesn't tell you — community perspective (2025–2026)
- **Cassandra's phi-accrual implementation diverges from the book's own description in a specific, verifiable, and still-relevant way: it models heartbeat arrival times with an exponential distribution rather than the Gaussian (normal) distribution the chapter describes, because that was empirically found to fit real gossip traffic better.** Cassandra's default conviction threshold is φ=8, with a sliding window of roughly 1,000 samples; Akka Cluster, by contrast, defaults to the more conservative φ=10, with a 1-second heartbeat interval and a 3-second "acceptable heartbeat pause" specifically to avoid false positives during JVM garbage-collection pauses — a very concrete, practical tuning decision directly addressing this chapter's accuracy/efficiency tradeoff. [Failure Detection in Distributed Systems: Heartbeats, Timeouts and the Phi Accrual Detector](https://rahulsuryawanshi.com/distributed-systems/fault-tolerance-high-availability/failure-detection/), [Phi Accrual Failure Detector (Akka docs)](https://doc.akka.io/libraries/akka-core/current/typed/failure-detector.html)
- **SWIM, the book's "outsourced heartbeats" example, remains a standard, actively-used reference design in 2025–2026 — with a widely-adopted refinement (Lifeguard, 2017) layered on top in production systems.** HashiCorp's `memberlist` library (the gossip/SWIM-based membership layer underlying Consul, Serf, and Nomad) combines SWIM with Lifeguard's local health-awareness improvements, which adapt timeout and suspicion behavior based on a node's own recent observed reliability — a direct, practical extension of exactly the accuracy-tuning problem this chapter raises. A 2026 arXiv paper on datacenter-scale failure detection notes that even phi-accrual-style continuous suspicion scoring remains fundamentally timeout-based under the hood, and can still produce ambiguous signals at extreme scale (the paper's context: coordinating failure detection across datacenters with millions of GPUs) — a scale and context the book's 2019 treatment doesn't anticipate. [System Design, Plainly — Gossip Protocols](https://dev.to/danielsamfdo/system-design-plainly-season-2-part-7-gossip-protocols-4mnj), [The Ghost in the Datacenter (arXiv, 2026)](https://arxiv.org/pdf/2603.03736v1)

## Deeper commentary — how this applies to your setup specifically
Same open item as prior chapters. A concrete, checkable question this chapter raises directly: if you run Cassandra or Akka, do you know your actual configured phi-accrual threshold, and has it ever been tuned away from the default based on your own network's observed behavior? That's a specific, answerable follow-up once you share your stack.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why no failure detector can be both perfectly accurate and maximally efficient, tracing the argument back to the silence-is-ambiguous problem from Chapter 8.
- [ ] Be able to distinguish direct (ping/heartbeat), indirect/corroborated (SWIM, gossip), and quiescence-based (FUSE) failure-detection strategies, and name one tradeoff each makes.
- [ ] Check one real system you operate for its actual failure-detection mechanism and threshold configuration.

## Questions / things to decide for your own vault
- Should a toy failure-detector implementation (e.g., a basic phi-accrual calculator) be added as a runnable artifact, extending the "cumulative toy engine" question into Part II?
- Given this chapter builds directly on Chapter 8's link/synchrony vocabulary, would a short cross-reference table (which Chapter 8 concept each Chapter 9 algorithm specifically relies on) be a useful addition to the eventual MOC?

## Practice
- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch9` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Failure Detection in Distributed Systems: Heartbeats, Timeouts and the Phi Accrual Detector](https://rahulsuryawanshi.com/distributed-systems/fault-tolerance-high-availability/failure-detection/)
- [Phi Accrual Failure Detector (Akka docs)](https://doc.akka.io/libraries/akka-core/current/typed/failure-detector.html)
- [System Design, Plainly — Gossip Protocols](https://dev.to/danielsamfdo/system-design-plainly-season-2-part-7-gossip-protocols-4mnj)
- [The Ghost in the Datacenter (arXiv, 2026)](https://arxiv.org/pdf/2603.03736v1)

## Footnotes
[^1]: Lamport, Leslie. 1977. "Proving the Correctness of Multiprocess Programs." Cited for the liveness/safety property definitions.
[^2]: Raynal, M., and F. Tronel. 1999. "Group membership failure detection: a simple protocol and its probabilistic analysis." Also cited for liveness/safety.
[^3]: Freiling, Felix C., Rachid Guerraoui, and Petr Kuznetsov. 2011. "The failure detector abstraction." *ACM Computing Surveys* 43, no. 2 (January), Article 9. Also cited for liveness/safety, and a recommended further-reading source.
[^4]: Chandra, Tushar Deepak, and Sam Toueg. 1996. "Unreliable failure detectors for reliable distributed systems." *Journal of the ACM* 43, no. 2 (March): 225-267. Source of the accuracy/efficiency impossibility result and the "consensus solvable even with infinitely many mistakes" finding.
[^5]: Aguilera, Marcos K., Wei Chen, and Sam Toueg. 1997. "Heartbeat: a Timeout-Free Failure Detector for Quiescent Reliable Communication." The original timeout-free Heartbeat algorithm paper.
[^6]: Hayashibara, N., X. Defago, R. Yared, and T. Katayama. 2004. "The Φ Accrual Failure Detector." *IEEE SRDS*, 66-78. The original phi-accrual paper.
[^7]: Gupta, Indranil, Tushar D. Chandra, and Germán S. Goldszmidt. 2001. "On scalable and efficient distributed failure detectors." Cited as the SWIM-adjacent outsourced-heartbeats source.
[^8]: van Renesse, Robbert, Yaron Minsky, and Mark Hayden. 1998. "A Gossip-Style Failure Detection Service." *Middleware '98*. The original gossip-style failure detection paper.
[^9]: Dunagan, John, Nicholas J. A. Harvey, Michael B. Jones, Dejan Kostić, Marvin Theimer, and Alec Wolman. 2004. "FUSE: lightweight guaranteed distributed failure notification." The original FUSE paper.

## Claude's pick — what I'd flag as most important
- The accuracy/efficiency impossibility result is the single most important idea in this chapter — every algorithm surveyed is a specific, justifiable choice of where to sit on that tradeoff, not a way around it.
- Chandra & Toueg's "consensus works even with an infinitely-mistaken failure detector" result is the single most counterintuitive and most practically reassuring fact here — it reframes "build a good failure detector" as a much more achievable bar than it first sounds.
- FUSE's "propagate failure via absence of communication" design is a genuinely clever, non-obvious inversion worth remembering on its own — it sidesteps the exact reliability problem that trying to propagate positive "X failed" messages would otherwise reintroduce.

## Related
- Previous: [[Chapter 8 - Introduction and Overview (Distributed Systems)]]
- Next: [[Chapter 10 - Leader Election]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
