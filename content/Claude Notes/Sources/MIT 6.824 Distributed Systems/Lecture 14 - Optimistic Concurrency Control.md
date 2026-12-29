---
title: "Lecture 14 — Optimistic Concurrency Control"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 14
tags: [book-notes, distributed-systems, transactions, rdma, occ, farm, mit-6824]
status: done
---

# Lecture 14 — Optimistic Concurrency Control

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Tappan Morris (MIT CSAIL). Lecture 14: "Optimistic Concurrency Control." Source: YouTube, `https://www.youtube.com/watch?v=Cw6Nj2evjSs` (fetched via auto-generated transcript, full 1:22:35 lecture, 10 Apr 2020). Course site: https://pdos.csail.mit.edu/6.824/. The lecture covers the FaRM ("Fast Remote Memory") research system, based on Dragojević, Narayanan, Nishtala, Castro, "No compromises: distributed transactions with consistency, availability, and performance," SOSP 2015 (with the RDMA/kernel-bypass architecture itself first described in the same authors' earlier NSDI 2014 paper, "FaRM: Fast Remote Memory," referenced in the lecture as "a slightly earlier paper by the same authors").

> [!summary] One-line takeaway
> FaRM gets ~100x Spanner's performance (58 microseconds vs. 10-100 milliseconds per transaction) by giving up geographic replication and leaning on RDMA NICs to let clients read data directly out of server memory with no server-CPU involvement at all — a trick that is only possible because FaRM commits to **optimistic concurrency control** (read without locking, buffer writes, validate before committing) instead of the locking schemes every earlier system in the course used.

## Why this matters
This is the last lecture in the course's sequence on transactions, replication, and sharding (Lectures 12-14), and it closes that arc by showing a system that makes almost the opposite bet from Spanner (Lecture 13): instead of optimizing for correctness across geographically distant data centers, FaRM assumes everything is in one data center and spends its entire design budget shaving every possible nanosecond off the local-area read/write path. The mechanism that makes this possible — optimistic concurrency control (OCC) — is a second, fundamentally different answer to "how do I let multiple transactions touch the same data safely" from the pessimistic (lock-based) schemes used by every prior system in the course (2PC+locking, Spanner's MVCC+2PL). Understanding *why* RDMA forces FaRM into OCC, and not the other way around, is the single most important causal chain in this lecture.

## Direct quotes from the source
> [!quote] On what differs from Spanner
> "spanner and farm target different bottlenecks... the main bottleneck the people worried about [in Spanner] is the speed of light and network delays between data centers whereas in farm the main bottleneck that the design is worried about is CPU time on the servers because they kind of wished away the speed of light and network delays by putting all the replicas in the same data center."

> [!quote] On the performance gap
> "farm can do a simple transaction in 58 microseconds... versus [the] 10 [to] 100 milliseconds that spanner takes... that's about a hundred times faster than spanner."

> [!quote] On why one-sided RDMA alone can't do transactions
> "all the protocols we've seen so far for doing transactions [and] replication require active participation by the server software... it's not clear how you could do that with RDMA... without some clever thought, [pure] one-sided RDMA doesn't seem to be immediately compatible with transactions and replication."

> [!quote] On what OCC actually is
> "in an optimistic scheme you can... read without locking... you don't directly write the data [either], instead you buffer writes locally... and then when the transaction finally finishes... there's a validation stage in which the transaction processing system tries to figure out [whether] the actual reads [and] writes you did were consistent with serializability... if the validation doesn't succeed... you abort."

> [!quote] On the locking primitive at the heart of the commit protocol
> "the primary actually uses an atomic instruction, a compare-and-swap instruction, in order to both check the version number and lock, and set the lock bit on that version number as an atomic operation — and this is the reason why the lock bit has to be in the high bits of the version number, so that a single instruction can do a compare-and-swap on the version number and the lock bit."

> [!quote] On the tradeoff, stated plainly at the end
> "optimistic concurrency control really works best if there's relatively few conflicts — if there's conflicts all the time then transactions will have to abort... [FaRM] was viewed at the time, and still, as just a very surprisingly high-speed implementation of distributed transactions... [but] the hardware involved is a little bit exotic."

## The chapter in full (so you never need to go back to the source)

### 1. Why FaRM exists, and how it differs from Spanner
FaRM is the last paper in the course's transactions/replication/sharding arc, and it is explicitly a **research prototype**, not a deployed production system like Spanner. Both systems replicate data and use a variant of two-phase commit for transactions, so at a glance they look similar — but they are solving different problems:
- **Spanner's bottleneck**: speed of light between geographically distant data centers (east coast/west coast). Its main innovation (synchronized clocks / TrueTime) exists specifically to make read-only transactions cheap despite that geographic spread. Read/write transactions cost **10-100 milliseconds**.
- **FaRM's bottleneck**: FaRM "wishes away" the speed-of-light problem entirely by assuming **all replicas live in the same data center** — it has no answer to "what if an entire data center goes down," only to individual server crashes or a whole-data-center power failure (from which it can recover, not survive without interruption). With geographic distance off the table, the only bottlenecks left are **CPU time and network overhead on the servers themselves**, and FaRM's entire design is organized around eliminating those. The payoff: a read/write transaction in **58 microseconds** (Figure 7 / Section 6.3 of the paper) — roughly **100x faster** than Spanner.
- The high-level architectural setup should look familiar from earlier lectures: a **configuration manager** (built on **ZooKeeper**, per the paper, though this is not the lecture's focus) decides which server is the primary and which is the backup for each shard, the same role played by GFS's master or VMware FT's test-and-set server in earlier lectures.

### 2. System design and goals
- **Sharding**: data is split by key across many primary-backup pairs — in the paper's experiments, 45-90 shards. As long as different transactions mostly touch different shards, this gives an essentially free ~90x throughput multiplier, since independent shards can be processed fully in parallel.
- **Primary-backup replication, not majority voting**: every shard has a primary and one or more backups, and **every replica is updated on every write** (not a majority-based scheme like Raft). Reads always go to the primary. This means a shard with `F+1` replicas tolerates `F` failures, but critically — **only one live replica is required for a shard to stay available, not a majority**. This is a deliberate, weaker-sounding guarantee than Raft's, chosen because FaRM doesn't need majority voting's split-brain protection in a single data center with a trusted configuration manager.
- **Transaction clients double as 2PC coordinators**: transaction code runs as a client (in the paper's experiments, actually co-located on the same machines as the storage servers, though conceptually it's easiest to think of clients as separate). Each client both reads/writes the sharded data *and* acts as the transaction coordinator for its own transactions' two-phase commit.
- **The ingredients of FaRM's performance**, introduced here and expanded through the rest of the lecture: (1) sharding (just covered), (2) keeping all data in RAM rather than on disk, (3) a non-volatile-RAM scheme so RAM survives power failures without the cost of disk persistence, and (4) RDMA NICs that let clients read/write server memory directly, bypassing server software entirely.

### 3. The NVRAM scheme
FaRM stores **all data in RAM** — never on disk — because RAM is dramatically faster than any form of persistent storage: a write to RAM takes about **200 nanoseconds**, versus about **100 microseconds** for a solid-state drive and **10 milliseconds** for a spinning hard drive (many orders of magnitude difference). The problem: RAM loses its contents on a power failure, and simply writing to multiple replicas' RAM isn't enough, because a **site-wide power failure destroys all replicas simultaneously**, violating the assumption that replica failures are independent.

FaRM's fix is a physical, not purely software, trick:
1. Every server rack has a **battery** wired into the power supply, so the batteries automatically take over the instant main power fails, keeping machines running — but only for a limited window (the lecture suggests on the order of 10 minutes).
2. The battery system **alerts all servers** the moment it detects the main power has failed (via an interrupt/message), effectively saying "you have a few minutes before the battery dies too."
3. Each server's software immediately **stops all FaRM processing** and **copies its entire RAM contents to a local solid-state drive**, which can take a couple of minutes.
4. Once the copy is done, the machine **shuts itself down**.
5. When power is restored, every machine **reboots, reads its saved memory image off the SSD, and restores it into RAM** — recovering its persistent state with no data lost to the power failure.

Net effect: FaRM gets ordinary volatile RAM to behave like non-volatile storage, specifically for the power-failure case, while keeping the 200ns RAM-write speed for all normal operation (no per-write disk persistence at all, unlike a Raft implementation that persists every log entry to disk). **This scheme only helps with power failures** — it does nothing for a crash caused by a hardware fault or a software bug, since those crashes reboot the machine and lose RAM without ever triggering the battery-alert sequence. That's precisely why FaRM *also* keeps full replicas of every shard: NVRAM and replication cover two different, non-overlapping failure modes. Once NVRAM eliminates persistence/disk writes as a bottleneck, the only remaining bottlenecks are the **network** and the **CPU** — which the rest of the lecture is about.

### 4. Traditional network stacks (the baseline FaRM is reacting against)
Before explaining FaRM's networking tricks, the lecture lays out why conventional RPC is slow. A conventional send path: application (user space) → system call into the kernel → socket-layer buffering (a data copy) → full TCP/IP protocol stack (retransmission, sequence numbers, checksums, flow control) → network interface card (NIC) registers configured by a kernel driver → DMA queues moving packets into/out of host memory → bits on the wire. The receive path is the mirror image, ending with the application making another system call to copy data out of kernel buffers into user space.

This is a **lot** of software and CPU-expensive operations (system calls, interrupts, data copies) per message. The practical ceiling this produces is only a **few hundred thousand RPCs per second** — which sounds like a lot, but is orders of magnitude below what the underlying wire (commonly 10 gigabits/second) could physically carry if software weren't the bottleneck. Small, frequent database-style messages are exactly the workload this architecture handles worst.

### 5. Kernel bypass
FaRM's first trick: have the kernel configure the hardware's protection machinery once, then let the **application talk directly to the NIC's registers**, with the NIC **DMA'ing data directly into/out of application memory** — no system calls, no interrupts, no kernel code in the path at all for ordinary sends/receives. The application itself has to take over everything TCP used to do for it (checksums, retransmission, etc., if it wants those properties).
- This requires kernel modification to support delegating hardware access safely to user-space applications (already present in Linux; the lecturer was unsure about Windows, which is what FaRM actually ran on).
- Modern NICs support **multiple independent queues**, so several applications can each get their own kernel-bypass access to the same physical NIC without interfering with each other.
- A real toolkit for doing this yourself exists: **DPDK** (Data Plane Development Kit).

### 6. One-sided RDMA operations
The second, more exotic trick: **RDMA** (Remote Direct Memory Access) NICs. Both communicating machines need special RDMA-capable NICs, connected (in practice) through a switch that lets any server talk to any server. An application on a source host can send a special, low-level message through its RDMA NIC that tells the **remote** NIC to directly read or write some bytes (typically a cache line) of a specific address in a target application's memory — and this read/write is executed **entirely in the remote NIC's own firmware/hardware**. The remote application's CPU is never interrupted and never even knows the operation happened; the result is sent back to the source application's own incoming queue.

Key properties:
- This is called **one-sided RDMA**: one side (the initiator) does all the work; the other side's software is completely passive and uninvolved.
- Despite bypassing TCP, RDMA NICs run their own **reliable, sequenced protocol** (not TCP, but providing similar guarantees — retransmission on loss, in-order delivery, explicit success/failure acknowledgment) implemented in the NIC hardware itself.
- RDMA only works within a **local network** — it is not designed to tolerate the latencies or failure modes of a wide-area link between distant data centers (part of why FaRM doesn't attempt geographic replication).
- Performance: **~10 million small RDMA reads/writes per second**, with roughly **5 microseconds** latency per one-sided read or write — far faster than any TCP-based RPC, though still slower than touching your own local memory.
- FaRM also uses RDMA *writes* for a second purpose beyond raw read/write: **appending a message to an incoming message queue or log in the target's memory**. Since there's no interrupt mechanism, the receiving side has no way to be "notified" — instead, the destination **polls** its queues periodically to notice new arrivals. This message-queue/log-append usage (not raw read/write) is how FaRM actually implements its RPC-like and transaction-log communication over RDMA, and these queues/logs are themselves stored in memory that gets protected by the NVRAM scheme described above.

### 7. Why pure one-sided RDMA cannot, by itself, support transactions
This is the pivotal design tension the lecture builds to: could FaRM implement a fully transactional, sharded, replicated database using **only** one-sided RDMA reads and writes, never sending a message that server software has to interpret? The lecture poses this explicitly as "worth thinking about," and answers it with a clear **no**, for a specific reason: every transaction/replication protocol covered earlier in the course (two-phase commit with locking, Spanner's version-tracking) requires the **server's own software to actively participate** — deciding whether a record is currently locked, finding the latest committed version among several in-flight versions, distinguishing committed data from tentatively-written-but-not-yet-committed data. None of that decision-making can happen if the "server" is just inert memory being poked by a remote NIC's firmware; there's no software there to ask.

So FaRM compromises: it **does** use pure one-sided RDMA for **reads** (letting a client fetch data directly out of a primary's memory at 5-microsecond, zero-CPU cost), but it is **not able to use one-sided RDMA writes to modify data** — writes have to go through a path where the target server's own software is involved, precisely so the server can do the bookkeeping (locking, version-checking) that one-sided RDMA alone cannot express.

### 8. Optimistic concurrency control (OCC) — the trick that reconciles RDMA with transactions
FaRM's answer to "how do I get fast RDMA reads *and* transactional writes" is to use **optimistic concurrency control** instead of a locking (**pessimistic**) scheme. The lecture's clean two-category framing of concurrency control, now made concrete:
- **Pessimistic schemes (e.g. two-phase locking, used by every earlier system in the course)**: before touching any data at all, a transaction must **acquire a lock** and **hold it for the transaction's entire duration**, releasing it only on commit or abort. If two transactions conflict, one must **block and wait**. This requires an active lock manager tracking ownership on every read — exactly the kind of server-side bookkeeping Section 7 showed is incompatible with pure one-sided RDMA reads.
- **Optimistic schemes (what FaRM uses)**: a transaction can **read without acquiring any lock at all** — it doesn't yet know whether it's "allowed" to read the data or whether someone else is mid-write; it just reads whatever is there. Writes are **buffered locally on the client**, not sent to the server at all, until the transaction is ready to commit. At commit time, a **validation** stage checks whether the reads and writes actually taken were consistent with **serializability** — i.e., did anyone else modify the data between when this transaction read it and when it's trying to commit? If validation finds a conflict, the transaction **aborts** (there is no blocking/waiting option here — by the time you detect the conflict, you've already computed using possibly-stale data, so the computation itself is "poisoned" and must be redone, not paused). If validation succeeds, the transaction **commits**.
- This design was **forced by RDMA**, not chosen independently: FaRM needs OCC specifically because it wants reads to go through blazing-fast one-sided RDMA, and that's only safe if you're willing to double-check later (validate) rather than ask permission first (lock).
- The interesting engineering problem OCC raises — and the one the rest of the lecture actually solves — is: **how does validation actually detect that someone else modified the data while you were using it?**

### 9. FaRM's transaction API
FaRM is a research prototype with a deliberately minimal API (no SQL, no joins — described in the lecture as closer in spirit to a NoSQL store, but with transactions):
- `TX_CREATE` — begin a new transaction.
- `TX_READ(oid)` — given an object ID, fetch and return a local copy of the object (this is the call that, under the hood, uses one-sided RDMA against the relevant primary).
- `TX_WRITE(oid, new_value)` — update an object; this only **buffers** the new value locally on the client. Nothing is sent to any server until commit.
- `TX_COMMIT()` — runs the full commit protocol (Figure 4 of the paper: a variant of two-phase commit that also implements OCC's validation), and returns a boolean indicating whether the transaction actually committed or was aborted.
- **Object IDs are compound**: a *region number* (all server memory is divided into regions; the ZooKeeper-backed configuration manager tracks which servers currently replicate which region as primary/backup) plus a raw *memory address* within that region. The client looks up the current primary/backup for a region number in a local table, then hands the address directly to its RDMA NIC to fetch the object.
- An open question the lecturer raised but couldn't answer from the paper: does FaRM use **exponential backoff** on retrying aborted transactions (to avoid repeated pile-up collisions under contention, exactly as Raft uses randomized timeouts to avoid repeated split votes)? The lecturer didn't recall the paper specifying this, but noted it would make obvious sense.

### 10. Server memory structure
Every object stored on a server has a fixed, compact header-plus-data layout:
- A **version number** (most of the header's bits).
- A **lock flag**, stored in the **single high bit** of that same version field — deliberately co-located with the version number rather than as a separate field.
- The actual **object data**.
Every time an object is modified, its version number is incremented. The lock bit and version number sharing one word is not an accident: it lets the server do a **single atomic compare-and-swap (CAS)** instruction that checks the version number *and* sets the lock bit together, with no window for a race between "check" and "set." This atomicity is essential because a primary is multi-threaded/multi-core, and several incoming transactions (on different cores) might try to lock the same object at almost the same instant.

In addition to the object regions, every server keeps **N-1 message/log queues** — one per other server in the system, into which other machines' RDMA writes append entries — giving an **N²** total set of queues across the whole cluster. These serve two related purposes: an **incoming log** per other server (apparently meant to be durable/non-volatile, since this is where transaction-commit records live) and, separately, a more general **RPC-like incoming message queue** per other server. Since RDMA writes don't interrupt anyone, each server periodically **polls** its own queues to notice newly arrived entries.

### 11. The OCC commit protocol (Figure 4) — concurrency control first, replication folded in later
The protocol has three logical phases. The lecture walks through it focusing first purely on the **concurrency control** aspect (ignoring, for now, that the same mechanism also handles replication for fault tolerance):

**Phase 1 — Execute.** The transaction, running on client/coordinator C, issues its `TX_READ`s using **one-sided RDMA reads** straight against the relevant primaries' memory — no server software involved, ~5 microseconds each. Critically, a read captures not just the value but also the object's **current version number**, since that version number is what validation will later compare against. `TX_WRITE`s are purely local buffering at this stage — nothing is sent anywhere yet.

**Phase 2 — Commit, Lock sub-phase.** When the client calls `TX_COMMIT`, the client itself (acting as transaction coordinator) sends a **LOCK message**, via an RDMA-write append to the relevant primary's incoming log, for every object the transaction wrote: `{object ID, version number originally read, new value}`. Each primary's software polls its log, finds the new lock entry, and processes it as an **atomic compare-and-swap** against the object's combined lock-bit+version header:
- If the object is **already locked** → reply **NO** immediately. There is no blocking or waiting for the lock to free up — a busy object is an instant rejection, which is part of why FaRM never deadlocks but also why high contention directly costs throughput (every collision is a wasted, aborted transaction, not a queued one).
- Else, if the version number the client originally read **no longer matches** the object's current version → reply **NO** (someone else committed a change to this object between this transaction's read and its attempted commit — exactly the conflict OCC exists to catch).
- Else (lock free, version unchanged) → **set the lock bit** (as part of the same atomic CAS) and reply **YES**.

**Phase 2 continued — coordinator decision.** The coordinator waits for a lock-phase response from every primary involved. If **any** primary said NO, the coordinator **aborts the whole transaction** and tells every involved primary to release the lock it may have set. If **all** primaries said YES, the coordinator decides to **commit**, and appends a **COMMIT-PRIMARY** log record to each primary (again via RDMA-write). The coordinator can report success back to the client as soon as it gets the **hardware-level RDMA acknowledgment** from even a *single* primary's append — it does **not** need to wait for the primary's software to actually process that commit record. Later, once the coordinator knows every primary is aware the transaction committed, it tells them all they may discard the transaction's log entries.

**Phase 3 — primaries apply the commit.** Each primary's polling loop eventually notices the COMMIT-PRIMARY record for an object it had locked: it writes in the new buffered value, **increments the version number**, and **clears the lock bit** — all together exposing the new, committed value to any future transaction that reads it.

> [!note] A genuine gap the lecture ran out of time on — the backup/replication half of Figure 4
> The lecturer explicitly mentions (around 57:30) a **COMMIT-BACKUP** record, distinct from COMMIT-PRIMARY, that is part of the same commit protocol and handles propagating the write to **backup** replicas for fault tolerance — but says "I'm skipping over validate [and] didn't commit backup for now, I'll talk about those later" and the surviving lecture never circles back to re-explain COMMIT-BACKUP in the same detail before the lecture ends. **This paragraph is therefore reconstructed from the FaRM paper itself (Dragojević et al., SOSP 2015, Figure 4), not from the lecture transcript**: the coordinator also appends write records to each object's backup replica(s) (not just the primary) during the lock/commit phases, and a backup applies its copy of the write once it sees the corresponding COMMIT-BACKUP record, mirroring the primary's own COMMIT-PRIMARY handling — this is what lets a backup take over serving a shard if its primary crashes, without that backup needing to re-derive state from anywhere else.

### 12. Worked example 1 — two transactions racing to increment the same object
Setup: `X` starts at 0; transactions T1 and T2 each just want to increment X by one. Since FaRM guarantees **serializability**, any correct outcome must be explainable as *some* one-at-a-time ordering of T1 and T2 (or one/both aborting). The only legal final states are: both commit in some order (`X=2`, both `TX_COMMIT` return true), exactly one commits (`X=1`, one true/one false), or both abort (`X=0`, both false). `X=1` with **both** reporting success would be the one *illegal* outcome (that would mean two increments happened but only one stuck — a lost update).

The lecture traces three timings:
1. **Perfectly simultaneous reads and lock messages.** Both transactions read `X=0` at the same instant and send identical-looking LOCK messages (same version number, same intended new value) to the same primary. Since the primary's CAS is atomic, exactly one of the two lock requests "wins" the race (sees the lock bit unset, sets it, returns YES); the other finds the lock already set and gets NO. The winner commits (primary applies, increments version, clears lock); the loser aborts. Result: `X=1`, one `true`/one `false` — legal.
2. **T2 reads first but T1 finishes its entire commit before T2 even sends its lock message.** T2's lock message arrives at the primary *after* T1's COMMIT-PRIMARY has already incremented the version number. The lock bit itself is clear by then (T1's commit cleared it), so T2's lock check passes the "is it locked" test — but fails the **version-number** check, since the version has moved on since T2's original read. T2's lock request is rejected; T2 aborts. Result: `X=1` again — legal, same shape as case 1 but caught by the version check rather than the lock-bit check.
3. **T2 reads after T1 has already fully committed.** T2's `TX_READ` itself sees the *already-updated* version and value (since T1 committed before T2 even read), so T2's subsequent lock message carries the up-to-date version number and passes validation cleanly. T2 commits too. Result: `X=2`, both `true` — also legal, since this is simply the fully-serial "T1 then T2" ordering with no overlap at all.

The underlying intuition the lecture draws out: **if nothing else touched an object between when a transaction read it and when it tries to commit, the version number (and lock state) it sees at commit time will be identical to what it saw at read time; if something did touch it, the version number (or lock bit) will have changed** — and that comparison is the entire mechanism by which OCC detects (and only then reacts to) conflicting concurrent access.

### 13. The validate optimization, and worked example 2 — the x/y serializability stress test
**Why validate exists.** The full lock-phase machinery (an RDMA-write log append, the primary's software actually polling and processing it, a reply) is comparatively expensive. But an object a transaction only **read** — never wrote — doesn't need any of that: there's nothing to "lock" for a pure read, since nothing is being changed. FaRM's optimization: for read-only objects, the coordinator's commit-time check is instead a **validate** message, which is itself just a **one-sided RDMA read** of the object's header (version + lock bit) — no server software involvement at all, same ~5-microsecond cost as the original read. It succeeds if the version number is unchanged *and* the lock bit is clear; otherwise the transaction aborts. For a transaction that is **entirely read-only**, this means *no lock phase and no commit phase at all* — just one-sided RDMA reads for the reads, and one-sided RDMA re-reads for the validates. Pure read-only transactions therefore cost essentially nothing in server CPU.

**The test case.** `x = y = 0`. T1: *if x == 0, set y = 1*. T2: *if y == 0, set x = 1*. This is a classic serializability stress test (a write-skew-shaped anomaly check): any serial execution gives exactly one of three legal outcomes — "T1 then T2" → `y=1, x=0` (T2's check of `y` now fails, so it does nothing); "T2 then T1" → `x=1, y=0` (symmetric); or both abort → `x=0, y=0`. The outcome `x=1 AND y=1` is **illegal** — no serial ordering of these two statements can ever produce it, so a correct system must never let it happen.

Two interleavings are traced:
1. **Both execute essentially simultaneously** (both read before either locks/validates). T1 read `x` (and must therefore lock/validate `x` at commit, since it only read `x` but *wrote* `y`); T2 read `y` similarly. At commit time, T1 **validates x** (read-only check) while T2 **validates y** (read-only check) — but by then, each has also sent a lock message for the object it's *writing* (`y` for T1, `x` for T2), and those lock messages set the lock bit on `y` and `x` respectively. So when T1 goes to validate `x`, it finds `x`'s lock bit **set** (by T2's lock message) and aborts; symmetrically T2's validate of `y` finds `y`'s lock bit set (by T1's lock message) and also aborts. Result: **both abort**, `x=0, y=0` — one of the three legal outcomes.
2. **T1 is slightly faster and fully commits before T2's validate.** T1's lock-and-commit of `y` goes through cleanly (nobody else touched `y`), setting `y=1`. T2's validate of `y` (which it only read) now either sees `y`'s lock bit still set (if it races in before T1's commit clears it) or sees a changed version number (if it checks after T1's commit) — either way, T2's validation fails and T2 **aborts**. Result: T1 commits (`y=1`), T2 aborts (`x` stays 0) — exactly the "T1 then T2" legal outcome, correctly reproduced even though the mechanism underneath (a cheap one-sided-read validate) is much lighter-weight than a full lock-phase round trip.

Both interleavings land on a legal outcome — demonstrating that the validate optimization, despite skipping the full lock machinery, still preserves exactly the same serializability guarantee as the heavier lock-based path, because it's checking the identical signal (has the version/lock state changed since I first looked).

### 14. The payoff and the acknowledged downsides
Pulling the whole design back together: FaRM's reads are extremely fast because they go through one-sided RDMA and are **only checked for correctness later**, at commit time — not because reads are inherently cheap in general, but because OCC specifically defers the cost of correctness-checking to a single, late validation step instead of paying it up front with locks on every access. The lecture closes by naming the downsides plainly, without hedging:
- **OCC performs best only when conflicts are rare.** If many transactions contend for the same data, they will abort repeatedly, wasting the work already done — a direct cost that pessimistic/locking schemes don't pay (they make a conflicting transaction wait instead of redo).
- FaRM's other restrictions (all data must fit in RAM; all replicas must be in the same data center) are real constraints, not incidental ones — they are the price of the specialized hardware (NVRAM scheme, RDMA NICs) the whole design depends on.
- As of this 2020 lecture, that specialized RDMA hardware was "not particularly pervasive," though the lecturer predicted (correctly, per the community-perspective section below) that it would become much more common in data centers over time.
- Even with those caveats, FaRM was — and the lecture states, still is — viewed as a genuinely surprising result: **~100x faster than any system in production use at the time** for distributed transactions.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| FaRM | Research prototype distributed transaction system from Microsoft Research | Demonstrates OCC + RDMA can deliver ~100x Spanner's transaction latency within one data center |
| RDMA (one-sided) | Remote NIC firmware reads/writes a target's memory with zero involvement from the target's CPU/software | Enables ~5-microsecond, server-CPU-free reads — the whole reason FaRM needs OCC |
| Kernel bypass | Application talks directly to NIC hardware, no syscalls/interrupts/kernel code in the data path | Removes most of conventional networking's CPU overhead |
| NVRAM scheme | Battery + power-fail alert + RAM→SSD dump + reboot-restore | Makes RAM survive power failures without paying per-write disk-persistence cost |
| Pessimistic concurrency control | Acquire a lock before touching data; hold it for the whole transaction; conflicting transactions block | What every earlier system in the course used; incompatible with pure one-sided RDMA reads |
| Optimistic concurrency control (OCC) | Read without locking; buffer writes; validate (check for conflicts) only at commit time; abort on conflict | The mechanism that makes RDMA-speed reads compatible with transactional correctness |
| Version number + lock bit | Packed into one header word so a single atomic CAS can check-and-set both | The actual primitive that detects "did someone else touch this since I read it" |
| Lock phase | Coordinator appends a LOCK message per written object; primary CAS-checks version+lock, replies yes/no, never blocks | Detects write-write and write-after-read conflicts for objects the transaction modified |
| Validate | One-sided RDMA re-read of an object's header to re-check version+lock, for objects only read | Much cheaper substitute for the lock phase on read-only objects |
| COMMIT-PRIMARY / COMMIT-BACKUP | Log records telling a primary (or backup) to actually apply a previously-locked write | Final phase that makes a validated/locked write durable and visible |
| Serializability | Any execution must be equivalent to *some* one-at-a-time ordering of the transactions | The correctness property OCC's validation step exists to preserve |

## Explain it simply (the Feynman test)
Imagine a shared whiteboard in an office, and two coworkers who each want to change a number written on it. The **old-fashioned way** (pessimistic locking): before touching the whiteboard at all, you have to go find the office key-holder, ask for the "whiteboard key," and hold onto it — nobody else can even *look* at the number until you give the key back. That's safe, but slow, and if you forget to give the key back, everyone else just waits.

FaRM does something much bolder: you just walk up and **read the number off the whiteboard whenever you want, no asking permission** — and you jot down what you read on your own notepad along with a little "revision count" written in the corner of the whiteboard (every time someone changes the number, they bump the revision count by one). You go off and decide what you want to change it to, writing *that* only on your own notepad too — not on the whiteboard yet. Only when you're totally ready to commit do you walk back up to the whiteboard and check: **is the revision count still the same number I saw when I first looked?** If yes, nobody touched it since you looked — go ahead and write your new number, bumping the revision count again. If no — somebody changed it while you were deciding — you throw away your plan and start over, because your decision was based on a number that's no longer true.

The reason FaRM does it this way, instead of the key-holder way, is that **checking a revision count is something you can do by yourself, instantly, without bothering anyone** — but *holding a key* requires a key-holder who has to actively manage who has it. FaRM's special networking hardware (RDMA) lets you read the whiteboard's number and revision count directly, at a glance, with nobody else's involvement at all — but it gives you no way to "ask for a key," because there's no one there to ask. So FaRM is forced into the "check later" strategy (optimistic) instead of the "ask first" strategy (pessimistic), purely because of what its hardware can and can't do.

## First-principles breakdown

**Claim 1 — "FaRM is forced into optimistic concurrency control by its choice of hardware, not by a free design preference."**
1. Strip the framing: this isn't "FaRM engineers happened to like OCC more" — it's a hard technical dependency.
2. Ground truths it depends on: (a) one-sided RDMA, by construction, executes entirely in the remote NIC's firmware with zero participation from the remote application's software; (b) pessimistic locking fundamentally requires *some* active software on the data-holding side to track lock ownership, check for existing locks, and release them — there is nowhere for that bookkeeping to live if the "server side" of an operation is literally just a NIC reading/writing a byte range; (c) therefore any locking scheme is structurally incompatible with pure one-sided RDMA, independent of how FaRM's designers might have preferred to build it.
3. What's empirically grounded vs. assumed: the "no software involvement" property of one-sided RDMA is a hardware fact, verifiable from RDMA's own specification, not an assertion from this lecture. The *conclusion* that this rules out locking "for now" is explicitly hedged by the lecturer himself ("I'm being a little tentative... I suspect with more clever RDMA NICs that could support a wider range of operations like atomic test-and-set, you might someday be able to do a locking scheme with pure one-sided RDMA") — meaning this is a limitation of *today's* RDMA primitives, not a law of networking.
4. Rebuilt plainly: OCC isn't "optimistic" because FaRM trusts the world to be well-behaved — it's optimistic because the hardware FaRM chose to exploit has no mechanism for pessimism.
5. Boundary condition this reveals: if a future RDMA NIC exposed a general atomic read-modify-write (not just compare-and-swap on a single word, but something richer), a pessimistic, lock-based RDMA transaction system *could* become possible — meaning this entire lecture's central design choice is contingent on a 2014-era hardware capability gap, not a permanent architectural law. (RDMA NICs have in fact gained richer atomics since; see the community-perspective section.)

**Claim 2 — "OCC and pessimistic locking trade off abort cost against blocking cost, and neither is strictly better."**
1. Plain claim: under OCC, a conflict means wasted work (abort and retry); under locking, a conflict means wasted time (block and wait).
2. Ground truths: (a) OCC's abort cost scales with how much work a transaction had already done before the conflict was detected — a transaction that read a lot and computed a lot before aborting wastes more than one that aborts early; (b) locking's blocking cost scales with how long the lock-holder keeps the lock, and under high contention can cascade into queuing delay across many waiters, not just the two directly conflicting transactions; (c) both schemes' costs are driven by the same underlying variable — **contention rate** — just translated into two different kinds of waste (wasted compute vs. wasted wall-clock time).
3. What's empirically grounded vs. assumed: the lecture states "optimistic concurrency control really works best if there's relatively few conflicts" as a flat fact, which matches the OCC literature broadly (Kung & Robinson's original 1981 paper makes exactly this claim) — but the lecture does **not** quantify *how rare* "rare" needs to be for FaRM specifically, nor does it benchmark FaRM's actual abort rate under realistic contention; that's a gap this lecture leaves unfilled (see the community-perspective section for Google's own experience with this exact tradeoff in a different system, Omega).
4. Rebuilt: there is no universally "correct" choice between OCC and locking — it's a bet on your actual workload's contention level, and FaRM's bet (RDMA speed is worth more than contention-robustness) is explicitly a bet suited to its target use case (many independent shards, few repeat-touch hot objects), not a general endorsement of OCC everywhere.
5. Boundary/hidden assumption surfaced: FaRM's entire performance story assumes contention stays low as the system scales — if a workload concentrates writes onto a small number of hot objects (a counter everyone increments, a popular row), FaRM's abort rate would climb and its real-world throughput could fall well below the 58-microsecond headline number, which was measured under the paper's own (presumably low-contention) benchmark workload.

## Visual representation

```mermaid
flowchart LR
    subgraph Coordinator["Client / Transaction Coordinator"]
        R1[TX_READ via one-sided RDMA]
        W1[TX_WRITE — buffered locally only]
        C1[TX_COMMIT called]
    end
    subgraph Primary1["Primary (object X)"]
        L1[Lock phase: CAS check version+lock]
        CP1[COMMIT-PRIMARY: apply write, bump version, clear lock]
    end
    R1 --> W1 --> C1
    C1 -->|1. LOCK message, RDMA append to log| L1
    L1 -->|2. YES/NO| C1
    C1 -->|3a. if all YES: COMMIT-PRIMARY| CP1
    C1 -->|3b. if any NO: ABORT, release locks| L1
```

```mermaid
flowchart TD
    A["Execute phase:<br/>client RDMA-reads X and Y,<br/>captures their version numbers"] --> B["Client buffers writes locally<br/>(nothing sent to servers yet)"]
    B --> C["TX_COMMIT: send LOCK message<br/>to primary of each WRITTEN object"]
    C --> D{"Primary CAS-checks:<br/>is object locked, OR<br/>has version changed?"}
    D -->|"Locked, or version changed<br/>(someone else committed meanwhile)"| E["Primary replies NO"]
    D -->|"Unlocked AND version unchanged"| F["Primary sets lock bit,<br/>replies YES"]
    E --> G["Coordinator ABORTS transaction,<br/>releases any locks it did get"]
    F --> H{"Did EVERY primary say YES?"}
    H -->|No| G
    H -->|Yes| I["Coordinator sends<br/>COMMIT-PRIMARY to each"]
    I --> J["Each primary applies write,<br/>increments version, clears lock —<br/>TRANSACTION COMMITTED"]
```

## Worked example — built directly in your vault
See `Examples/Lecture14-occ-validation-sim.go` — a small Go simulation of two concurrent transactions, both trying to increment the same shared object, that reproduces the lecture's three interleavings from Section 12 above (simultaneous race resolved by atomic compare-and-swap, staggered-but-sequential completion caught by the version-number check, and fully-sequential execution where both legitimately commit) — plus a fourth scenario modeling the x/y serializability stress test from Section 13, showing how the read-only "validate" optimization still catches the conflict that a naive "just re-read and compare values" check (without a version number) would miss.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth:
1. **You almost certainly already use OCC, possibly without naming it.** JPA/Hibernate's `@Version` annotation (and Spring Data JPA's optimistic locking support) is the exact same mechanism as FaRM's version number — an entity gets a version column, every update bumps it, and a `save()` that sends a stale version number fails with `OptimisticLockException`. The next time you see that exception in a Spring app, you're looking at this lecture's "validation detected a conflict" path, just over SQL/JDBC instead of RDMA.
2. **The next time you design an API endpoint that updates a shared resource (e.g. a REST `PUT`), decide explicitly between OCC (an `ETag`/`If-Match` header, or a version field in the payload) and pessimistic locking (a distributed lock via Redis/ZooKeeper/a DB row lock).** Wikipedia's OCC article confirms HTTP has native support for exactly this pattern via `ETag`/`If-Match` — useful vocabulary for a design doc.
3. **When benchmarking or capacity-planning a system that uses OCC (Hibernate, DynamoDB conditional writes, Kubernetes resource updates — see the community-perspective section), explicitly measure your abort/retry rate under realistic contention**, not just raw throughput under low contention — this lecture's own acknowledged gap (Section 14/First-principles Claim 2) is a trap worth avoiding in your own systems: a benchmark run with few conflicting writers will make any OCC system look fantastic and tell you nothing about behavior at your actual hot-row contention level.
4. **If you ever evaluate RDMA-based infrastructure (e.g. for a latency-critical in-memory cache or a HFT-adjacent system), remember the causal chain this lecture establishes: RDMA's lack of remote-software involvement is *why* you'd need OCC, not an independent feature choice** — so if a vendor pitches "RDMA with full ACID transactions," ask specifically how they handle concurrency control, since the honest answer is very likely "optimistically," per this lecture's own argument.

Checklist for this week:
- [ ] Find one place in your current codebase (JPA `@Version`, a DynamoDB conditional update, an HTTP `ETag`) that already uses OCC, and explicitly map its "version check" step onto FaRM's version-number-plus-lock-bit check from this lecture.
- [ ] Write down, for that same place, what your system actually does on a detected conflict today — does it retry automatically, surface an error to the user, or silently overwrite? Decide whether that's the behavior you actually want.
- [ ] If you've ever configured Oracle's row-level locking (`SELECT ... FOR UPDATE`) versus a version-column-based update, compare the two mentally against this lecture's pessimistic-vs-optimistic framing and identify which one your team defaults to and why.

## What the source doesn't tell you — community perspective (Wikipedia; Hacker News; 2026)
- **OCC long predates FaRM and RDMA entirely.** Per Wikipedia's "Optimistic concurrency control" article, OCC was first proposed by **H. T. Kung and John T. Robinson in 1979/1981** ("On Optimistic Methods for Concurrency Control," ACM TODS) — FaRM is a novel *application* of a 40-year-old idea to a new hardware substrate, not a new concurrency-control invention. This context is absent from the lecture, which introduces OCC as if freshly motivated purely by FaRM's RDMA constraint.
- **OCC is already extremely widely deployed, well beyond research systems**, per Wikipedia's own list of real OCC users: MediaWiki's edit-conflict detection, Bugzilla ("mid-air collisions"), Ruby on Rails' `ActiveRecord::Locking::Optimistic`, Microsoft's Entity Framework, Redis's `WATCH` command, **DynamoDB's conditional updates**, and — notably — **Kubernetes, which uses OCC (via `resourceVersion`) for every resource update in its API server**. Any engineer who has hit a Kubernetes "the object has been modified" error has hit this exact mechanism.
- **RDMA hardware has gotten both more capable and more mainstream since 2020**, per Wikipedia's RDMA article: RDMA over Converged Ethernet (RoCE) now runs over ordinary (lossy) Ethernet infrastructure rather than requiring specialized lossless fabric, which is precisely the "will eventually be pretty pervasive" prediction the lecturer made turning out to be at least partly realized. Modern RDMA NICs also support a richer set of one-sided atomic operations than FaRM-era hardware — directly relevant to this note's First-Principles Claim 1, which flagged "a future NIC with richer atomics could enable pessimistic RDMA locking" as an open boundary condition.
- **A real-world cautionary tale about OCC's core weakness — contention — comes from Google's own infrastructure, not FaRM.** A Hacker News comment on "Borg: The Predecessor to Kubernetes" speculates that **Google's Omega scheduler** (which used OCC for cluster-resource allocation) saw adoption problems specifically because its optimistic approach caused "storms at very high loads — attempts to allocate containers that need to be rolled back because of contention," while Borg's more pessimistic approach "makes progress" under the same load. This is a real, independent confirmation of exactly the downside the FaRM lecture names only in its closing seconds ("works best if there's relatively few conflicts").
- **A pointed criticism relevant to comparing FaRM against Spanner directly**: a 2014 Hacker News comment (on a "Future of NoSQL" discussion) pushes back on crediting OCC itself as a major innovation in Spanner, arguing that "optimistic concurrency control is nothing new, and Percolator layered transactions on top of Bigtable years back... TrueTime... is the real innovation in Spanner, not the use of optimistic concurrency control" — worth knowing if you're tempted to frame "Spanner uses locking, FaRM uses OCC" as the headline difference between the two systems; the more defensible framing (per this lecture itself, Section 1) is that they target different bottlenecks (geography vs. local CPU/network), and OCC-vs-pessimistic is a secondary, consequence of that choice rather than the primary difference.
- **OCC's practical failure mode shows up constantly in ordinary web development, not just exotic distributed systems** — Wikipedia's own "Web usage" section notes that OCC (via ETags) is the standard answer to the classic "lost update" problem when a user leaves an edit form open without explicitly canceling, since locking would otherwise require timing out abandoned locks.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background, this lecture's most directly transferable idea is the **version-number-plus-atomic-check pattern**: Oracle supports optimistic locking via a trigger-maintained version column or `ORA_ROWSCN`, and Hibernate's `@Version` is a thin, portable wrapper over exactly that pattern — the same mechanism FaRM implements in raw hardware via a CAS instruction on a packed version+lock word. The open question worth deciding for your own systems: for each shared-mutable-resource you own, have you *actually chosen* optimistic vs. pessimistic locking deliberately, with an understanding of your real contention rate (per First-Principles Claim 2), or has the choice simply defaulted to whatever your ORM/framework happened to ship with? This lecture's FaRM case is a useful extreme data point: it shows a system where the choice was forced entirely by a hardware constraint (RDMA), which is a cleaner story than most real-world systems get to tell, where the choice is usually a framework default nobody examined.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, the causal chain: one-sided RDMA has no remote software involvement → pessimistic locking needs active server-side bookkeeping → therefore FaRM is forced into optimistic concurrency control.
- [ ] Be able to draw the three-phase commit protocol (execute/read → lock → commit-primary) from memory, including exactly what the version-number-plus-lock-bit CAS check does and why it has to be atomic.
- [ ] Be able to explain, out loud, why the "validate" path for read-only objects is cheaper than the full lock path, and why it still preserves serializability (same underlying version/lock check, just via a one-sided read instead of a log append).
- [ ] Be able to walk through the x/y serializability test case (Section 13) and explain why `x=1, y=1` is the one outcome that must never occur.

## Questions / things to decide for your own vault
- Would it be worth extending `Examples/Lecture14-occ-validation-sim.go` later with a crude throughput/abort-rate benchmark under varying simulated contention levels, to make First-Principles Claim 2's "OCC only works well under low contention" argument empirically visible rather than just asserted? Flagged here as optional — not built in this pass.
- Is it worth a short cross-link note (once the course's Cheat Sheet exists, Step 5b) consolidating every concurrency-control scheme the course has covered so far (2PL in Lecture 12, Spanner's MVCC+2PL in Lecture 13, FaRM's OCC here) into one comparison table?

## Practice
- Exercises: [[Lecture 14 - Exercises]] · Answers: [[Lecture 14 - Exercises - Answers]]
- Quiz: [[Lecture 14 - Quiz]] · Answers: [[Lecture 14 - Quiz - Answers]]
- First-principles assignments: [[Lecture 14 - First-Principles Assignments]] · Answers: [[Lecture 14 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture14` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Optimistic concurrency control — Wikipedia](https://en.wikipedia.org/wiki/Optimistic_concurrency_control) — used throughout for OCC's history (Kung & Robinson, 1979/1981), the phase breakdown, and the extensive list of real-world adopters (Kubernetes, DynamoDB, Hibernate's Rails equivalent, MediaWiki, Bugzilla, Redis)
- [Remote direct memory access — Wikipedia](https://en.wikipedia.org/wiki/Remote_direct_memory_access) — used for RDMA's zero-copy/no-CPU-involvement mechanics and the post-2018 mainstreaming of RoCE over ordinary Ethernet
- [Hacker News: "Borg: The Predecessor to Kubernetes" discussion](https://news.ycombinator.com/item?id=9428043) — used for the Google Omega/OCC-contention-storms community perspective
- [Hacker News: "The Future of NoSQL" discussion](https://news.ycombinator.com/item?id=8599198) — used for the pushback on over-crediting OCC as Spanner's key innovation (vs. TrueTime)

## Footnotes
[^1]: Dragojević, Aleksandar; Narayanan, Dushyanth; Nishtala, Rishi; Castro, Miguel (2015). "No compromises: distributed transactions with consistency, availability, and performance." SOSP 2015. The primary paper this lecture is based on, source of Figure 4 (the OCC commit protocol) and Figure 7/Section 6.3 (the 58-microsecond transaction latency figure cited in the lecture).
[^2]: Dragojević, Aleksandar; Narayanan, Dushyanth; Hodson, Orion; Castro, Miguel (2014). "FaRM: Fast Remote Memory." NSDI 2014. The earlier paper (referenced in the lecture as "a slightly earlier paper by the same authors") that first describes FaRM's transaction API and RDMA-based architecture.
[^3]: Kung, H. T.; Robinson, J. T. (1981). "On Optimistic Methods for Concurrency Control." ACM Transactions on Database Systems, 6(2), 213-226. The original OCC paper, cited via Wikipedia's "Optimistic concurrency control" article.

## Claude's pick — what I'd flag as most important
- The **single causal chain** driving the entire lecture — one-sided RDMA has no remote software involvement, pessimistic locking needs remote software involvement, therefore FaRM is forced into OCC — is the one idea that makes every other design decision in this lecture (the version+lock-bit header, the validate optimization, the abort-not-block behavior) fall out as a consequence rather than a list of unrelated tricks to memorize separately.
- The **version-number-plus-lock-bit packed into one atomic-CAS-able word** is a genuinely transferable, reusable engineering pattern, not just a FaRM-specific detail — it recurs, in spirit, in every OCC implementation named in the community-perspective section (JPA `@Version`, Kubernetes `resourceVersion`, DynamoDB conditional writes).
- The lecture's own **honest acknowledgment of OCC's downside** ("works best if there's relatively few conflicts") is worth taking more seriously than its brief closing-seconds placement suggests — the Google Omega/Borg community evidence in this note shows that exact failure mode playing out at real production scale in a completely different system, which is a far stronger argument for respecting the tradeoff than the lecture's own one-sentence caveat.

## Related
- Previous: [[Lecture 13 - Spanner]]
- Next: [[Lecture 15 - Big Data Spark]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
