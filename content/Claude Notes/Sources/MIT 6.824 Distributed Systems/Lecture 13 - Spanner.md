---
title: "Lecture 13 — Spanner"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 13
tags: [book-notes, distributed-systems, spanner, truetime, two-phase-commit, external-consistency, mit-6824]
status: done
---

# Lecture 13 — Spanner

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 13: "Spanner." Source: YouTube, `https://www.youtube.com/watch?v=4eW5SWBi7vs` (fetched via full auto-generated transcript, complete 1:19:06 lecture, 8 Apr 2020). Course site: https://pdos.csail.mit.edu/6.824/. Assigned reading: Corbett et al., "Spanner: Google's Globally-Distributed Database," OSDI 2012.

> [!summary] One-line takeaway
> Spanner gives programmers genuine ACID transactions over data scattered across the planet by running ordinary two-phase commit on top of Paxos-replicated groups (so a crashed coordinator no longer blocks everyone) and by using TrueTime — a clock API that reports an honest uncertainty interval instead of pretending to know the exact time — to assign commit timestamps that let read-only transactions run lock-free, from local replicas, while still being externally consistent.

## Why this matters
Lectures 6–10 built up the toolkit this lecture finally cashes in: Raft/Paxos-style majority-replicated logs (Lecture 6–7), a general-purpose coordination service (Lecture 8, ZooKeeper), and cloud-scale replicated storage (Lecture 9–10). Spanner is the first system in the course that combines all of it with classic two-phase commit and two-phase locking (the 6.033-style transaction material) to deliver something almost nobody else had shipped at Google's scale in 2012: transactions over data replicated across, and sharded across, physically distant data centers — with a correctness guarantee (external consistency) stronger than plain serializability. Its headline idea, TrueTime, is also the clearest example in the whole course of turning an irreducible physical limitation (clocks can't be perfectly synchronized) into an explicit, honestly-modeled uncertainty that the protocol design works around rather than ignores.

## Direct quotes from the source
> [!quote] On the two ideas that make Spanner possible
> "One is that they run two-phase commit, but they actually run it over Paxos replicated participants in order to avoid the problem with two-phase commit that a crashed coordinator can block everyone. Um and the other interesting idea is that they use synchronized time in order to have very efficient read-only transactions."

> [!quote] On external consistency
> "they also wanted external consistency which means that if one transaction commits um and then after it finishes committing another transaction starts, the second transaction needs to see any modifications done by the first... this external consistency turns out to be... interesting with replicated data."

> [!quote] On why naively reading the latest value breaks serializability
> "transaction 3 will see the y value that t1 wrote but the x value that t2 wrote... this is not serializable because... there's only two places T3 could go [in a serial order] and neither one is consistent with what it actually saw."

> [!quote] On what TrueTime actually returns
> "when you ask what time it is, what you actually get back is one of these TT interval things which is a pair of an earliest time and a latest time... all you know is that the current time is somewhere between earliest and latest."

> [!quote] On the commit-wait rule's guarantee
> "it sits in a loop calling TT.now now and it stays in that loop until the time stamp that it had chosen at the beginning of the commit process is less than the current time's earliest half... when this loop is finished... this time stamp of the transaction is absolutely guaranteed to be in the past."

## The chapter in full (so you never need to go back to the source)

### 0. Chapter markers from the source video
The lecture's own chapter markers (from YouTube) map roughly onto the structure below: Introduction to Spanner (0:00) · Core ideas and adoption (1:03) · Motivations and workload (2:02) · Spanner architecture (3:50) · Paxos and replication (5:41) · Distributed challenges (9:28) · Read-write transactions (10:49) · Read-only transactions (24:56) · Consistency requirements (27:38) · Snapshot isolation (30:43) · Multi-version database (35:36) · Transaction timestamping (39:27) · Correctness and limitations (45:56) · Safe time mechanism (50:42) · Time synchronization (53:40) · TrueTime API (57:42) · Start rule and commit wait (1:05:12) · Consistency enforcement (1:10:13) · Summary and conclusion (1:15:16).

### 1. Why Spanner is worth studying: it's rare
Wide-area distributed transactions (transactions over data genuinely scattered across data centers, possibly on different continents) are almost never attempted in production systems — programmers love transactions, and spreading data out is desirable both for fault tolerance and for keeping a copy near every user, but combining the two has historically been considered too hard or too slow. Spanner is one of the few systems that pulled it off at scale. It has since become very widely used inside Google, was productized as Cloud Spanner for external customers, and influenced other systems — most explicitly CockroachDB, an open-source database that explicitly borrows much of Spanner's design.

### 2. Motivation: Google's advertising database
The paper's own origin story: Google's ad business (and several other big internal systems) had its data manually sharded across many distinct MySQL and Bigtable databases — an awkward, manual, time-consuming sharding process. Worse, the prior system supported no transactions spanning more than a single shard/server. Google wanted to spread data out further (for performance and fault tolerance) while still getting transactions across shards. Two measured facts about the real workload shaped the whole design:
- **The workload was dominated by read-only transactions** — the paper's Table 6 shows billions of read-only transactions against only millions of read-write transactions, so read-only performance mattered enormously.
- **They required strong correctness**: both **serializability** (the standard transaction guarantee) and **external consistency** — if transaction A finishes committing and then transaction B starts afterward (in real/wall-clock time), B is required to see everything A wrote. This sounds unsurprising (it's what you'd naively expect from any database), but the lecture stresses it's genuinely hard to deliver once data is replicated.

### 3. Spanner's physical architecture
- Servers are spread across **multiple data centers** (the lecture draws three for illustration; really many more), presumably worldwide.
- Data is **sharded by key** — e.g., one server in a data center serves keys starting with "A," another "B," and so on, across many servers.
- **Every shard is replicated at every data center** — so there's a copy of the "A" keys, "B" keys, etc. at data center 1, another at data center 2, another at data center 3.
- Each data center also hosts **many clients**, which in Spanner's case are actually Google's own **web servers** — when a human using a browser hits a Google service backed by Spanner, their request lands on one of these client web servers.
- **Replication is managed by a Paxos variant** that has leaders and is architecturally very close to Raft (familiar from Lectures 6–7). Each Paxos instance manages all the replicas of one shard — so a shard's three (or more) replicas form one independent Paxos group with its own leader, running independently of every other shard's Paxos group.
- **Why shard at all (throughput):** there's a vast number of concurrent client requests (representing many browsers), and splitting them across many independent, parallel Paxos groups lets the system scale throughput horizontally.
- **Why replicate across data centers (two reasons):**
  1. **Fault tolerance** — if an entire data center fails (power outage, earthquake, fire), other copies elsewhere survive. The cost: the Paxos protocol now sometimes has to talk over long physical distances to reach followers.
  2. **Locality** — a client in California and a client in New York can both read from a geographically nearby replica, keeping reads fast. A large part of the paper's design effort goes into making reads from the *local, nearest* replica both fast and *correct*.
- **A side-benefit of Paxos's majority requirement:** since Paxos (like Raft) only needs a majority to make progress, one slow, distant, or flaky data center doesn't stall the whole system — it can keep accepting and committing new requests as long as a majority is healthy.

### 4. The two big challenges this architecture creates
1. **Stale local reads.** Because Paxos only requires a majority to commit a log entry, a *minority* of replicas (possibly including the one nearest a given client) may be lagging and not yet have the latest committed data. If clients read from the local replica for speed, they risk reading out-of-date data — which directly conflicts with the external-consistency requirement that every read see the most up-to-date data. Spanner needs a mechanism to let local reads be both fast and correct despite this.
2. **Multi-shard transactions.** A single transaction may read or write records that live in different shards (different Paxos groups) — this requires genuine **distributed transactions**, not just per-shard transactions.

### 5. Read-write transactions: two-phase commit over Paxos groups
Spanner implements read-write and read-only transactions **completely differently**. Read-write transactions are the more conventional design, essentially textbook two-phase locking (2PL) plus two-phase commit (2PC), with one crucial twist.

**Setup for the worked example.** A client (on a web server in some data center) runs a bank-transfer-style transaction: begin → read X → read Y → (compute) → write X → write Y → commit. Assume X and Y live on *different* shards, and each shard is replicated across three data centers, each with a designated Paxos leader for that shard (e.g., data center 2's replica leads X's shard; data center 1's replica leads Y's shard).

**Step-by-step protocol:**
1. The client picks a **unique transaction ID**, carried on every message, so the system can associate all the operations with one transaction.
2. Spanner requires all reads to happen before any writes, even though application code might interleave them syntactically — the client-side library collects reads first, computes the new values, then issues all writes together near the end as part of commit.
3. For each read, the client sends a `Read(X)` request to **the Paxos leader of X's shard** (not to a follower — **read locks in Spanner are maintained only at the Paxos leader**). The leader returns the current value and **sets a lock on X**. If the lock is already held, the leader doesn't respond until the holder releases it by committing. (If the leader happens to be in the client's own data center, this read is fast; otherwise it crosses data centers and costs real latency.)
4. Once all reads are done and the client has computed the new values, it **chooses one of the involved Paxos groups, in advance, to act as the transaction coordinator** — and tells every other participant which group that is.
5. The client sends `Write(X, newvalue, coordinatorID)` to X's Paxos leader, and similarly for Y.
6. Each Paxos leader that receives a write request sends a **`Prepare` message through its own Paxos log** to its followers — logging a promise that it can carry out this transaction's write (i.e., it hasn't crashed and lost its locks). Once it gets a majority of followers' acknowledgments, it replies "yes" to the transaction coordinator.
7. When the transaction coordinator has collected "yes" votes from **every** participating shard's leader, it can commit (the standard 2PC decision rule — any "no," or a timeout, means abort). Assume it decides to commit.
8. The coordinator writes its **commit decision into its own Paxos log** first (so the decision itself is durable and replicated, not held only in the coordinator's volatile memory), then tells the other shards' leaders to commit too. Each shard's leader, in turn, commits into its own Paxos log, actually applies the write, and **releases the locks**.
9. The transaction is now complete and the client is told.

**The crucial difference from textbook 2PC — and why it matters.** Ordinary two-phase commit is notoriously disliked in practice because if the **transaction coordinator** crashes or becomes unreachable mid-protocol, every transaction it was managing **blocks indefinitely, with locks held**, until that specific machine comes back. This single-machine fragility is what has historically made people reluctant to deploy 2PC at scale. **Spanner's fix: the transaction coordinator and every other participant is itself a Paxos-replicated state machine.** Everything the coordinator does (including "did I decide to commit?") is written into its own Paxos log. So if the coordinator's leader fails, **any of its Raft/Paxos-replicated peers can take over leadership and the transaction-coordinator role**, and will find the commit decision (if one was made) already sitting in the replicated log — letting the new leader immediately tell the other participants the outcome. This eliminates 2PC's single-point-of-failure blocking problem, which the lecture calls "a really big deal" because it's exactly what makes 2PC otherwise unacceptable for large systems with many failure-prone parts.

**The real cost: latency.** The full protocol involves a large number of messages, many crossing data centers, and some of those cross-data-center hops can take tens of milliseconds. The paper's Table 6 shows roughly **100ms** for a complete read-write transaction when replicas span the US east and west coasts — a lot of real time, though throughput can still be high since many non-conflicting transactions run in parallel across shards. Table 3 shows that when replicas are geographically close (e.g., within one metro area), the same kind of transaction completes in around **14ms** instead — much more tolerable. Either way, read-write transactions are expensive enough that Spanner goes to considerable lengths to avoid paying this cost for transactions that don't actually need to write anything.

### 6. Read-only transactions: the motivation for a fundamentally different design
If a transaction is known in advance to be read-only, Spanner uses a radically more efficient, less message-intensive scheme, achieving roughly a **10x latency improvement** (per Tables 3 and 6) by eliminating two costs present in read-write transactions:
1. **Reads from local replicas, with no cross-data-center messaging** — instead of always needing to reach the Paxos leader (which might be remote), a read-only transaction can read from whichever replica happens to be local.
2. **No locks, no two-phase commit, no transaction manager at all** — this both speeds up read-only transactions directly and *also* speeds up read-write transactions indirectly, since they no longer have to wait on locks that read-only transactions would otherwise have held.

The hard engineering problem this creates: how do you get this large a speedup while *still* guaranteeing (a) **serializability** and (b) **external consistency** — the same two guarantees read-write transactions get from locking and 2PC?

### 7. Why "just read the latest value" doesn't work
The naive approach — a read-only transaction simply reads whatever the local replica currently has — breaks serializability. Worked example from the lecture: two read-write transactions T1 and T2 both touch records X and Y (e.g., successive bank transfers between X and Y) and commit one after another in real time. A read-only transaction T3 reads X right after T1 commits (and before T2 starts) but — because it's "running on a slow computer" — doesn't get around to reading Y until after T2 has also committed. Reading "the latest value" each time means **T3 sees Y's value from T1 but X's value from T2** — a mixed read that corresponds to *no* valid serial ordering: if T3 is placed before T2 in a serial order, it shouldn't see T2's write to X but it does; if placed after T2, it should have seen T2's write to Y but it didn't. There is no single point in the T1→T2 sequence where both of T3's reads are consistent — the two reads were effectively taken at two different "times," T1-era for Y and T2-era for X, and no serial order reproduces that combination.

### 8. Snapshot isolation: the fix, assuming (for now) synchronized clocks
**The core trick:** assume every computer has a perfectly synchronized wall-clock. Give every transaction a **timestamp**: a read-write transaction's timestamp is the real time at which its transaction manager begins committing; a read-only transaction's timestamp is simply its own start time. Design the system to produce results **as if every transaction executed in timestamp order** — a one-at-a-time serial execution sorted by these timestamps.

**Mechanism — a multi-version database.** Every replica keeps **multiple versions** of each record, each version tagged with the timestamp of the transaction that wrote it (rather than overwriting data in place). When a transaction (read-only or otherwise) reads a record, it sends along its own chosen timestamp, and the server returns **the highest-timestamped version that is still ≤ the requesting transaction's timestamp** — i.e., "the latest value as of my timestamp," not "the absolute latest value available right now."

**Why this fixes the T1/T2/T3 example.** If T1 commits with timestamp 10, T2 with timestamp 20, and T3 (which started between them) picked timestamp 15, then no matter when T3's individual reads of X and Y physically execute in real time, both reads are served "as of timestamp 15" — so both return the versions written at time 10 (T1's), and T3's results are consistent with the single serial order [T1, T3, T2] (timestamp order 10, 15, 20). Snapshot isolation, by itself, is enough to guarantee **serializability** for read-only transactions, because the timestamp order *is* a legitimate serial order and the multi-version lookup guarantees every transaction sees exactly the writes with a lower timestamp and none with a higher one.

**Why this isn't a correctness violation even though T3 reads an "old" value of Y.** The lecture addresses a natural objection directly: T3's read of Y returns value 11 (from T1, timestamp 10) even though by the time T3 actually issues that read, Y has already been overwritten to 12 by T2 (timestamp 20). This is legal because **T2 and T3 are concurrent** (they overlap in real time — T3 started before T2 finished). External consistency's actual rule is only that a transaction that starts *after another one finishes* must see that other one's writes — it imposes **no** requirement about transactions that overlap in time, which are free to be placed in *either* order in the equivalent serial schedule. Spanner here has chosen to place T3 before T2.

**Student Q&A captured in the lecture, worth preserving:**
- *Does external consistency = linearizability?* The lecturer: yes, he believes the two definitions are the same.
- *Doesn't keeping multiple versions blow up storage?* Yes, genuinely — it costs disk/memory space and adds bookkeeping (lookups must now consider timestamps, not just keys). The paper doesn't specify its garbage-collection policy, but old versions only need to be kept back to the earliest timestamp any currently-running transaction could still need (if no transaction runs longer than, say, one minute, you'd only need the last minute of versions) — though Spanner's support for explicit "snapshot reads" of data as of an arbitrary past time (e.g., "yesterday") implies they may in fact retain data further back than strictly required for snapshot isolation alone.

### 9. The safe-time mechanism: reading locally without reading stale minority data
A second subtlety: a local replica used for a read-only transaction's lookup might itself be a minority Paxos follower that never received a given write at all — not just "slightly behind," but potentially missing the write entirely. If the system naively served "the highest version ≤ timestamp 15" from such a replica, it might return an even-older version than it should, violating external consistency.

**Spanner's fix: safe time.** The leader of each shard's Paxos group is arranged to send out log records to followers in **strictly increasing timestamp order**. Each replica therefore knows, from the timestamp of the last log record it has received from its leader, exactly how current it is. If a read-only transaction asks a replica for data "as of timestamp 15" but that replica has only received log entries up through timestamp 13, **the replica makes the reader wait** until it has caught up to (at least) timestamp 15 before answering. This guarantees a replica never answers a request for a timestamp it isn't yet guaranteed to have fully caught up to — at the cost of occasionally delaying reads.

### 10. Why clocks can't actually be synchronized, and what goes wrong if you pretend they are
Everything in sections 8–9 assumed perfectly synchronized clocks across every machine — which is impossible in practice. **Why it's fundamentally hard:** true time is ultimately defined by a small set of extremely accurate clocks in government laboratories; everyone else only learns the time via some *broadcast* (radio signals like GPS, older protocols like WWVB, or network protocols like NTP), and broadcasts take a variable, imperfectly-known amount of time to arrive. Sources of uncertainty, each contributing real error on the order of milliseconds:
- **Propagation delay uncertainty** — not knowing exactly how far away the GPS satellite (or NTP server) is means not knowing exactly how long its signal took to arrive.
- **Round-trip request/response uncertainty** — if a server asks a time master "what time is it?" and gets back "exactly 12:00" after a one-second round trip, all the server really knows is that the true time was somewhere within that one-second window — it can't tell whether the delay was on the way out or the way back.
- **Local clock drift between synchronizations** — each server only re-syncs with a time master occasionally (e.g., once a minute); between syncs its own local oscillator runs independently and can drift by milliseconds.

**What happens if you ignore this and clocks are simply wrong:**
- **Read-write transactions are unaffected** — they don't use snapshot isolation at all; two-phase locking and 2PC already serialize them correctly regardless of clock accuracy.
- **A read-only transaction whose clock is too fast (timestamp too large):** it asks for data "as of" a time the local replica hasn't reached yet, so (via the safe-time mechanism) it simply waits longer. Correct, but slow — not a correctness bug.
- **A read-only transaction whose clock is too slow (timestamp too small):** this is a genuine **correctness bug**. The multi-version lookup will happily return a version from an hour ago, silently missing recently committed writes it was actually required to see under external consistency. **An inaccurate-but-undetected clock error directly becomes a violation of external consistency.**

### 11. TrueTime: turning clock uncertainty into an honest, usable interval
Rather than pretending a single clock reading is exact, Spanner's **TrueTime** API returns, every time you ask "what time is it," a **pair `[earliest, latest]`** — a guaranteed-correct bound, not a single number. The real time is guaranteed to be ≥ `earliest` and ≤ `latest`; the API makes no claim about where in between it actually lies.

**Infrastructure behind this (per data center):**
- A **GPS receiver** (or, per Wikipedia's coverage of the production system, sometimes atomic clocks as a backup/alternative), physically present in the data center, decodes time broadcasts corrected for satellite-to-receiver propagation delay.
- One or more **"time master" servers** per data center (redundant, in case one fails) query the GPS receiver and answer "what time is it" requests from every other server in the data center.
- Every ordinary Spanner server (client or storage node) periodically (e.g., roughly once a minute) asks a local time master for the current time, and runs its own local clock in between syncs — accumulating drift that TrueTime's uncertainty bound has to account for.

The width of the `[earliest, latest]` interval (often written as `ε`, epsilon) is therefore the sum of propagation-delay uncertainty, round-trip request/response uncertainty, and accumulated local-clock drift since the last sync — and the lecture is explicit that this uncertainty, though "only" milliseconds, directly determines how long certain delays ("safe waits" and, especially, "commit wait") have to be, so it is not something the design can afford to ignore.

### 12. The start rule and the commit-wait rule (Section 4.1.2 of the paper)
Two rules, used together, let Spanner enforce external consistency despite clock uncertainty:

**The start rule — how timestamps get chosen.** A transaction's timestamp must equal the **`latest`** half of a `TT.now()` call (not `earliest`, not some value in between) — i.e., a time that is *guaranteed not to have happened yet* at the moment it's chosen, because the true current time is somewhere between `earliest` and `latest`, and choosing `latest` means you've picked a value at least as large as the truth. A read-only transaction gets this timestamp at its start; a read-write transaction gets it when its coordinator begins the commit process.

**The commit-wait rule — only for read-write transactions.** After the transaction coordinator has collected all the "yes" votes and decided to commit, and has chosen its commit timestamp (via the start rule), it must **delay before actually committing and releasing locks** — it sits in a loop repeatedly calling `TT.now()` until the `earliest` half of the *current* call exceeds the transaction's own chosen timestamp. Only then does it proceed to commit, write the values, and release locks. **What this buys:** by the time commit-wait finishes, the transaction's timestamp is *guaranteed* to be in the past relative to the current real time — not just probably, but guaranteed, because the loop doesn't exit until the system's own honest lower bound on "now" has overtaken the chosen timestamp.

### 13. Worked walkthrough: how the two rules together enforce external consistency
Simplified scenario (one write per transaction, to keep it tractable): T0 and T1 are read-write transactions that both write record X; T2 is a read-only transaction reading X, which starts *after* T1 finishes and must be guaranteed to see T1's write.

- **T0** chooses timestamp 1, commits, writes the database (commit-wait omitted from the walkthrough for brevity, but conceptually the same as T1's below).
- **T1** starts; at the moment it asks for the time (to choose its commit timestamp, per the start rule), `TT.now()` returns `[earliest=1, latest=10]`. By the start rule, T1 must choose the **latest** value, **10**, as its timestamp.
- T1 now enters **commit-wait**: it repeatedly calls `TT.now()` until the returned `earliest` exceeds 10. Eventually it gets back, say, `[earliest=11, latest=20]` — now `earliest` (11) > T1's timestamp (10), so T1 knows its timestamp is guaranteed to be in the past, and it's allowed to actually commit.
- **T2** starts *after* T1 has finished (by assumption). When T2 calls `TT.now()` to pick its own (read-only) timestamp, since real time has moved past 11 already, it gets back an interval whose `earliest` is ≥ 11 — say `[earliest=10, latest=12]` (the `earliest` must be at least 11 since T2 started after T1 finished, i.e. after real time crossed 11). By the start rule, T2 chooses its **latest** value, **12**, as its own timestamp.
- T2 reads X "as of timestamp 12." Since T1 wrote with timestamp 10 (and 10 < 12), and the safe-time mechanism guarantees the replica has caught up through timestamp 12 before answering, T2 correctly sees T1's write.

**Why this is guaranteed, not just lucky in this example.** T1's commit-wait doesn't finish until the system's own current-time lower bound (`earliest`) has passed T1's chosen timestamp — so T1 is only actually considered committed once real time has, provably, moved past its own timestamp. T2, starting afterward, is guaranteed (by the start rule) to choose a timestamp that is at least as large as the current real time at *its* start — which, because T2 starts after T1 finished committing, is necessarily later than the real-time point T1's commit-wait already crossed, which is itself ≥ T1's own timestamp. The chain of inequalities forces T2's timestamp to exceed T1's, and the multi-version snapshot-read machinery then guarantees T2's read sees every write with a lower timestamp — including T1's.

### 14. The two-piece decomposition, restated plainly (the lecture's own summary)
The lecturer explicitly steps back and names two separable ideas:
1. **Snapshot isolation alone** (multi-version storage + timestamp ordering) is sufficient, by itself, to guarantee **serializability** for read-only transactions — this works even without synchronized clocks, as long as *some* consistent timestamp assignment exists.
2. **Snapshot isolation alone does NOT guarantee external consistency** in a distributed system, because different computers are independently choosing timestamps, and nothing stops those timestamps from disagreeing with real time's actual order of events. **External consistency specifically requires TrueTime's synchronized, bounded-uncertainty timestamps plus the commit-wait rule** layered on top of snapshot isolation.

### 15. Honest limitations, stated directly in the lecture
- All of this read-only machinery (snapshot isolation, safe time, TrueTime, commit-wait) applies **only to read-only transactions**. Read-write transactions still pay the full cost of two-phase locking and two-phase commit over Paxos.
- Even read-only transactions can still **block** — due to the safe-time mechanism (waiting for a lagging local replica to catch up) and, for read-write transactions, due to commit-wait itself. The lecturer notes these delays are likely small in practice *as long as* TrueTime's uncertainty bound (`ε`) stays small — which depends on the accuracy of the underlying GPS/clock infrastructure.
- The paper does not specify a garbage-collection policy for old multi-versioned records, so the real storage cost of the whole scheme is not fully characterized by the lecture.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| External consistency | If T1 finishes before T2 starts (real time), T2 must see T1's writes | Stronger, real-time-anchored cousin of serializability; the paper treats it as equivalent to linearizability |
| Shard | A horizontal partition of the keyspace, served by one Paxos group | Enables parallel throughput across independent Paxos instances |
| Paxos group | The set of replicas (one per data center) holding one shard, with its own leader | Same majority-replication machinery as Raft; survives a minority of failed/slow replicas |
| Transaction coordinator | One of the participating Paxos groups, chosen by the client, that makes the final commit/abort call | Itself Paxos-replicated — this is what removes 2PC's classic single-point-of-failure blocking problem |
| Two-phase commit (2PC) over Paxos groups | Standard 2PC, but each "participant" and the coordinator are Paxos-replicated state machines, not single machines | A crashed coordinator's *leader* can be replaced by a peer that already has the logged decision — no indefinite blocking |
| Snapshot isolation | Multi-version storage; each transaction reads data "as of" its own timestamp | Gives read-only transactions serializability without locks, even without synchronized clocks |
| Safe time | A replica delays answering a read until it has received log entries at least up to the requested timestamp | Prevents a lagging local replica from serving stale/incomplete data for a timestamp it hasn't caught up to yet |
| TrueTime / `TT.now()` | Returns `[earliest, latest]`, a guaranteed bound on the true time, not a single value | Converts clock uncertainty into something the protocol can provably reason about |
| ε (epsilon) | The width of the `[earliest, latest]` interval | Directly determines how long safe-wait and commit-wait delays must be |
| Start rule | A transaction's timestamp = the `latest` half of `TT.now()` at start (RO) or at commit-start (RW) | Guarantees the chosen timestamp is ≥ the true current time |
| Commit-wait rule | A read-write transaction delays committing until `TT.now().earliest` > its own timestamp | Guarantees the timestamp is provably in the past before the transaction becomes visible/unlocks |

## Explain it simply (the Feynman test)
Imagine a huge company with offices all over the world, and every office keeps its own copy of the same giant ledger so that local workers don't have to call a far-away office every time they need to check a number. The problem: if one office updates the ledger and a worker in a *different* office checks it right afterward, they need to be guaranteed to see the update — but each office's copy might lag a little, and nobody's wall clock is perfectly in sync with anyone else's (clocks drift; messages about "what time is it" take an unpredictable moment to travel).

Spanner's trick for updates ("read-write transactions") is the boring-but-reliable way: before changing anything that touches more than one office's ledger, it gets every office involved to lock the relevant lines, agree they're all ready, and only then writes the change everywhere — and it makes sure this "everyone agrees" step survives a crash by having each office itself be a small voting team (a Paxos group) instead of one single clerk, so losing one clerk doesn't freeze the whole deal.

The clever trick is for "just looking" ("read-only transactions"), which happen far more often. Instead of calling the far-away office every time, each office keeps a little history of old values with timestamps attached, and answers "what did this say as of time T" instead of "what does this say right now." The hard part is that if nobody's clock is exactly right, "time T" means something slightly different everywhere. Spanner's fix: instead of trusting a clock to say "it is exactly 3:00:00 PM," every clock honestly says "it is somewhere between 3:00:00.000 and 3:00:00.004 PM" — a window, not a point. When you're about to finish an update, you deliberately **wait out that entire window** before telling anyone it's done — like a chef who, instead of guessing when a cake is "exactly" done, waits past the *latest* possible moment the recipe says it could need, just to be safe. That short, deliberate wait is the whole secret: it guarantees that by the time anyone is told "the update is finished," real time has genuinely moved past the update's official timestamp — so anyone who looks afterward, using their own honestly-uncertain clock, is mathematically guaranteed to pick a later timestamp and see the update, without ever needing to call the office that made the change.

## First-principles breakdown

**Claim 1 — "Making the transaction coordinator Paxos-replicated eliminates 2PC's blocking problem."**
1. Plain claim: ordinary 2PC is fragile because the coordinator is one computer; replace that one computer with a replicated group, and the fragility disappears.
2. Ground truths this depends on: (a) the coordinator's *decision* (commit or abort) must itself be durably logged through the same majority-replication mechanism *before* anything irreversible (like releasing locks) happens elsewhere; (b) any newly-elected leader of that Paxos group must be guaranteed, by the same majority-overlap argument from Lecture 6, to have access to that logged decision if one was made.
3. What's empirically grounded vs. assumed: this genuinely eliminates the *single-point-of-failure* blocking problem — a crashed coordinator's leader is replaceable. It does **not** eliminate all blocking: if an entire Paxos group (coordinator or participant) is partitioned away in its minority, the transaction can still stall, just no longer on a *single* machine's fate.
4. Rebuilt plainly: you haven't removed the dependency on "someone remembers the decision" — you've made "someone" a majority-tolerant group instead of an individual, which is the exact same move Raft makes for leader state in general.
5. Boundary condition revealed: this only helps with *crash* failures of the coordinator machine, not with the participants' own locks remaining held during the (now rare, but not eliminated) case where an entire Paxos group is itself unreachable — the lecture doesn't dwell on this, but it follows directly from the majority-overlap reasoning this design reuses.

**Claim 2 — "Commit-wait plus the start rule guarantee external consistency, not merely make it likely."**
1. Plain claim: waiting out the clock's own stated uncertainty window before finishing a commit turns a probabilistic ordering into a provable one.
2. Ground truths it depends on: (a) TrueTime's `[earliest, latest]` bound must actually be a correct, conservative bound — if the real clock error ever exceeds what TrueTime reports, the entire guarantee silently breaks; (b) every machine's clock uncertainty must be bounded by the *same* published `ε`, since the proof chain (section 13 above) relies on comparing one transaction's committed-timestamp-is-in-the-past guarantee against another transaction's chosen-timestamp-is-at-least-now guarantee.
3. What's empirically grounded vs. assumed: the arithmetic of the proof (section 13) is airtight *given* (a) and (b). What's NOT purely logical, and is instead an engineering/operational commitment, is keeping TrueTime's uncertainty bound honest in practice — this requires real infrastructure (GPS receivers, atomic clocks as backup, careful time-master operation) and Google's own later operational history (monitoring for clock-rate anomalies, etc.) to actually hold up in production.
4. Rebuilt plainly: the whole TrueTime mechanism is "if you can't make clocks agree exactly, make clocks that know and admit how wrong they might be, then always wait at least that long" — a disciplined admission of uncertainty standing in for an impossible promise of exactness.
5. Boundary/hidden assumption surfaced: the guarantee is only as strong as the uncertainty-bound infrastructure. If GPS signal is lost and a time master silently falls back to a much worse local oscillator without correspondingly widening its reported `ε`, external consistency would be silently violated without any visible error — the entire safety argument is contingent on `ε` never being underestimated, which is an operational/hardware claim, not a protocol-level one.

## Visual representation

```mermaid
flowchart TB
    subgraph DC1["Data Center 1"]
        X1["Shard X — replica<br/>(leader for X)"]
        Y1["Shard Y — replica"]
    end
    subgraph DC2["Data Center 2"]
        X2["Shard X — replica"]
        Y2["Shard Y — replica<br/>(leader for Y)"]
    end
    subgraph DC3["Data Center 3"]
        X3["Shard X — replica"]
        Y3["Shard Y — replica"]
    end
    Client["Client (web server)"] -->|Read/Write X| X1
    Client -->|Read/Write Y| Y2
    X1 -.Paxos replication.-> X2
    X1 -.Paxos replication.-> X3
    Y2 -.Paxos replication.-> Y1
    Y2 -.Paxos replication.-> Y3
    X1 <-->|"Prepare/Vote (2PC)"| Y2
    Note["X1 or Y2 acts as\nTransaction Coordinator\n(itself Paxos-replicated)"]
    X1 -.-> Note
```

```mermaid
sequenceDiagram
    participant C as Client
    participant XL as X's Paxos Leader
    participant YL as Y's Paxos Leader (Coordinator)
    C->>XL: Read(X) [sets lock]
    XL-->>C: value of X
    C->>YL: Read(Y) [sets lock]
    YL-->>C: value of Y
    Note over C: compute new values
    C->>XL: Write(X, v1, coordinator=YL)
    C->>YL: Write(Y, v2, coordinator=YL)
    XL->>XL: Prepare into Paxos log (majority ack)
    XL-->>YL: Yes vote
    YL->>YL: Prepare into Paxos log (majority ack)
    Note over YL: All votes yes -> choose commit timestamp (start rule)
    YL->>YL: COMMIT-WAIT until TT.now().earliest > timestamp
    YL->>YL: Commit into Paxos log
    YL-->>XL: Commit (timestamp)
    XL->>XL: Commit into Paxos log, apply write, release lock
    YL->>YL: apply write, release lock
    YL-->>C: transaction committed
```

```mermaid
flowchart LR
    subgraph Uncertainty["TrueTime interval width = epsilon"]
        E["earliest"] --- L["latest"]
    end
    Start["T1 chooses timestamp = latest\n(at commit-start)"] --> Wait["Commit-wait loop:\nkeep calling TT.now()"]
    Wait -->|"earliest <= T1's timestamp"| Wait
    Wait -->|"earliest > T1's timestamp"| Commit["T1 safely commits,\nwrites applied, locks released"]
    Commit --> Later["T2 (read-only) starts later,\nchooses its own timestamp = latest of its TT.now()"]
    Later --> Guarantee["T2's timestamp is provably\ngreater than T1's\n-> T2's snapshot read sees T1's write"]
```

## Worked example — built directly in your vault
See [[Lecture13-truetime-commit-wait-worked-example|Lecture 13 — TrueTime Commit-Wait Worked Example]] in `Examples/` — a concrete numeric walkthrough with an explicit epsilon value (ε = 7ms), showing exactly how long a transaction's commit-wait period lasts and why a later read-only transaction is guaranteed to see its write, including what changes if ε doubles.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth, the direct translations are:
1. **If you ever evaluate CockroachDB, YugabyteDB, or Google Cloud Spanner itself for a project**, you now understand exactly what "serializable, externally-/strongly-consistent, geo-distributed SQL" is actually buying you under the hood, and what it costs: CockroachDB's docs explicitly describe a TrueTime-inspired "hybrid logical clock" approach (without Google's GPS/atomic-clock hardware) — read their consistency docs with this lecture's mental model in hand rather than taking "strongly consistent" as a black-box marketing claim.
2. **The next time you design (or review) a two-phase-commit–based distributed transaction in your own stack** (e.g., a Spring-managed JTA transaction spanning two databases, or a Saga-pattern alternative you're choosing instead), explicitly ask: "what happens to this transaction's locks if my coordinator process dies mid-commit?" If the honest answer is "it blocks forever," you've just rediscovered the exact problem Spanner's Paxos-replicated coordinator solves — and you can decide, consciously, whether to accept that risk, add your own coordinator redundancy, or switch to a non-blocking pattern (e.g., Sagas, outbox pattern) instead.
3. **If you ever need to reason about distributed timestamp ordering** (e.g., debugging why two services disagree about which of two near-simultaneous writes "happened first"), remember Spanner's central lesson: don't trust a single clock reading; model and propagate the *uncertainty* around it, and only make an ordering claim once you've conservatively waited out that uncertainty. NTP-synchronized clocks in an ordinary data center are not nearly tight enough for this on their own — this is exactly why Spanner needed purpose-built TrueTime infrastructure.
4. **Practice explaining the difference between serializability and external consistency out loud** — it's a genuinely common interview and design-review distinction (also phrased as linearizability vs. serializability), and this lecture's T1/T2/T3 example (section 7 above) is a ready-made concrete illustration you can reuse to explain why "just read the latest value" quietly breaks correctness.

Checklist for this week:
- [ ] Read Google Cloud's own "TrueTime and external consistency" page (linked below) and map its terms onto this lecture's start rule / commit-wait vocabulary.
- [ ] If your stack uses any database advertised as "globally consistent" or "strongly consistent across regions" (CockroachDB, YugabyteDB, Cloud Spanner, DynamoDB global tables, etc.), look up what clock/consensus mechanism it actually uses underneath and compare it explicitly to TrueTime + Paxos.
- [ ] Trace through, on paper, the worked example in section 13 above with your own chosen numbers for `ε`, to confirm for yourself that the commit-wait inequality chain holds regardless of the specific values.

## What the source doesn't tell you — community perspective (Wikipedia, Hacker News, 2024–2026)
- **Spanner's SQL layer and Cloud productization came later than this lecture's framing suggests.** Per Wikipedia, Spanner's native SQL interface was added and documented in a separate SIGMOD 2017 paper ("Spanner: Becoming a SQL System"), and "Cloud Spanner" became generally available on Google Cloud Platform in 2017 — five years after the original 2012 OSDI paper this lecture is based on. Google's **F1** (the SQL layer for the ads business that motivated Spanner in the first place) is built directly on top of Spanner, replacing a prior custom MySQL variant.
- **TrueTime's hardware has a documented backup path the lecture doesn't dwell on**: per Wikipedia, Spanner makes "heavy use of hardware-assisted clock synchronization using GPS clocks **and atomic clocks**" — the atomic clocks act as a fallback source of accurate time if GPS reception is temporarily lost, which matters operationally even though the lecture's walkthrough focuses on GPS.
- **Practitioners widely treat TrueTime as the one part of Spanner that's genuinely hard to replicate outside Google.** Multiple 2021–2026 Hacker News threads (on AWS's microsecond-accurate Time Sync Service, Meta's open-sourced Precision Time Protocol appliance, and general distributed-systems discussions) converge on the same point: tight clock synchronization is now achievable in practice at the microsecond level using PTP/GPS/atomic-oscillator hardware, but very few organizations outside hyperscalers (Google, AWS, Meta) maintain this infrastructure themselves — which is exactly why CockroachDB deliberately chose a clock-uncertainty-tolerant but *not* GPS-dependent design (hybrid logical clocks) instead of requiring Spanner-grade hardware.
- **A widely-shared Hacker News comment on "Clock synchronization is a nightmare" (Dec 2025) quotes Google's own Cloud Spanner documentation directly** on the edge case the lecture doesn't mention: if two commits end up with the *exact same* timestamp (possible, if rare), Spanner treats them as concurrent with no defined "happens-before" relationship between them — which is consistent with this lecture's claim that external consistency only constrains transactions that don't overlap in time.
- **Why the uncertainty matters economically, not just theoretically**: a 2022 Hacker News comment (on Meta's PTP deployment) lays out the commercial logic the lecture only gestures at — tighter clock accuracy directly shortens commit-wait, which increases per-server transaction throughput, which means needing fewer servers to hit the same throughput target; at Google/Meta's scale, the resulting server-cost savings are large enough to justify building dedicated, expensive timing infrastructure that would be overkill for almost any smaller organization.
- **CockroachDB is the most concrete production lineage the lecture names**, and it remains accurate six years later — CockroachDB's own architecture documentation explicitly credits Spanner as its primary design inspiration while substituting hybrid logical clocks (software-only, no GPS/atomic-clock dependency) for TrueTime, accepting a different (larger, but still bounded) uncertainty window in exchange for not needing Spanner's specialized hardware.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background and the DSA/systems-architect roadmap, this lecture is the natural capstone to the replication material in Lectures 6–10: where Raft and Paxos gave you "how do I replicate a log without split-brain," and Lecture 10's Aurora gave you "how do I decouple storage from compute for a cloud database," Spanner answers "how do I give programmers an actual transaction, with a real commit/abort boundary, across data that's genuinely spread across continents." The clearest bridge to your prior Oracle experience: Oracle RAC's voting-disk quorum (from Lecture 6's commentary) solved *replication's* split-brain; Spanner's Paxos-replicated transaction coordinator (section 5 above) solves *two-phase commit's* blocking problem the same way, by applying the identical majority-replication idea to the coordinator role itself rather than to plain data replication. The open question worth deciding for yourself: for any future system you design that needs cross-shard consistency, will you accept Spanner's cost (real infrastructure investment in tight clock synchronization, plus the engineering discipline of commit-wait) to get true external consistency, or will you choose a weaker, cheaper consistency model (eventual consistency, causal consistency as in later lectures, or application-level reconciliation) because your use case doesn't actually need the real-time guarantee? This lecture gives you the vocabulary to make that trade-off consciously instead of by default.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, the two "neat ideas" the lecture opens with (2PC over Paxos groups; synchronized time for efficient read-only transactions) and why each one is necessary.
- [ ] Be able to draw the read-write transaction's full message flow (reads with locks → choose coordinator → writes with Prepare → votes → commit → release locks) from memory.
- [ ] Be able to explain why "just read the latest value" breaks serializability for read-only transactions, using the T1/T2/T3 example.
- [ ] Be able to state the start rule and the commit-wait rule precisely, and explain in one sentence each why they're both necessary (one alone isn't enough).
- [ ] Review the distinction between serializability (guaranteed by snapshot isolation alone) and external consistency (requires TrueTime + commit-wait on top) until you can explain it without notes.

## Questions / things to decide for your own vault
- Do you want a dedicated "transaction consistency models" cheat-sheet entry (in the course's eventual Cheat Sheet, Step 5b) that lines up serializability, linearizability, external consistency, and the causal/eventual consistency models from later lectures (17–18) side by side once those are done?
- Is it worth building a small script simulating TrueTime's commit-wait under different epsilon values to empirically see the throughput-vs-epsilon tradeoff the Hacker News community-perspective section describes? Flagged here as optional — not built in this pass (the Examples note gives one concrete numeric walkthrough instead).

## Practice
- Exercises: [[Lecture 13 - Exercises]] · Answers: [[Lecture 13 - Exercises - Answers]]
- Quiz: [[Lecture 13 - Quiz]] · Answers: [[Lecture 13 - Quiz - Answers]]
- First-principles assignments: [[Lecture 13 - First-Principles Assignments]] · Answers: [[Lecture 13 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture13` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Spanner (database) — Wikipedia](https://en.wikipedia.org/wiki/Spanner_(database)) — used throughout the community-perspective section: SQL/Cloud Spanner productization history, F1, GPS+atomic-clock hardware detail
- [Cloud Spanner: TrueTime and external consistency — Google Cloud docs](https://cloud.google.com/spanner/docs/true-time-external-consistency) — Google's own current explanation of TrueTime, referenced repeatedly across the Hacker News threads cited below
- [Hacker News: "Clock synchronization is a nightmare" discussion (Dec 2025)](https://news.ycombinator.com/item?id=46407300) — the same-timestamp "no happens-before relationship" edge case, quoted directly from Spanner's docs
- [Hacker News: "How Precision Time Protocol is being deployed at Meta" discussion (2022)](https://news.ycombinator.com/item?id=33696446) — the economic logic connecting clock accuracy to commit-wait length to server cost
- [Hacker News: "Amazon Time Sync Service now supports microsecond-accurate time" discussion (2023)](https://news.ycombinator.com/item?id=38306541) — practitioner commentary comparing PTP-based time sync to TrueTime

## Footnotes
[^1]: Corbett, James C.; Dean, Jeffrey; Epstein, Michael; et al. (2012). "Spanner: Google's Globally-Distributed Database." 10th USENIX Symposium on Operating Systems Design and Implementation (OSDI'12). http://static.googleusercontent.com/external_content/untrusted_dlcp/research.google.com/en//archive/spanner-osdi2012.pdf — the paper this lecture is based on; source of Tables 3 and 6 (latency figures) and Section 4.1.2 (start rule and commit-wait rule), referenced directly in the lecture.
[^2]: Shute, Jeffrey; Oancea, Mircea; Ellner, Stephan; et al. (2012). "F1 — the Fault-Tolerant Distributed RDBMS Supporting Google's Ad Business." SIGMOD — cited via Wikipedia as the paper describing F1, the SQL layer built on top of Spanner for the exact advertising workload that motivated Spanner's original design.
[^3]: "Spanner: Becoming a SQL System." SIGMOD 2017. https://dl.acm.org/citation.cfm?id=3056103 — cited via Wikipedia as the source for Spanner's later SQL-interface history and 2017 Cloud Spanner launch.

## Claude's pick — what I'd flag as most important
- The **two-piece decomposition in section 14** is the single most important idea to retain: snapshot isolation alone gives you serializability for free (even with bad clocks); it's specifically the **combination** of synchronized TrueTime timestamps **and** the commit-wait rule that upgrades that to external consistency. Conflating these two pieces is the most common way to misremember this lecture.
- The **commit-wait rule itself** (section 12–13) is a genuinely elegant engineering pattern worth recognizing anywhere a system needs to convert "I don't know exactly when X happened" into "I can prove X happened before now" — deliberately waiting out a known uncertainty bound, rather than trying to eliminate the uncertainty.
- The lecture's own framing that **Spanner's coordinator fix for 2PC blocking is "a really big deal"** is worth taking seriously — it's the specific insight that made wide-area ACID transactions practically deployable at all, after decades of 2PC being considered too fragile for large-scale production use.

## Related
- Previous: [[Lecture 12 - Distributed Transactions]]
- Next: [[Lecture 14 - Optimistic Concurrency Control]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
