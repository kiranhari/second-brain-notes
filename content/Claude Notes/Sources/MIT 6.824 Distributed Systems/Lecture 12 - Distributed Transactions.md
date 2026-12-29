---
title: "Lecture 12 — Distributed Transactions"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 12
tags: [book-notes, distributed-systems, transactions, two-phase-commit, concurrency-control, mit-6824]
status: done
---

# Lecture 12 — Distributed Transactions

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 12: "Distributed Transactions." Source: YouTube, `https://www.youtube.com/watch?v=aDp99WDIM_4` (fetched via auto-generated transcript, full ~1:17:22 lecture, 18 Mar 2020). Course site: https://pdos.csail.mit.edu/6.824/. The lecture's own chapter markers (0:00 Distributed transactions, 2:29 ACID compliance, 9:38 Serializability, 19:38 Concurrency control, 24:07 Two-phase locking, 32:43 Distributed commit, 47:04 Two-phase commit details, 1:03:01 Combined systems) are used as this note's section structure.

> [!summary] One-line takeaway
> Running a transaction that touches data split across multiple servers needs two separate mechanisms — concurrency control (two-phase locking) to make the execution look serializable, and an atomic commit protocol (two-phase commit) to make sure every server either does its part or none do — and 2PC buys that all-or-nothing guarantee at the cost of being a *blocking* protocol: a participant that has voted "yes" but hasn't yet heard the coordinator's decision must wait indefinitely, even through a coordinator crash, which is exactly the weakness that motivates replicating the coordinator itself with Raft/Paxos.

## Why this matters
Lectures 1–10 built up tools for replicating *one* piece of data across machines that all do the *same* thing (Raft, chain replication, Aurora). This lecture flips the problem: what if a single logical operation needs to touch *different* pieces of data on *different* machines, each doing a *different* part of the job (e.g. debit account X on server 1, credit account Y on server 2)? That's sharding, and it reintroduces, in a new form, both the isolation problem (two concurrent operations interleaving badly) and the atomicity problem (a crash leaving the job half-done). The lecture's own closing minutes explicitly connect this material forward to Raft (section 9 below) and forward to Spanner and the course's Lab 4 (sharded KV service), making this one of the hinge lectures of the course — it's the one that explains why "sharded + transactional" needs *two* different protocols glued together, not one.

## Direct quotes from the source
> [!quote] On why distributed transactions come up at all
> "it's very frequent for people with large amounts of data to end up splitting or sharding the data over many different servers... but some operations require touching, modifying, or reading data on multiple different servers."

> [!quote] On the definition of serializability
> "a specific execution — a parallel, concurrent execution of transactions — is serializable if there exists some serial order of execution of those same transactions that yields the same result as the actual execution."

> [!quote] On why two-phase locking requires holding locks until the very end
> "a transaction must hold any locks it acquires until after it commits or aborts — you're not allowed to give up locks in the middle of the transaction."

> [!quote] On the moment two-phase commit turns from simple to dangerous
> "after receiving the prepare... after sending the yes and before getting the commit... if you time out waiting for the commit, you're not allowed to abort — you must keep waiting... usually called block."

> [!quote] On why 2PC and Raft look similar but solve different problems
> "two-phase commit is not at all about high availability — in fact it's quite low availability... any crash can hold up the whole system... raft doesn't ensure that all the participants do whatever the operation is, it only requires a majority."

## The chapter in full (so you never need to go back to the source)

### 1. Why distributed transactions exist (0:00–2:29)
Large systems routinely **shard** their data across many servers purely for scale — a bank's account balances might be split roughly in half across two servers, or a website's article vote-counts split across many machines, purely to spread processing load and storage. The problem: some logical operations need to touch data that lives on *more than one* shard. A bank transfer between two customers may need to read/write balances that live on two different servers. One architectural choice (used elsewhere in the course too) is to hide this sharding complexity from the application programmer entirely — this has traditionally been "a database concern," but the same ideas (concurrency control + atomic commit) show up in distributed systems that nobody would call a traditional database. The abstraction that packages both concerns together is the **transaction**.

### 2. ACID (2:29–9:38)
A transaction is a sequence of reads/writes/updates the programmer marks with an explicit **begin** and **end**; the transaction-processing system guarantees properties about everything in between. Worked example: two balances `x=10`, `y=10`. Transaction **T1** (a transfer) does `begin; x+=1; y+=-1; end`. Transaction **T2** (an audit) does `begin; tmp1=get(x); tmp2=get(y); print(tmp1,tmp2); end`. ACID, letter by letter, as the lecture actually uses each one:
- **A — Atomic.** A transaction with multiple writes either does *all* of them or *none* of them, despite a failure landing at an awkward moment mid-transaction. Never half-done.
- **C — Consistent.** The lecture explicitly sets this aside ("not really our concern today") — it usually refers to the database enforcing application-declared invariants, not something the course's protocols are responsible for.
- **I — Isolated.** Whether two transactions running at the same time can see each other's *intermediate*, in-progress state. The goal is no — only completed results should ever be visible. The precise technical property most people mean by "isolated" is **serializable** (explained in full in section 3).
- **D — Durable.** Once a transaction commits (the database has replied "done" to the client), its modifications survive any later failure — in practice this means writing to non-volatile storage (disk), not just memory. The lecture notes this course's recurring concerns — behavior under failure, behavior under concurrency, and durable data after a crash — are exactly what ACID is naming.

### 3. Serializability, worked rigorously (9:38–19:38)
**Definition:** a concurrent execution of a set of transactions is **serializable** if there exists *some serial (one-at-a-time) order* of those same transactions that produces the identical result — where "result" means both the final database state (modified records) *and* any output the transactions print.

For T1/T2 above there are exactly two possible serial orders:
- **T1 then T2:** `x=11, y=9`, T2 prints `11 9` (it runs after both updates).
- **T2 then T1:** updates still happen (T1 runs after), so the final state is identically `x=11, y=9`, but T2 printed the *pre*-update values, so it prints `10 10`.

These are the **only two legal results**. Anything else observed from running T1 and T2 concurrently means the system is *not* serializable. The lecture walks two concrete illegal interleavings to make the boundary crisp:
- Start T2, read `x` (=10), then run all of T1 to completion, then finish T2 by reading `y` (now 9, post-T1) and printing. Result: prints `10 9` — not one of the two legal outputs, so **not serializable**.
- Start T1, do the first add (`x` becomes 11), then run all of T2 (reads `x=11`, `y=10`, prints `11 10`), then finish T1 (`y` becomes 9). Result: prints `11 10` — also **not serializable** (even though it looks plausible at a glance).

**Why serializability is the popular definition of correctness:** it gives programmers a dead-simple mental model — write your transaction as if it's the *only* thing running, and the system guarantees the actual result will match *some* one-at-a-time execution, even though in reality many transactions, failures, and other activity may be happening concurrently. A second, independent benefit: this definition explicitly permits **true parallel execution** when transactions touch disjoint data — e.g. one transaction on shard 1 and a completely unrelated one on shard 2 can run genuinely simultaneously, because any interleaving of operations on disjoint data trivially has a serial-order explanation. This is exactly the performance opportunity a sharded, transactional system is chasing.

**Aborts.** A transaction may need to abort mid-flight — a record doesn't exist, a divide-by-zero, or (for locking-based implementations) a detected deadlock that can only be broken by killing one of the deadlocked transactions. Whatever implementation is used must be able to **undo** any partial modifications an aborting transaction has already made, to preserve atomicity.

### 4. Concurrency control: pessimistic vs. optimistic (19:38–24:07)
Two implementation families for providing isolation/serializability:
- **Pessimistic (locking).** Before touching any record, acquire a lock on it; if another transaction holds it, wait. Trades performance for correctness up front — any lock conflict causes a delay.
- **Optimistic (OCC).** Don't bother checking for conflicts while running — read/write into a temporary area, and only at the very end check whether some other transaction interfered. If not, you're done and paid none of the locking overhead; if so, abort and retry. **Faster when conflicts are rare** (no locking overhead at all); **pessimistic is faster when conflicts are frequent** (optimistic would otherwise burn repeated aborts/retries). This lecture covers pessimistic locking exclusively; the course returns to an optimistic scheme a couple of weeks later with the FaRM paper (Lecture 14 in this note series).

### 5. Two-phase locking (24:07–32:43)
**The two rules of 2PL:**
1. **Acquire** a lock before using (reading or writing) any record.
2. **Hold** every lock you acquire until *after* you commit or abort — never release early, only ever accumulate until the transaction is completely done.

"Two-phase" names these two phases: the **growing phase** (acquiring locks) and the **shrinking phase** (releasing them all at once at the end — never in between).

**Why this produces a correct (serializable) execution, mechanically:** with separate per-record locks, if T1 and T2 both want `x` and `y`, whichever gets the lock on `x` first effectively wins the race and runs to completion (acquiring `y`'s lock too, since the other transaction hasn't gotten there yet), then releases both locks; only then does the loser proceed. This literally **forces a serial order** at runtime — there is no interleaving possible, because the loser is physically blocked from touching any locked record. The forced order is one of the two legal serializable orders, so correctness falls out directly from the locking discipline.

**Why you can't release a lock early (even once you're "done" using that specific record):** the lecture walks through *why* rule 2 is required, not just conventional, with three concrete failure scenarios if locks were released as soon as a transaction was done with a given record:
- If T2 released its lock on `x` immediately after reading it, T1 could slip in and complete entirely at that moment — reproducing the earlier-shown **illegal** interleaving that doesn't match either legal result.
- Symmetrically, if T1 released its lock on `x` right after incrementing it, T2 could slip in and read the half-updated state — again an illegal interleaving.
- **A subtler danger specific to released-then-aborted writes:** if T1 released its lock on `x` after modifying it (now 11) but *before* committing, T2 could read and print that modified value — and then T1 might go on to **abort** (e.g. because `y`'s balance can't legally go negative). Since an aborted transaction's effects are supposed to never have happened, T2 would have printed a "phantom" value (11) that, per the rules, **never existed in the database at all**. Holding the lock until commit-or-abort is what prevents any other transaction from ever observing a value that might later be retroactively erased.

**Deadlock is an inherent cost of 2PL.** If T1 locks `x` then wants `y`, while T2 locks `y` then wants `x`, and they run concurrently, each holds what the other needs and neither will ever release (per rule 2) — permanent deadlock unless the database intervenes. Real systems detect this via **cycle detection in a wait-for graph** or simple **timeouts**, then forcibly abort one of the deadlocked transactions and undo its work, as if it had never run. This is identical in single-machine and distributed databases — 2PL itself is not sharding-specific.

### 6. Distributed commit: the atomicity problem re-emerges under sharding (32:43–47:04)
2PL handles isolation; it says nothing about what happens if a **crash** cuts a multi-server transaction in half. Concretely: server 1 holds `x`, server 2 holds `y`, both start at 10. T1 needs server 1 to increment `x` and server 2 to decrement `y`. Two distinct ways this can go wrong:
- A **crash** (the client, or either server) could land after server 1 has incremented `x` but before server 2 ever gets (or finishes) the decrement of `y` — only half the transaction's effect lands.
- Even with **no crash at all**: server 2 might discover it *can't* do its part (the record doesn't exist, or decrementing would make the balance negative) — while server 1 has *already* done its part. Same symptom (partial effect), different cause.

The needed property is **atomicity against partial failure**: every server involved in the transaction does its part, or none of them do. The general class of solution is an **atomic commit protocol** — machinery that lets a set of computers, each doing a different piece of a larger task, jointly agree either "we can all do our part, and we will" or "something's wrong, and none of us will." The specific protocol this lecture teaches (and the assigned reading covers) is **two-phase commit (2PC)**.

**Roles and setup.** One computer is the **transaction coordinator** — it runs the transaction's actual code (the gets/puts/adds), and sends messages to the **participants** (the servers holding the data the transaction touches; here, server 1 holding `x` and server 2 holding `y`). Every message in the system is tagged with a **transaction ID**, chosen by the coordinator when the transaction begins, so that many concurrent transactions and many concurrent coordinators can all be in flight without confusion — each participant keeps its lock table (and other transaction state) indexed by transaction ID.

**The protocol, no failures (happy path):**
1. The coordinator runs the transaction's gets/puts against participants A and B as it executes (arbitrarily many messages, depending on transaction complexity).
2. When the coordinator reaches the end and wants to commit, it must first confirm every participant can actually complete their part — so it sends a **prepare** message to every participant.
3. Each participant checks its own local state (did it crash and lose data? would it need to abort for a deadlock or a missing/invalid record?) and replies **yes** or **no**.
4. **If every participant says yes:** the coordinator sends **commit** to everyone; each participant does its part permanently, releases its locks, and sends an **acknowledgement** back.
5. **If any single participant says no:** the coordinator sends **abort** to everyone instead; participants undo and release locks, then acknowledge.
6. Either way, the coordinator finally replies to the original client/human requester once it knows the outcome.
7. Participants unlock their data only upon receiving the final commit/abort — consistent with 2PL's rule 2 (locks held until the transaction is fully done, and "fully done" for a participant means it has learned the coordinator's final decision).

**Why this is correct absent failures:** since every participant only commits if *all* vote yes, and aborts if *any* vote no, the two participants' fates are always identical — either both do their part or neither does. That's exactly the atomicity property wanted. The remaining — and much harder — work is figuring out what has to change to preserve this guarantee *despite* crashes and lost messages.

### 7. Two-phase commit under failure — the real content of the protocol (47:04–1:03:01)
This section is where 2PC earns its reputation for complexity; nearly all of it is about what each party must durably remember and what it is and isn't allowed to do while waiting.

**7a. A participant (B) crashes and restarts.** Two genuinely different cases:
- **B crashed *before* sending its yes.** Since the coordinator can never have gotten a full yes/no set (B never replied), it is structurally impossible for the coordinator to have committed. B is therefore free to **unilaterally abort and forget** the transaction on reboot — if a late prepare message ever arrives for a transaction B has no record of, B just replies no.
- **B crashed *after* sending yes, before receiving commit/abort.** This is the dangerous case: B has *promised* to commit if told to, and the most likely real situation is the coordinator *did* get a full set of yeses and has already told (or is about to tell) the other participant to commit permanently. B **must still be able to honor that promise after rebooting** — which means B is required to make **durable, on disk, before ever replying yes to a prepare**: every new value its part of the transaction would produce, plus the full list of locks it holds. This pre-reply disk write (almost always into a log) is the mechanism that makes B's "yes" meaningful across a crash — on reboot, B reads its log, restores exactly the in-flight state it was in, and is ready to correctly finish the transaction whichever way the coordinator's eventual commit/abort message says.
- **B crashed after actually processing a commit/abort.** Nothing special needed — the transaction is already durably finished. If a duplicate commit message later arrives (coordinator resending because it never got B's ack), B can simply forget the specific transaction but still safely re-acknowledge, since *any* commit it doesn't recognize must be for a transaction it already handled and forgot.

**7b. The coordinator itself crashes.** The critical threshold is identical in spirit: **once any participant might have committed**, the coordinator can never be allowed to forget the transaction's outcome.
- **Crash before sending any commit message:** harmless — since no commit went out, nothing could have committed yet, so on restart the coordinator can simply treat the transaction as aborted (and tell any participant that later asks).
- **Crash after sending one or more commit messages:** the coordinator **must**, before sending *any* commit or abort message, first durably write the decision (and transaction ID) to its own log on disk. On restart, it reads this log, discovers it was mid-transaction with a known decision, and **resends** commit/abort to every participant (idempotently — participants must tolerate duplicates, per 7a).

**7c. Lost messages (no crash, just unreliable network) — three distinct waiting scenarios, two safe and one not:**
- **Coordinator is waiting for yes/no votes and some are missing/lost.** Since nothing can have committed yet (the coordinator hasn't even heard from everyone), it's always **safe to time out and unilaterally abort**. A late-arriving participant is simply told "I don't know that transaction — it aborted."
- **A participant is waiting for a prepare message that never arrives.** Since the participant hasn't yet replied yes, the coordinator could not have gotten a full set of votes, so it's always **safe for the participant to unilaterally abort** on timeout too — releasing any locks it might be holding so other transactions aren't blocked.
- **A participant has already replied yes to a prepare, and is now waiting for commit/abort — and nothing arrives.** This is the one region of the protocol with **no safe unilateral move in either direction**. The participant **cannot abort** (the coordinator may have already told *other* participants to commit, based on this participant's own yes vote) and **cannot commit** either (some *other* participant may have voted no, and this participant just hasn't heard yet). The only legal response is to **block — wait indefinitely**, however long it takes for the coordinator to recover (even if that requires a human physically repairing it). This is 2PC's single most important and most criticized property, explicitly named as "not a happy property" in the lecture; it's why real deployments push hard to make the critical prepare→commit window as short as possible, and why some specialized variants of the protocol avoid this wait entirely for restricted cases.

**7d. Forgetting (garbage-collecting transaction state).** A participant can discard all memory of a transaction once it has processed the final commit/abort *and* sent its acknowledgement. The coordinator can discard all memory of a transaction once it has received acknowledgements from *every* participant — at that point every party already knows the outcome and will never need to ask again.

### 8. 2PC's reputation, costs, and real-world scope (1:03:01–1:10:45 "Combined systems" chapter, part 1)
2PC is used widely across sharded databases and other systems requiring multi-record transactions — but it is also widely described as having "an evil reputation," for concrete reasons the lecture spells out:
- **Multiple message round trips** per transaction (prepare, vote, commit, ack — at minimum) add latency to every commit.
- **Mandatory disk writes at the worst possible moments.** Both the participant (before replying yes) and the coordinator (before sending the first commit/abort) must durably log to disk and *wait for that write to complete* before proceeding. On a mechanical disk at ~10ms per append, that alone can cap throughput to roughly 100 transactions/second system-wide, without further cleverness.
- **Locks held across all of that latency**, in a busy system with many transactions contending for the same records — every millisecond 2PC spends chatting or writing to disk is a millisecond other transactions may be blocked waiting.
- **The blocking failure mode (section 7c, third bullet) compounds all of this** — an unlucky crash can leave locks held *indefinitely*, not just for the duration of normal message/disk latency.
- **Practical scope, as a direct consequence:** 2PC is realistically only used within a *single, trusted administrative domain* — a single machine room, a single organization's sharded database. It is essentially never used **between** separate organizations (e.g. transfers between two different banks), because no organization wants its own database's availability to depend on another organization's server crashing at the wrong time and leaving its own locks blocked indefinitely.
- A large amount of subsequent database research has focused on **making 2PC faster** or **relaxing its guarantees for restricted/special cases** to avoid paying its full cost on every transaction.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| ACID | Atomic, Consistent, Isolated, Durable | The correctness contract a transaction system promises the programmer |
| Serializable | Concurrent execution produces the same result as *some* one-at-a-time ordering | The precise technical meaning of "Isolated"; the correctness bar every implementation below is built to satisfy |
| Pessimistic concurrency control | Lock before use; wait on conflict | Slower under contention, but simple and this lecture's focus (2PL) |
| Optimistic concurrency control (OCC) | Work first, check for conflicts at the end, abort/retry if conflicted | Faster when conflicts are rare; covered via FaRM later in the course |
| Two-phase locking (2PL) | Acquire-only phase, then hold-everything-until-done, then release-all phase | Forces a serial order at runtime; is why isolation is achieved |
| Deadlock | Two transactions each hold what the other needs | Inherent cost of locking; resolved by cycle detection/timeout + forced abort |
| Transaction coordinator | The single computer driving a distributed transaction's logic | Makes the one commit/abort decision; must durably log it |
| Participant | A server holding a piece of the transaction's data | Votes yes/no on `prepare`; must durably log *before* voting yes |
| Prepare phase | Coordinator asks every participant "can you commit?" | Phase 1 of 2PC |
| Commit phase | Coordinator tells everyone the decision; they execute/undo + ack | Phase 2 of 2PC |
| Blocking | A participant that voted yes must wait indefinitely for the decision if it's lost | 2PC's central, unavoidable weakness |
| Write-ahead log (durable, pre-vote) | Every new value + every held lock, written to disk before replying yes | What makes a participant's "yes" meaningful across its own crash |
| Presumed abort / presumed commit | Optimization: infer the outcome from the *absence* of a log record instead of writing it | Saves logging/messages (Wikipedia; not covered in this lecture) |
| 2PC vs. Raft | 2PC: all participants do *different* work, all must finish (low availability); Raft: all replicas do the *same* work, only a majority must finish (high availability) | The lecture's own explicit contrast — see section 9 |

## Explain it simply (the Feynman test)
Imagine you and a friend are each holding one half of a two-part gift for a mutual friend — you have the box, they have the ribbon — and you want to either **both** hand over your half at the same moment, or **neither** of you does, so the recipient never gets a half-wrapped gift. You can't just trust each other to remember to do it at "the same time," because phones drop calls and people get distracted. So you appoint a third friend — the **coordinator** — whose only job is to call you both and ask "are you ready?" If you're both ready, they call you back and say "go" — and *only* on that second call do either of you actually hand anything over. If either of you says "not ready," the coordinator calls everyone back and says "never mind, nobody hands over anything."

The tricky, annoying part: suppose you already told the coordinator "I'm ready" — you've committed to handing over the box whenever told — and then your phone dies, and so does the coordinator's. You genuinely don't know if your friend already handed over the ribbon. You can't just shrug and hand over the box anyway (maybe your friend said "not ready" and you never heard the "never mind" call) — and you can't throw the box away either (maybe your friend *did* hand over the ribbon, and the recipient is standing there missing just the box). So you're stuck. You have to **wait** — however long it takes — until someone fixes the phones and the coordinator can tell you, for certain, what actually happened. That stuck-waiting feeling, which can in principle last forever, is exactly what distributed-systems people mean by "two-phase commit blocks."

## First-principles breakdown

**Claim 1 — "Serializability is the right definition of correctness for concurrent transactions."**
1. Strip the framing: this isn't a claim about any particular locking or optimistic mechanism — it's a claim about what observable *outcomes* should be acceptable, independent of how they're produced.
2. Ground truths it depends on: (a) programmers reason far more reliably about sequential code than about arbitrary interleavings; (b) a guarantee stated purely in terms of *final results matching some serial order* lets the system implementer choose *any* enforcement mechanism (locking, OCC, timestamp ordering) as long as the observable outcome is indistinguishable from some one-at-a-time run; (c) this definition is deliberately silent about *performance* — a system is free to run transactions on disjoint data in true parallel, as the lecture notes, because that's still consistent with *some* serial order.
3. What's empirically grounded vs. assumed: the "programmers reason better about sequential code" premise is widely accepted software-engineering folklore, not something this lecture (or Wikipedia) formally proves — it's the entire reason the industry pays the real performance cost of serializability rather than exposing raw concurrency directly.
4. Rebuilt plainly: serializability is a *promise about indistinguishability*, not a promise about any specific execution order — "you'll never be able to tell, from the results alone, that this didn't run one transaction at a time."
5. Boundary this reveals: the guarantee is purely about *results* (final state + printed output). It says nothing about *real-time* ordering between transactions that don't share data — a later Lecture (17, COPS) and this course's broader arc will introduce **linearizability**, a strictly stronger guarantee that also constrains real-time ordering, precisely because plain serializability alone turns out to be too weak a promise for some real applications (e.g. "if I confirmed my transfer completed, a later transaction must see it").

**Claim 2 — "2PC's blocking is unavoidable given its single-coordinator-decides architecture, not a bug to be patched."**
1. Plain claim: as long as exactly one entity (the coordinator) is the sole party that ever decides commit-vs-abort, any participant that has already promised to obey that decision has no safe way to act without hearing it.
2. Ground truths: (a) a participant that voted yes cannot tell, from local information alone, whether *other* participants also voted yes (so it can't presume the transaction committed); (b) it also cannot tell whether the coordinator ever got a full set of yeses in the first place (so it can't presume abort either); (c) these two uncertainties are *simultaneously* irresolvable with only two participant states (locked, waiting) and no further communication — resolving either one requires getting the actual decision from the one place that has it.
3. What's empirically grounded vs. merely asserted: this is a genuine impossibility result for *this specific architecture* (single decider, no further rounds of inter-participant communication) — it is not merely "2PC as commonly implemented is a bit slow." The lecture is explicit that you "can't unilaterally abort nor commit" in this window — both directions are unsafe, not just inconvenient.
4. Rebuilt plainly: you've concentrated the *entire* decision-making authority in one place for simplicity (only the coordinator decides — no multi-party negotiation needed) — and the direct, structural price of that simplicity is that losing access to that one place strands everyone who already deferred to it.
5. Boundary/hidden assumption surfaced: this is *exactly* why the lecture's own closing minutes (section 9) propose replacing "coordinator = one fragile computer" with "coordinator = a Raft/Paxos-replicated *group* of computers." That doesn't eliminate 2PC's blocking-while-undecided window — it eliminates the *coordinator itself* as a single point of failure, so that window becomes vastly less likely to ever be triggered by an ordinary single-machine crash. The underlying two-directions-are-both-unsafe argument above is completely unaffected by replicating the coordinator; replication only makes it far less *likely* that a participant ever actually enters that window for an extended time.

## Visual representation

```mermaid
sequenceDiagram
    participant TC as Transaction Coordinator
    participant A as Participant A
    participant B as Participant B
    Note over TC,B: Phase 0 — normal execution (gets/puts as the transaction runs)
    TC->>A: Get/Put(x)
    A-->>TC: reply
    TC->>B: Get/Put(y)
    B-->>TC: reply
    Note over TC,B: Phase 1 — prepare (commit-request / voting)
    TC->>A: prepare
    TC->>B: prepare
    A->>A: write log to disk (new values + locks held)
    B->>B: write log to disk (new values + locks held)
    A-->>TC: yes
    B-->>TC: yes
    Note over TC: All yes received -> write decision to disk
    Note over TC,B: Phase 2 — commit (completion)
    TC->>A: commit
    TC->>B: commit
    A->>A: apply writes, release locks
    B->>B: apply writes, release locks
    A-->>TC: ack
    B-->>TC: ack
    Note over TC: All acks received -> forget transaction, reply to client
```

```mermaid
flowchart TD
    A["Participant B receives prepare,\nwrites log to disk, replies YES"] --> B["B now holds locks,\nwaiting for coordinator's decision"]
    B --> C{"Does commit/abort\narrive in time?"}
    C -- "Yes, commit arrives" --> D["B applies writes,\nreleases locks, acks"]
    C -- "Yes, abort arrives" --> E["B undoes writes,\nreleases locks, acks"]
    C -- "No — Coordinator crashes\nbefore deciding is sent/received" --> F["B CANNOT abort\n(coordinator may have told A to commit)"]
    F --> G["B CANNOT commit\n(some other participant may have voted no)"]
    G --> H["B must BLOCK —\nkeep holding all its locks indefinitely"]
    H --> I{"Coordinator eventually\nrecovers / is repaired?"}
    I -- "Yes" --> J["Coordinator reads its own durable log,\nresends the original decision"]
    J --> D
    I -- "No / takes a long time" --> H
```

## Worked example — built directly in your vault
See `Examples/Lecture12-two-phase-commit-sim.go` — a small Go program simulating a transaction coordinator and three participants running 2PC over `x`, `y`, `z`. It includes:
- A normal, all-yes run that commits cleanly.
- A run where one participant votes no, producing a full abort round.
- A **crash scenario**: a participant votes yes, writes its durable "prepared" record, and then the simulated coordinator process stops *before* sending any commit/abort — reproducing the exact blocking window from section 7c. The simulation shows the stuck participant logging that it is blocked and cannot safely resolve the transaction on its own, then "recovers" once a simulated coordinator restart replays its own durably-logged decision.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background working toward systems-architect depth:
1. **Recognize 2PC the next time you configure a JTA/XA transaction manager** (e.g. Spring's `JtaTransactionManager`, Atomikos, Narayana/Arjuna, or Oracle's own distributed transaction support across DB links). The `XA` standard (referenced by Wikipedia's 2PC article) *is* this lecture's protocol, wearing enterprise-Java clothing — `prepare()`/`commit()`/`rollback()` on an `XAResource` map directly onto this lecture's prepare/commit/abort messages, and the "in-doubt transaction" state your DBA has occasionally had to manually resolve is exactly the section-7c blocking window.
2. **The next time you design a feature that writes to two different data stores in one logical operation** (e.g. a database write plus a message-queue publish, or two microservices' own databases), explicitly ask: do I need true 2PC-style atomicity here, or can I get away with the **outbox pattern** / eventual consistency / compensating transactions (sagas)? This lecture's section 8 cost breakdown (extra round trips, forced disk syncs, held locks) is the concrete reason most modern microservice architectures deliberately avoid cross-service 2PC and reach for sagas instead.
3. **If you ever see a stuck "PREPARED" transaction in Oracle's `DBA_2PC_PENDING` view** (a real Oracle data dictionary view for exactly this scenario), you now know precisely why it's stuck: some participant voted yes, durably logged it, and is blocked waiting for a coordinator that never told it the outcome — Oracle's manual resolution tools exist because this blocking window is a proven, acknowledged gap, not a bug.
4. **When you design a leader/coordinator for any multi-step workflow**, apply this lecture's section-9 lesson directly: if a single coordinator process would create a blocking single point of failure, consider replicating that coordinator with Raft/Paxos (or using an existing Raft-backed system like etcd to store the coordinator's own decision log) rather than reimplementing ad hoc crash recovery yourself.

Checklist for this week:
- [ ] Find one place in your current stack (Spring `@Transactional` with multiple resource managers, a saga/orchestrator, a queue+DB dual-write) where cross-system atomicity matters, and explicitly name whether it uses 2PC/XA, a saga, or "best effort" — many systems quietly do the weakest of the three without anyone deciding to.
- [ ] If you have Oracle access, look up `DBA_2PC_PENDING` (or your current DB's equivalent in-doubt-transaction view) and read what it actually tracks — confirm it matches this lecture's section 7b/7c vocabulary.
- [ ] Trace on paper, for one of your own two-service writes, exactly which of this lecture's three waiting scenarios (section 7c) it falls into if the network blips — and whether your current code has any handling for the "must block" case at all.

## What the source doesn't tell you — community perspective (Wikipedia, Hacker News, 2026)
- **2PC has two well-known, documented optimizations this lecture doesn't mention:** *presumed abort* and *presumed commit* (Wikipedia, citing Mohan & Lindsay 1983/1985 and Bernstein/Hadzilacos/Goodman 1987). Under presumed abort, if a recovering coordinator finds *no* logged record for a transaction, it simply assumes "aborted" — which means aborts never need to be logged at all, trading a small recovery-time penalty for a steady-state logging saving. A **Tree/Nested 2PC** variant also exists for genuinely large participant trees, propagating votes up and decisions down a communication tree rather than a flat star topology, with a time-optimal "Dynamic 2PC" refinement that elects its coordinator dynamically rather than fixing it in advance.
- **A famous, widely-cited practitioner rebuttal argues real large-scale systems mostly *don't* use 2PC at all** — the "Starbucks Doesn't Use Two-Phase Commit" essay (Gregor Hohpe, 2004/2005; repeatedly resurfaced on Hacker News over two decades, most recently 2025) observes that real-world coffee-shop order fulfillment is asynchronous and tolerates temporary inconsistency, and argues most business processes should be modeled the same way rather than reaching for a blocking atomic-commit protocol by default. This is squarely the saga/compensating-transaction alternative referenced in the implementation guide above.
- **A direct, pointed 2019 rebuttal ("It's Time to Move on from Two-Phase Commit," Daniel Abadi, 397 points / 143 comments on Hacker News) argues 2PC's reputation for being "slow" is partly a historical artifact of 1980s network/disk latency, not an inherent property** — modern networks and storage (e.g. persistent memory, fast interconnects) change the cost-benefit math significantly, and some of the "always avoid 2PC" folklore in distributed-systems circles is outdated advice being repeated without re-examining the underlying constants. This is a genuine, specific pushback on the "2PC has an evil reputation" framing this lecture itself repeats.
- **Wikipedia is explicit that 2PC is not resilient to *every* failure combination, even with correct logging:** if the coordinator *and* a participant both fail during the commit phase, and no new coordinator can get a response from every surviving participant, the system may need **manual intervention** to resolve the transaction's true outcome — a limit on 2PC's "automatic recovery" story that this lecture doesn't dwell on, beyond its own "a human may have to come repair it" aside in section 7c.
- **The combined Raft+2PC architecture this lecture sketches in section 9 is, six years later, exactly what Google Spanner (the lecture's very next topic) and CockroachDB actually ship in production** — confirming the lecture's closing construction wasn't a toy hypothetical but the real industrial design pattern for "sharded and transactional and highly available," which the course's own Lab 4 has students build a version of.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background, this lecture is probably the single most directly *recognizable* lecture in the course so far: you have almost certainly already configured `@Transactional` boundaries, possibly across multiple `DataSource`s via JTA, and quite possibly debugged an in-doubt/orphaned distributed transaction in Oracle without having the section-7c vocabulary ("B voted yes, logged it, and is blocked") to describe precisely what state it was stuck in. The open question worth deciding for yourself, now that you have that vocabulary: for any system you design going forward that needs to touch two independently-failable resources atomically, will you reach for real 2PC/XA (rare, and now you know exactly why — the blocking cost and the single-organization-only scope from section 8), or will you default to a saga/outbox-pattern design that accepts temporary inconsistency in exchange for never blocking? This lecture gives you the actual cost model to make that call deliberately rather than by habit.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state the serializability definition precisely from memory, including that "results" covers both database state *and* printed/returned output.
- [ ] Be able to draw, from memory, the full prepare → vote → commit/abort → ack flow of 2PC, including exactly which two points require a durable disk write before proceeding (participant before voting yes; coordinator before sending the first commit/abort).
- [ ] Be able to explain, out loud, why a participant that has voted yes can neither safely commit nor safely abort unilaterally while waiting — both directions, not just one.
- [ ] Be able to state, from memory, the lecture's own explicit contrast between 2PC and Raft: different participants doing different work and needing everyone (2PC, low availability) vs. identical replicas doing the same work and needing only a majority (Raft, high availability).

## Questions / things to decide for your own vault
- Do you want a dedicated "2PC vs. Raft vs. Saga" comparison cheat-sheet entry once the course's Cheat Sheet (Step 5b) is built, consolidating this lecture's section 9 contrast with later lectures' material?
- Is it worth extending the Go simulation in `Examples/` to also model the "combined system" from section 9 (a Raft-replicated coordinator talking to Raft-replicated participants), once Spanner (Lecture 13) has been covered, to see the full picture end to end?

## Practice
- Exercises: [[Lecture 12 - Exercises]] · Answers: [[Lecture 12 - Exercises - Answers]]
- Quiz: [[Lecture 12 - Quiz]] · Answers: [[Lecture 12 - Quiz - Answers]]
- First-principles assignments: [[Lecture 12 - First-Principles Assignments]] · Answers: [[Lecture 12 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture12` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Two-phase commit protocol — Wikipedia](https://en.wikipedia.org/wiki/Two-phase_commit_protocol) — used throughout the community-perspective section: presumed abort/commit optimizations, Tree/Dynamic 2PC, the documented "coordinator + participant both fail" unrecoverable case, XA/common-architecture framing
- [It's Time to Move on from Two-Phase Commit — Daniel Abadi, via Hacker News (2019)](https://news.ycombinator.com/item?id=18999520) — practitioner pushback on the "2PC is just slow" folklore
- [Starbucks Does Not Use Two-Phase Commit — Gregor Hohpe, via Hacker News](https://news.ycombinator.com/item?id=42872556) — widely-cited essay arguing most business processes shouldn't use a blocking atomic-commit protocol at all

## Footnotes
[^1]: Mohan, C.; Lindsay, B. (1985). "Efficient commit protocols for the tree of processes model of distributed transactions." ACM SIGOPS Operating Systems Review 19(2), pp. 40-52 — source (via Wikipedia) for the presumed-abort/presumed-commit optimizations referenced in the community-perspective section.
[^2]: Bernstein, P.; Hadzilacos, V.; Goodman, N. (1987). *Concurrency Control and Recovery in Database Systems*, Chapter 7, Addison-Wesley — a primary reference (via Wikipedia) for the formal 2PC algorithm and its disadvantages section.

## Claude's pick — what I'd flag as most important
- **The blocking window (section 7c, third bullet) is the single idea worth carrying forward past this lecture** — a participant that voted yes genuinely cannot safely move in either direction without the coordinator's word, and that's a structural consequence of concentrating the decision in one place, not a bug waiting to be patched.
- **The 2PC-vs-Raft contrast in section 9 is the lecture's real payoff** — it's easy to glance at the "coordinator waits for replies from a majority/all of the followers" shape and assume 2PC and Raft are doing the same thing with different names; they're not, and knowing precisely *why* (different work per participant + need-everyone vs. same work per replica + need-only-a-majority) is what makes the rest of the course's architecture (Spanner, Lab 4) make sense.
- **The durable-log-before-voting-yes rule (section 7a) is a small but completely general engineering pattern**: any time you're about to make a promise you can't take back, you must durably record that promise *before* sending it, not after — this shows up again verbatim in Raft's "write to disk before replying to RequestVote/AppendEntries."

## Related
- Previous: [[Lecture 11 - Cache Consistency Frangipani]]
- Next: [[Lecture 13 - Spanner]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
