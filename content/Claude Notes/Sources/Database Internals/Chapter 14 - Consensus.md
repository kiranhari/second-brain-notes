---
title: "Chapter 14 — Consensus"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 14
tags: [book-notes, distributed-systems, consensus, paxos, raft, byzantine-fault-tolerance]
status: done
---

# Chapter 14 — Consensus

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 14: "Consensus," pages 279–311. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every consensus algorithm in this chapter — ZAB, Paxos and its many variants, Raft, PBFT — is solving the exact same three-property problem (agreement, validity, termination) under progressively different assumptions about failure type and timing, and the entire chapter's apparent complexity is really just a tour of which assumption each algorithm relaxes to buy back performance, understandability, or Byzantine tolerance.

## Why this matters
This is the book's culmination: [[Chapter 9 - Failure Detection|Chapter 9]]'s imperfect failure detectors, [[Chapter 10 - Leader Election|Chapter 10]]'s split-brain-prone elections, and [[Chapter 13 - Distributed Transactions|Chapter 13]]'s narrower atomic commitment all get superseded here by the general-purpose tool each of them was implicitly leaning on. Both Calvin and Spanner from Chapter 13 use Paxos under the hood — this chapter is where that black box finally gets opened.

## Direct quotes from the source
> [!quote] On what makes consensus different from the FLP-impossible ideal
> "Consensus algorithms assume an asynchronous model and guarantee safety, while an external failure detector can provide information about other processes, guaranteeing liveness."

> [!quote] On validity's purpose
> "Validity is essential, because without it consensus can be trivial. ... If processes use some predetermined, arbitrary default value as a decision output regardless of the proposed values, they will reach unanimity, but the output of such an algorithm will not be valid."

> [!quote] On the chapter's closing framing
> "Consensus algorithms are more involved than atomic commit ones, but have much better fault-tolerance properties, and decouple decisions from their initiators and allow participants to decide on a value rather than on whether or not to accept the value."

## The chapter in full (so you never need to go back to the source)

### Consensus: the three properties
Consensus lets multiple processes agree on a value despite some of them crashing, with three required properties: **agreement** (every correct process decides the same value — unanimity, same as everyday usage of the word), **validity** (the decided value was actually proposed by *some* participant — without this, trivially always deciding a fixed default value would satisfy agreement vacuously and uselessly), and **termination** (every correct process eventually decides — without this, the algorithm could wait forever on a crashed process with no resolution). FLP Impossibility (Chapter 8) still looms: pure asynchrony can't guarantee bounded-time consensus — real consensus algorithms square this by assuming asynchrony for *safety* (agreement/validity always hold, no matter what) while leaning on an **external failure detector** for *liveness* (actually making progress), accepting that an imperfect detector sometimes means waiting longer or restarting unnecessarily when it misfires.

### Broadcast primitives
**Best-effort broadcast** — the sender alone is responsible for delivery; if it crashes mid-broadcast, the system silently ends up inconsistent (some nodes got the message, some didn't), with no fallback. **Reliable broadcast** fixes this with a flooding fallback: every receiving process also forwards the message to everyone else it knows, so even a mid-broadcast sender crash doesn't stop delivery — at the direct cost of O(N²) messages (Figure 14-1). Reliable broadcast alone doesn't guarantee **order**, though — messages still arrive at unpredictable times relative to each other. **Atomic broadcast** (total order multicast) adds that: every non-failed process delivers the *same set* of messages in the *same order* — formally, **atomicity** (all-or-nothing delivery per message) plus **order** (consistent sequencing across all receivers).

**Virtual synchrony** generalizes atomic broadcast to **dynamic** group membership (atomic broadcast itself assumes a static group): processes organize into groups, with the specific *order* undefined by the model itself (implementations can optimize as long as the order stays consistent across members) — the key distinction is between **receipt** (one member gets the message) and **delivery** (every current group member has it), with messages only ever delivered within the same group "view" they originated in — view changes act as a hard barrier no straggling broadcast can cross. Despite being technically sound, virtual synchrony never achieved broad commercial adoption.

### ZAB (Zookeeper Atomic Broadcast)
ZooKeeper's concrete atomic broadcast implementation, with two roles: **leader** (drives the protocol, establishes order, broadcasts to followers — a temporary role) and **follower**. Leader uniqueness is enforced via monotonically numbered **epochs** (at most one leader per epoch). Once a prospective leader emerges (via any election algorithm — correctness doesn't depend on picking the "right" one, only on later protocol steps), it runs three phases: **Discovery** (learn the highest epoch any follower has seen, propose a strictly higher one — after this, no process accepts proposals for the old epoch); **Synchronization** (bring lagging followers up to date with the established leader's history, delivering any already-committed proposals from *prior* epochs before any new-epoch proposal is delivered — this is specifically how ZAB recovers from a previous leader's failure); **Broadcast** (the leader takes client requests, orders them, and runs something close to 2PC-without-aborts: propose → collect quorum acks → commit — a client can't vote against a *valid* leader's proposal, but proposals from a leader of a stale epoch are never acknowledged) (Figure 14-2). Both leader and followers use heartbeats for mutual liveness checking; losing the follower quorum makes the leader step down and restart election. ZAB's broadcast phase needs only **two message rounds**, and recovery is efficient since the synchronization phase just needs the single most up-to-date follower as the copy source.

### Paxos
**Paxos** (Lamport, 1998/2001) has three roles — **proposer** (receives client values, drives proposals, collects votes), **acceptor** (votes accept/reject; needs only a quorum, not all acceptors, for liveness), **learner** (records the agreed outcome) — frequently colocated in one process. Every proposal is `(value, proposal number)`, the number monotonically increasing and tie-broken (often `(id, timestamp)` pairs) to establish a total order. Two phases:
1. **Voting/propose** — proposer sends `Prepare(n)` to a majority of acceptors. An acceptor promises never to accept a *lower*-numbered proposal than any it's already promised, responds with the highest-numbered proposal it has *already accepted* (if any), and may legally respond to multiple prepare requests as long as each is higher-numbered than the last.
2. **Replication** — once the proposer has a majority of promises, it sends `Accept!(n, v)` — where `v` is either the *already-accepted* value from the highest-numbered response it received, or its own value if no acceptor had accepted anything yet. This forced reuse of an already-accepted value is the mechanism that guarantees **safety**: once *any* value is accepted by even one acceptor, every future round is constrained to converge on that same value (Figure 14-3).

**Quorums.** A quorum is the minimum number of votes needed to proceed — typically a majority — chosen so any two quorums necessarily overlap by at least one node, which is exactly the mechanism guaranteeing a later round can always learn about an earlier round's accepted value. Paxos guarantees **safety unconditionally**, regardless of how many processes fail; **liveness** specifically requires 2f+1 total processes to tolerate f failures (leaving f+1 able to form a quorum). An important operational nuance: you only need to *wait* for quorum-sized responses — you can still send proposals/accepts to every node, just not block on hearing back from all of them (some systems issue redundant speculative requests specifically to hit the quorum count faster despite individual node slowness).

**Failure scenarios.** If a proposer fails after only one acceptor accepted its value, a later, higher-numbered proposer can pick up and commit that same old value (Figure 14-4) — or, if it happens not to overlap with that one acceptor, commit its own new value instead (Figure 14-5) — both are safe, since Paxos's guarantee is about *agreement*, not about preserving any specific proposer's intent. If the one accepting acceptor *also* fails before informing anyone, any future proposer that *does* eventually overlap with it will see its old accepted value and correctly defer to it (Figure 14-6). **Dueling proposers** (two proposers repeatedly leapfrogging each other with higher proposal numbers, neither reaching a majority) is a genuine liveness risk, typically resolved with randomized backoff.

### Multi-Paxos
Plain ("single-decree") Paxos needs a full propose+accept round *per value* — wasteful if you want to replicate a whole sequence of values (a log). **Multi-Paxos** introduces a genuine **leader**: a distinguished proposer that, once established, can skip the propose phase entirely for subsequent values and go straight to replication. Reads still need care: a *stale* leader (one superseded by a newer election the client doesn't know about) could serve outdated data, breaking linearizability — some implementations use **leases** (the leader periodically reaffirms aliveness; participants promise not to accept other proposals during the lease window) to let reads skip a full quorum round safely. Crucially, **leases are a performance optimization, not a safety mechanism** — their correctness depends on *bounded clock drift* between participants; if clocks drift enough that one side believes the lease still valid while another believes it expired, linearizability can actually break. Multi-Paxos models state as a durable, append-only **replicated log**: once log contents are applied to the underlying structure and snapshotted, the log can be safely truncated (snapshot and truncation must be updated atomically together). A useful mental model: single-decree Paxos is a write-once register; Multi-Paxos is an append-only sequence of such registers.

### Fast Paxos
Shaves one round-trip by letting proposers contact acceptors **directly** rather than through an established leader — at the cost of needing a *bigger* quorum (2f+1 out of 3f+1 total acceptors, vs. classic Paxos's f+1 out of 2f+1). A **fast round** lets acceptors accept values from any proposer (`Any` message) rather than only from a designated coordinator — but this introduces a real risk of **collisions**: different acceptors independently accepting conflicting values from different concurrent proposers (Figure 14-7), requiring the coordinator to detect the collision and restart a recovery round. Net effect, per the cited research: despite fewer *steps*, Fast Paxos's larger quorum/message footprint can actually produce *higher* latency than classic Paxos under high request rates with frequent collisions.

### EPaxos (Egalitarian Paxos)
Targets Multi-Paxos's single-leader bottleneck/single-point-of-failure directly, by establishing order through **dependencies** rather than a fixed leader and proposal-number sequencing (a first real implementation of the earlier, more general **Generalized Paxos** idea: letting non-conflicting commands commit independently without full ordering). Every proposal declares its **dependencies** (potentially-conflicting commands, not necessarily yet committed) and a **sequence number** (higher than any known dependency's, to break cycles). A leader for a given proposal sends `Pre-Accept` to a **fast quorum** (⌈3f/4⌉ replicas); if the fast quorum's dependency views all agree, it commits immediately (**fast path**); if they disagree (conflicting commands detected), the leader merges the combined dependency list, bumps the sequence number, and gets a smaller quorum (⌊f/2⌋+1) to re-confirm before committing (**slow path**) (Figure 14-8). Execution order is derived by building a dependency graph and executing in reverse-dependency order — since only genuinely *interfering* commands need to depend on each other, this is relatively rare in most real workloads, meaning most commands take the fast path with low overhead.

### Flexible Paxos
A structural insight: Paxos's safety only actually requires the propose-phase quorum (Q1) and the accept-phase quorum (Q2) to **overlap** (Q1 + Q2 > N) — they don't both need to independently be *majorities*. This directly generalizes the tunable-consistency R+W>N logic from Chapter 11 to consensus itself. Practically: since the accept phase (phase 2) happens far more often than leader election (phase 1), you can shrink Q2 (fewer nodes needed per replication round — faster, more available steady-state operation) as long as Q1 grows correspondingly to compensate (Q1 = N − Q2 + 1) — e.g., 5 acceptors, require 4 for election but only 2 for replication. This trades reduced availability during (rare) leader elections for improved latency/availability during (common) steady-state replication. **Vertical Paxos** is a related variant distinguishing read and write quorums (which must still intersect), using a smaller read quorum for lower-numbered proposals and a larger write quorum for the leader's own current proposal.

### A generalized solution to consensus
A newer (2019, flagged as not yet seen in practical implementations) reframing: model the whole system as **write-once registers** (unwritten / containing a value / containing nil), grouped into **register sets** across servers, each with quorums that can be in states `Any` (undecided, could still decide anything), `Maybe v` (undecided, but constrained to v if it ever decides), `None` (can never decide), or `Decided v` (settled). Clients can only output a value they actually read from a full quorum in the same register set; writing rules constrain clients to never write a value they didn't receive as input or read from a register, never let two quorums in the same register diverge, and never override an earlier register set's already-settled decision. A two-phase client protocol (P1: check if the register is unwritten, collect prior values, pick a value; P2: broadcast the chosen value, confirm with a majority) reconstructs exactly Paxos's safety guarantees (Figure 14-9), but reasoned about purely in terms of immutable state and message passing rather than role interactions — the book presents this as a genuinely simpler *lens* on the same guarantees, not a new algorithm to adopt yet.

### Raft
Designed explicitly to be **more understandable** than Paxos (Ongaro & Ousterhout, 2014), with a reference implementation (LogCabin) released specifically to resolve ambiguity. Raft makes **leadership a first-class concept**: three roles — **candidate** (temporary, attempting election), **leader** (coordinates the replicated log for the duration of a **term** — a monotonically numbered epoch), **follower** (passive; persists entries, responds to leader/candidate requests — the role every node starts in, analogous to Paxos's acceptor+learner combined). Terms substitute for clock synchronization: any message carrying an out-of-date term causes its holder to update to the newer one; multiple terms can be "in flight" simultaneously, with the higher always winning on conflict.

**Leader election.** A follower that stops hearing from the leader (election timeout) becomes a candidate, sends `RequestVote` (including its last known term and log entry) to all peers, and needs a majority to win; each node votes for at most one candidate per term; a **split vote** (no candidate reaches majority) triggers a fresh election — mitigated via **randomized election timeouts**, letting one candidate naturally start (and win) its next round before others, with no extra coordination needed. A candidate loses the vote if the voter's own log is more up-to-date (higher term, or same term + longer log) — this guarantees **only up-to-date candidates can become leader**, which in turn guarantees log entries only ever flow leader→follower, never the reverse.

**Log replication.** The leader appends a client command to its own log, then sends `AppendEntries` (with the immediately preceding entry's term+index, for consistency checking) to all followers in parallel; once a majority acknowledge persistence, the entry is **committed** — which also implicitly commits every entry before it in the log (Figure 14-11 walks a concrete commit: append → replicate to majority → commit locally → replicate the commit decision). Each entry is uniquely identified by (term, index); matching (term, index) pairs on different replicas provably imply identical entries and identical history before them — this is the mechanism that keeps replicated logs provably consistent (Figure 14-12).

**Failure handling.** Heartbeats (empty `AppendEntries`) maintain the leader's term and liveness signal; sequence IDs let followers deduplicate retried messages harmlessly; Raft **never exposes an uncommitted entry as committed**, though the reverse (seeing an already-committed entry as still "in progress," due to network lag) is harmless and self-corrects via client retry. On a new leader's election, it reconciles divergent follower logs by finding the highest entry both sides agree on, instructing followers to discard anything appended after that point, then overwriting with its own (committed) history — its own log is itself never rewritten or reordered, only ever appended to. Formal guarantees: exactly one leader per term; append-only leader logs; committed entries are permanent (guaranteed to survive into every subsequent leader's log); globally unique (term, index) identifiers. Raft's real-world footprint: CockroachDB, etcd, Consul (the book's named examples).

### Byzantine consensus (PBFT)
Every algorithm above assumes **non-Byzantine** (honest, crash-only) failures. **Practical Byzantine Fault Tolerance (PBFT)** instead tolerates nodes that actively lie or behave adversarially (whether from malice, bugs, misconfiguration, or corruption) — at a real structural cost: most Byzantine algorithms need O(N²) messages per step, since nodes can't trust *anyone* (leader included) without cross-validating against each other directly. PBFT needs **n ≥ 3f+1** total nodes to tolerate f Byzantine failures (vs. plain crash-tolerance's 2f+1) — the extra margin specifically accounts for up to f nodes being *actively* faulty *plus* up to f more being merely unresponsive-but-honest (network issues, maintenance), while still needing a majority of genuinely correct responses to outvote the faulty ones.

Nodes are organized into **views**, each with one **primary** (`index = view mod N`) and the rest as **backups**; a view changes when the primary is suspected failed. Three phases per request: **Pre-prepare** (primary broadcasts the request plus a signed digest — a collision-resistant hash — letting backups verify integrity without re-transmitting the full payload every step); **Prepare** (a backup broadcasts its own acceptance to all replicas, and only proceeds once it's collected **2f matching** Prepare messages — same view, ID, digest — from distinct backups); **Commit** (broadcasts Commit, proceeds once **2f+1 matching** Commit messages are collected) (Figure 14-13). A client only trusts the result once it's seen **f+1 matching responses** — guaranteeing at least one of them came from a genuinely correct (non-faulty) node. **View changes** happen when enough replicas suspect the primary has failed (2f matching view-change votes trigger the new view). An optimization lets clients accept faster, **tentative** responses (2f+1 matching, collected earlier in the pipeline) when available, falling back to the slower f+1 nontentative-response path otherwise. **Read-only** operations can complete in a single round-trip, needing only 2f+1 matching tentative-state responses. For recovery, periodic **checkpointing** (every N requests) lets replicas durably discard old pre-prepare/prepare/commit/checkpoint history once 2f+1 replicas have confirmed matching state digests — bounding replay cost while still letting a verifiably-correct recovering node catch up without blindly trusting whatever state it's handed (a real attack vector otherwise).

### Summary (the book's own)
Paxos variants each relax a different property for a specific gain: **Multi-Paxos** (reuse an established leader across many values), **Fast Paxos** (skip the leader for a round-trip, at a bigger-quorum and collision-risk cost), **EPaxos** (dependency-based ordering instead of a fixed leader, avoiding its bottleneck/SPOF), **Flexible Paxos** (quorum intersection only between phase 1 and phase 2, not universal majorities). **Raft** re-derives the same safety guarantees with leadership as an explicit, first-class concept, deliberately prioritizing understandability. **PBFT** extends consensus to adversarial, Byzantine environments, at real additional message/round cost, reserved for genuinely adversarial deployment contexts (no single trusted operator) rather than used by default.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Agreement / Validity / Termination | Unanimous, actually-proposed, eventually-decided — the 3 consensus properties |
| Best-effort / Reliable / Atomic broadcast | No fallback / flooding fallback / + guaranteed total order |
| Virtual synchrony | Atomic broadcast generalized to dynamic group membership |
| ZAB | ZooKeeper's atomic broadcast: Discovery → Synchronization → Broadcast |
| Paxos roles | Proposer (drives), Acceptor (votes, quorum-only), Learner (records outcome) |
| Paxos phases | Propose (Prepare/Promise) → Replicate (Accept!/Accepted) |
| Quorum | Minimum overlapping vote count (often majority) guaranteeing agreement |
| Multi-Paxos | Reuses an established leader across many values; skips propose phase |
| Lease (Multi-Paxos) | Performance optimization for fast reads; safety depends on bounded clock drift |
| Fast Paxos | Proposers contact acceptors directly; bigger quorum; collision risk |
| EPaxos | Dependency + sequence-number based ordering; fast path vs. slow path |
| Flexible Paxos | Only Q1+Q2>N required, not both universal majorities |
| Raft roles | Candidate (temporary), Leader (per-term coordinator), Follower (passive) |
| Raft term | Monotonically numbered epoch with at most one leader |
| Split vote | No Raft candidate reaches majority; resolved via randomized timeouts |
| PBFT | Byzantine-tolerant consensus; n≥3f+1; Pre-prepare → Prepare → Commit |
| View / Primary / Backup (PBFT) | PBFT's configuration identifier / leader / non-leader replicas |

## Explain it simply (the Feynman test)
**Paxos** is like a group trying to agree on a restaurant by passing notes: someone proposes "let's go to Restaurant A, note #5" — and crucially, if anyone already agreed to an earlier note (say, note #3 proposing Restaurant B), the new proposer has to switch their own suggestion to match whatever was already agreed, rather than pushing their own idea — that's what guarantees the group never ends up with two different "final" answers floating around.

**Multi-Paxos** is the same group, except once they've picked one restaurant successfully, they let the same person who organized that pick keep organizing future group decisions too ("where should we get coffee after?") without having to re-earn the group's trust from scratch each time.

**Raft** makes this even more explicit and easy to follow: there's one clearly-labeled "organizer" at a time (the leader), everyone can see whose "shift" it currently is (the term number), and if the organizer goes quiet for too long, anyone can raise their hand and say "I'll take over" — and the group just votes on that directly, with a plain paper trail (the log) everyone can audit.

**PBFT** is what you'd need if you suspected some people in the group might be lying about what was said — instead of just trusting the organizer's note, everyone has to independently repeat back "I heard the organizer say X" to each other, and only once enough people independently confirm the same thing do you actually trust it — much more talking, but it protects against someone deliberately spreading a false rumor.

## First-principles breakdown

**Claim: "Raft and Paxos provide equivalent safety guarantees, so choosing Raft over Paxos is purely about understandability, not correctness."**

1. **State it plainly.** Both algorithms solve the exact same consensus problem (agreement, validity, termination) with the same quorum-based fault tolerance (2f+1 nodes tolerate f failures) — the actual difference is how clearly the mechanism maps onto human-reasonable concepts.
2. **Ground truths.** Raft's explicit "leader," "term," and "log index" concepts are a restructuring of exactly the same underlying mechanics Paxos achieves implicitly through proposal numbers and acceptor promises — Raft doesn't add a fundamentally new safety mechanism; it names and separates concerns (leader election, log replication, safety) that classic Paxos descriptions tend to blur together.
3. **What's empirical vs. assumed.** That the two provide equivalent safety is a provable, structural fact (both are majority-quorum-based consensus protocols satisfying the same three properties); that Raft is *easier to reason about* is more empirical — borne out by its explicit design goal and reference implementation, and indirectly by its much broader real-world adoption since 2014.
4. **Rebuild.** If two protocols provide the same guarantees, the deciding factor for adopting one over the other becomes implementation and operational risk, not theoretical correctness — a simpler-to-reason-about protocol is less likely to be implemented incorrectly, easier to debug in production, and easier for a team to onboard onto, which are exactly the costs the "difficult to reason about" criticism of Paxos was pointing at.
5. **Boundary condition.** This equivalence claim is scoped specifically to *crash-fault* consensus — it says nothing about Byzantine tolerance (PBFT solves a strictly harder problem neither Raft nor Paxos addresses) or about specialized variants (EPaxos's leaderless design, Flexible Paxos's relaxed quorum intersection) that *do* offer genuinely different operational tradeoffs (avoiding a single leader bottleneck, trading availability for latency) beyond mere understandability — so "equivalent" holds for vanilla Raft vs. vanilla Multi-Paxos specifically, not across the whole family this chapter surveys.

## Visual representation

![Broadcast](../Database%20Internals/Images/Ch14-Figure-14-1-Broadcast.png)
*Figure 14-1 (book's original). Reliable broadcast's flooding fallback survives a mid-broadcast sender crash, at O(N²) message cost.*

![ZAB protocol summary](../Database%20Internals/Images/Ch14-Figure-14-2-ZAB-Summary.png)
*Figure 14-2 (book's original). Discovery, Synchronization, and Broadcast phases and their message exchanges.*

![Paxos normal execution](../Database%20Internals/Images/Ch14-Figure-14-3-Paxos-Normal.png)
*Figure 14-3 (book's original). Prepare/Promise then Accept!/Accepted, across a quorum of acceptors.*

```mermaid
sequenceDiagram
    participant P as Proposer
    participant A1 as Acceptor 1
    participant A2 as Acceptor 2
    participant A3 as Acceptor 3
    P->>A1: Prepare(n)
    P->>A2: Prepare(n)
    A1-->>P: Promise(n)
    A2-->>P: Promise(n)
    Note over P: Majority promised
    P->>A1: Accept!(n, v)
    P->>A2: Accept!(n, v)
    A1-->>P: Accepted
    A2-->>P: Accepted
    Note over P: Value v is now agreed
```

![Paxos failure: deciding on the old value](../Database%20Internals/Images/Ch14-Figure-14-4-Paxos-Proposer-Failure-Old-Value.png)
*Figure 14-4 (book's original). A new proposer picks up and commits the one value an earlier, failed proposer had partially accepted.*

![Paxos failure: deciding on a new value](../Database%20Internals/Images/Ch14-Figure-14-5-Paxos-Proposer-Failure-New-Value.png)
*Figure 14-5 (book's original). A new proposer that doesn't overlap the one accepting node instead commits its own value — still safe.*

![Paxos failure: proposer then acceptor failure](../Database%20Internals/Images/Ch14-Figure-14-6-Paxos-Proposer-Acceptor-Failure.png)
*Figure 14-6 (book's original). The one accepting acceptor also fails; a later overlapping proposer still correctly recovers its value.*

![Fast Paxos](../Database%20Internals/Images/Ch14-Figure-14-7-Fast-Paxos.png)
*Figure 14-7 (book's original). Classic vs. fast rounds — fast rounds skip the coordinator but risk collisions.*

![EPaxos algorithm run](../Database%20Internals/Images/Ch14-Figure-14-8-EPaxos-Run.png)
*Figure 14-8 (book's original). A fast-path commit (P1) alongside a slow-path commit requiring dependency reconciliation (P5).*

![Generalization of Paxos](../Database%20Internals/Images/Ch14-Figure-14-9-Generalization-Paxos.png)
*Figure 14-9 (book's original). Write-once registers and quorum states (Any/Maybe v/None/Decided v) reconstructing Paxos's guarantees.*

![Raft consensus algorithm summary](../Database%20Internals/Images/Ch14-Figure-14-10-Raft-Summary.png)
*Figure 14-10 (book's original). Leader election, periodic heartbeats, and log replication/broadcast, as three distinct message phases.*

```mermaid
flowchart TD
    A[Follower] -->|election timeout| B[Candidate]
    B -->|wins majority vote| C[Leader]
    B -->|split vote: timeout, retry| B
    C -->|discovers higher term| A
    B -->|discovers current leader\nor higher term| A
```

![Procedure of a commit in Raft](../Database%20Internals/Images/Ch14-Figure-14-11-Raft-Commit.png)
*Figure 14-11 (book's original). Append to leader's log → replicate to majority → commit locally → replicate commit decision.*

![Raft state machine](../Database%20Internals/Images/Ch14-Figure-14-12-Raft-State-Machine.png)
*Figure 14-12 (book's original). Log entries tagged with (term, index); committing an entry also commits everything before it.*

![PBFT consensus, normal-case operation](../Database%20Internals/Images/Ch14-Figure-14-13-PBFT-Normal.png)
*Figure 14-13 (book's original). Pre-prepare, Prepare, Commit — cross-validated at each phase before the client is notified.*

## Worked example — built directly in your vault
This chapter's single-decree Paxos algorithm (Prepare/Promise, Accept!/Accepted, with the "reuse the highest-numbered already-accepted value" safety rule) is the single best candidate across the whole book for a genuinely illustrative toy implementation — small enough to build completely, rich enough to demonstrate real safety guarantees under injected proposer/acceptor failures (directly reproducing Figures 14-4 through 14-6). Flagged as the natural capstone if the recurring "toy implementation" question from Parts I and II is ever acted on.

## Real-world implementation guide
1. If you operate etcd, CockroachDB, Consul, or Kafka (KRaft mode), you're running Raft in production — understanding terms, log indices, and the leader-election/log-replication/safety separation directly helps you read that system's own operational logs and metrics.
2. If you're evaluating a new distributed system's consensus layer, check specifically whether it's crash-fault-tolerant (Raft/Paxos-family) or Byzantine-fault-tolerant (PBFT-family) — these solve different problems at very different costs, and picking the wrong one (over-provisioning Byzantine tolerance you don't need, or under-provisioning it in a genuinely adversarial/multi-party environment) is a real, avoidable design mistake.
3. If you're debugging a consensus-based system's availability under partition, map the behavior onto this chapter's quorum math directly (2f+1 for crash tolerance, 3f+1 for Byzantine) rather than guessing — it's a precise, checkable calculation.
4. If you're designing a system where a single leader is a genuine bottleneck, evaluate whether an EPaxos-style dependency-ordering approach (or sharding into multiple independent Raft/Paxos groups, as CockroachDB does) fits better than forcing all traffic through one Multi-Paxos/Raft leader.

Checklist for this week:
- [ ] Identify which consensus algorithm (if any) underlies each distributed system you operate, by name, not by assumption.
- [ ] Confirm whether your deployment's threat model actually requires Byzantine tolerance, or whether crash-fault tolerance (much cheaper) is sufficient.
- [ ] If you operate a Raft-based system, locate its term/log-index metrics and confirm you know how to read them during an incident.

## What the source doesn't tell you — community perspective (2025–2026)
- **Raft has decisively become the dominant consensus algorithm in new production systems since this book's 2019 publication, with classic Paxos increasingly confined to legacy or highly specialized deployments.** Beyond the book's own named examples (CockroachDB, etcd, Consul), Apache Kafka's KRaft mode — which replaces ZooKeeper (and thus ZAB, this chapter's own detailed example) with a Raft-based internal metadata quorum — became production-ready and mainstream in 2025, a significant real-world instance of Raft directly displacing ZAB in one of the most widely deployed systems in the data infrastructure ecosystem. CockroachDB and TiKV now use a "Multi-Raft" pattern (many independent Raft groups, one per shard) as a standard scaling technique — directly analogous to this chapter's own EPaxos/partitioning discussion of avoiding a single leader bottleneck, but achieved by just running many Raft groups rather than adopting a leaderless protocol. The consistently cited reason across 2025–2026 sources: Raft's explicit leader/term/log-index model makes production clusters meaningfully easier to diagnose and operate than Paxos's more implicit mechanics — an operational, not just theoretical, advantage. [Distributed Consensus: Paxos vs Raft](https://thecodeforge.io/system-design/consensus-paxos-raft/), [System Design: Distributed Consensus — Raft, Paxos, Split Brain, Quorum](https://www.techinterview.org/post/3233474129/system-design-distributed-consensus-raft-paxos-leader-election-log-replication-split-brain-quorum-linearizability/)
- **PBFT's O(N²) messaging bottleneck, which this chapter flags directly, motivated a generation of newer Byzantine consensus protocols specifically designed to scale past it — most notably HotStuff (2019) and its derivatives, now widely deployed in blockchain systems.** HotStuff routes votes through the leader, aggregating signed votes into a single quorum certificate so each phase costs O(N) messages instead of PBFT's O(N²), and introduces "optimistic responsiveness" (a new leader can proceed as soon as it hears from a quorum, rather than always waiting out a conservative worst-case timeout). Aptos (via AptosBFT, a HotStuff/DiemBFT derivative) and Sui (via its Narwhal & Tusk mempool/consensus design, reporting over 120,000 TPS with sub-second finality in benchmarks) are concrete, large-scale production systems built on this lineage. Tendermint (now maintained as CometBFT) remains the single most widely deployed BFT consensus protocol across public blockchains (Cosmos Hub, Osmosis, Celestia, and 200+ others), though 2025 research notes it doesn't perform as well under high throughput compared to newer DAG-based consensus designs, an active area of continued research. [The Performance Of Distributed System Protocols Under Byzantine Failure: PBFT vs. HotStuff](https://blog.lbenicio.dev/post/2024/10/12/the-performance-of-distributed-system-protocols-under-byzantine-failure-pbft-vs.-hotstuff/), [Byzantine Fault Tolerance, in depth](https://aicassindra.com/blogs/distributed/byzantine_fault_tolerance_when.html)

## Deeper commentary — how this applies to your setup specifically
Same open item as every chapter in this book so far. A concrete, checkable question this chapter raises directly: if you operate Kafka, do you know whether your cluster still runs on ZooKeeper/ZAB or has migrated to KRaft mode — and if you operate any blockchain-adjacent system, do you know whether its Byzantine consensus layer is PBFT-classic or a newer O(N)-message variant like HotStuff?

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, Paxos's two phases and precisely why the "reuse the highest-numbered already-accepted value" rule is what guarantees safety.
- [ ] Be able to explain Raft's three separated concerns (leader election, log replication, safety) and why this separation is credited with its understandability advantage over classic Paxos descriptions.
- [ ] Be able to state the quorum-size difference between crash-fault tolerance (2f+1) and Byzantine fault tolerance (3f+1), and why the extra margin is needed.

## Questions / things to decide for your own vault
- Should a toy single-decree Paxos implementation (the strongest remaining candidate across the whole book) be built now as the capstone runnable artifact for this vault's Database Internals coverage?
- Part II is now complete except for its conclusion — would you like the book-wide MOC, Cheat Sheet finalization, Canvas, and Study Plan all built next, in that order?

## Practice
- Exercises: [[Chapter 14 - Exercises]] · Answers: [[Chapter 14 - Exercises - Answers]]
- Quiz: [[Chapter 14 - Quiz]] · Answers: [[Chapter 14 - Quiz - Answers]]
- First-principles assignments: [[Chapter 14 - First-Principles Assignments]] · Answers: [[Chapter 14 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch14` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [Distributed Consensus: Paxos vs Raft](https://thecodeforge.io/system-design/consensus-paxos-raft/)
- [System Design: Distributed Consensus — Raft, Paxos, Split Brain, Quorum](https://www.techinterview.org/post/3233474129/system-design-distributed-consensus-raft-paxos-leader-election-log-replication-split-brain-quorum-linearizability/)
- [The Performance Of Distributed System Protocols Under Byzantine Failure: PBFT vs. HotStuff](https://blog.lbenicio.dev/post/2024/10/12/the-performance-of-distributed-system-protocols-under-byzantine-failure-pbft-vs.-hotstuff/)
- [Byzantine Fault Tolerance, in depth](https://aicassindra.com/blogs/distributed/byzantine_fault_tolerance_when.html)

## Footnotes
[^1]: Chandra, Tushar Deepak, and Sam Toueg. 1996. "Unreliable failure detectors for reliable distributed systems." Cited again here for the asynchronous-safety/failure-detector-liveness split underlying practical consensus.
[^2]: Junqueira, Flavio P., Benjamin C. Reed, and Marco Serafini. 2011. "Zab: High-performance broadcast for primary-backup systems." The original ZAB paper.
[^3]: Hunt, Patrick, Mahadev Konar, Flavio P. Junqueira, and Benjamin Reed. 2010. "ZooKeeper: wait-free coordination for internet-scale systems." Cited for ZAB's real-world context.
[^4]: Lamport, Leslie. 1998. "The Part-Time Parliament." *ACM Transactions on Computer Systems* 16, no. 2 (May): 133-169. The original Paxos paper.
[^5]: Lamport, Leslie. 2001. "Paxos Made Simple." The more accessible follow-up, source of the propose/replicate terminology the book uses.
[^6]: Chandra, Tushar D., Robert Griesemer, and Joshua Redstone. 2007. "Paxos made live: an engineering perspective." *PODC '07*. Cited for Multi-Paxos's leases and log/snapshot mechanics.
[^7]: Lamport, Leslie. 2006. "Fast Paxos." *Distributed Computing* 19, no. 2 (July): 79-103. The original Fast Paxos paper.
[^8]: Junqueira, Flavio, Yanhua Mao, and Keith Marzullo. 2007. "Classic Paxos vs. fast Paxos: caveat emptor." Cited for Fast Paxos's latency tradeoff under collisions.
[^9]: Moraru, Iulian, David G. Andersen, and Michael Kaminsky. 2013. "There is more consensus in Egalitarian parliaments." *SOSP '13*. The original EPaxos paper.
[^10]: Lamport, Leslie. 2005. "Generalized Consensus and Paxos." Source of the Generalized Paxos concept EPaxos implements.
[^11]: Howard, Heidi, Dahlia Malkhi, and Alexander Spiegelman. 2016. "Flexible Paxos: Quorum intersection revisited." The original Flexible Paxos paper.
[^12]: Lamport, Leslie, Dahlia Malkhi, and Lidong Zhou. 2009. "Vertical Paxos and Primary-Backup Replication." Source of Vertical Paxos's read/write quorum distinction.
[^13]: Howard, Heidi, and Richard Mortier. 2019. "A Generalised Solution to Distributed Consensus." Source of the write-once-register reframing.
[^14]: Ongaro, Diego, and John Ousterhout. 2014. "In Search of an Understandable Consensus Algorithm." *USENIX ATC '14*. The original Raft paper.
[^15]: Howard, Heidi. 2014. "ARC: Analysis of Raft Consensus." Cited for formal Raft safety/liveness analysis.
[^16]: Castro, Miguel, and Barbara Liskov. 1999. "Practical Byzantine Fault Tolerance." *OSDI '99*, 173-186. The original PBFT paper.
[^17]: Baudet, Mathieu, et al. 2019. "State Machine Replication in the Libra Blockchain." Cited for newer, large-participant-count PBFT optimizations.
[^18]: Buchman, Ethan, Jae Kwon, and Zarko Milosevic. 2018. "The latest gossip on BFT consensus." Cited alongside Baudet19 for scaling PBFT-style protocols.

## Claude's pick — what I'd flag as most important
- Paxos's core safety mechanism — a proposer must adopt the highest-numbered already-accepted value it learns about during the propose phase, never its own preferred value once *any* value has been accepted anywhere — is the single most important idea in the entire chapter, and the one fact that makes every one of the failure-scenario figures (14-4 through 14-6) make sense in one pass.
- Raft's explicit separation of leader election, log replication, and safety into distinct, individually-reasonable concerns is worth recognizing as a *design methodology*, not just a feature of this one algorithm — "can I decompose this hard problem into independently-understandable pieces" is a broadly transferable engineering habit.
- The crash-tolerance (2f+1) vs. Byzantine-tolerance (3f+1) quorum-size difference, and the O(N) vs. O(N²) messaging-cost difference between algorithms within each category, are the two most concrete, checkable numbers in this chapter — worth memorizing exactly, since they directly predict real infrastructure costs.

## Related
- Previous: [[Chapter 13 - Distributed Transactions]]
- Next: [[Part II Conclusion]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
