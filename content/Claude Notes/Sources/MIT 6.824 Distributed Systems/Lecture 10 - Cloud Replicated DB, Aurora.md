---
title: "Lecture 10 — Cloud Replicated DB, Aurora"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 10
tags: [book-notes, distributed-systems, databases, quorum-replication, cloud-infrastructure, mit-6824]
status: done
---

# Lecture 10 — Cloud Replicated DB, Aurora

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 10: "Cloud Replicated DB, Aurora." Source: YouTube, `https://www.youtube.com/watch?v=jJSh54J1s5o` (fetched via auto-generated transcript, full 1:19:37 lecture). Course site: https://pdos.csail.mit.edu/6.824/. Assigned reading: Verbitski et al., "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases," SIGMOD 2017.

> [!summary] One-line takeaway
> Aurora gets a 35x throughput win over a naive replicated MySQL-on-EBS setup by shipping only small redo-log records (not whole 8KB data pages) across the network to a quorum of storage replicas, turning a network-bound replication problem into one the storage layer — not the network — absorbs.

## Why this matters
This lecture is the course's pivot from pure consensus theory (Raft, Lectures 5–9) to a real, massively deployed production system that solves a *different* flavor of the same fault-tolerance problem: replicating data for durability and availability, but now the dominant constraint is network bytes, not agreement protocol correctness. It also reuses a tool from Lecture 6–9's toolbox — quorums and overlap — but in a form (classic NRW quorum replication, not log-consensus) that predates Raft by decades and shows up again in the labs' broader design space. Aurora is presented as "a very big payoff from clever design": by abandoning general-purpose storage (EBS) for storage built specifically to understand MySQL's redo log, Amazon's own benchmark shows a 35x transaction-throughput improvement.

## Direct quotes from the source
> [!quote] On why the paper is worth reading
> "it shows sort of in its own way an example of a very big payoff from clever design table one which sort of summarizes the performance shows that relative to some other system... the paper claims to get a thirty five times speed up in transaction throughput which is extremely impressive"

> [!quote] On what actually changed
> "the key to making... so this looks like more replicas gosh you know why isn't it slower... the answer to that is that what's being the only thing being written over the network is the log records... whereas when you know we had a database that thought it was writing a local disk and it was updating its data pages these tended to be enormous"

> [!quote] On abandoning general-purpose storage
> "this storage system is now not very general purpose... it's not just you know EBS was a very general purpose just emulated disk... this is a storage system that really understands that it's sitting underneath the database"

> [!quote] On the quorum design's core trick
> "they don't require that the rights be acknowledged by all six replicas in order for the database server to continue instead the database server can continue as long as a quorum... any four of these servers responds"

> [!quote] On the paper's implicit lesson about what's scarce
> "apparently CPU is relatively cheap for them whereas the network capacity was extremely important"

## The chapter in full (so you never need to go back to the source)

### 1. Why read this paper at all
Aurora is a genuinely successful, widely used recent Amazon cloud service. Beyond that, it's a case study in a very big performance payoff from a single clever design decision, and in "exploring the limits" of general-purpose storage: Amazon started with their own general-purpose storage infrastructure (EBS), decided it wasn't good enough for databases, and built totally application-specific storage instead. The paper also contains many small, telling details about what actually matters in cloud infrastructure design.

### 2. The historical build-up: EC2 → EBS → RDS → Aurora
The lecture spends roughly the first third walking through Amazon's own evolution, because Aurora is the endpoint of a specific sequence of fixes to specific problems, and the Aurora paper's own Figure 2 is essentially a description of the RDS step.

**EC2 (Elastic Compute Cloud).** Amazon's first cloud offering: physical servers in Amazon's machine rooms run virtual machine monitors; customers rent virtual machines (EC2 "instances") and run their own OS/software (web servers, databases) inside them. EC2 is ideal for stateless web servers — if the hardware under one dies, you just spin up a new instance, since no durable state lives there. For databases, though, there's a problem: in early EC2, storage was **locally attached disk** — physically attached to whatever hardware the instance happened to be running on. If that hardware crashed, the data on its disk was gone too. Amazon's S3 could hold periodic snapshots for backup/disaster recovery, but anything written between snapshots was lost on a crash.

**EBS (Elastic Block Store).** Amazon's fix for durable disk-like storage: an EBS "volume" looks to a guest VM exactly like an ordinary hard drive (format it with ext3 or whatever), but under the hood it's implemented as a **chain-replicated pair of storage servers**, each with its own attached disk. A write goes first to EBS server 1, then is chain-forwarded to EBS server 2, and only then acknowledged; a read is served by the last server in the chain. This means an instance can crash and a *new* instance can mount the same EBS volume and see all the data exactly as left. Two important limits: (1) **only one EC2 instance can mount a given EBS volume at a time** — it's not a sharing mechanism; (2) for performance reasons, Amazon always put **both EBS replicas in the same availability zone (data center)** — so EBS survives a single-server crash but has *no story at all* for an entire data center going down (fire, power failure, network outage).

**The two problems with EBS for databases**, which the lecture frames as exactly the setup for Aurora's design: (a) a database running on EBS generates a *lot* of network traffic — the paper implies they are at least as network-limited as CPU- or disk-limited, and pays enormous attention to reducing network bytes specifically; (b) EBS isn't fault-tolerant across an entire data center outage, which a lot of customers explicitly wanted (willing to pay more for it). Amazon's **availability zone** jargon: a particular data center; typically 2–3 nearby availability zones in roughly the same city/region are connected by redundant high-speed networks, forming pairs or triples of nearby zones — this grouping matters later for Aurora's 3-AZ layout.

**RDS (Relational Database Service).** The paper doesn't explicitly describe RDS, but its Figure 2 essentially *is* RDS: the first attempt to get a database replicated across multiple availability zones so an entire-data-center failure loses no writes. Setup: one EC2 instance runs the actual database server, storing its data pages and write-ahead log on a **pair of EBS replicas in AZ 1** (as before). *In addition*, transparently, every write the database makes is **also forwarded to a separate mirroring server in a second availability zone**, which itself writes to its own pair of EBS replicas in AZ 2. So every database write (log append or page write) has to be durably stored on **4 separate disks across 2 availability zones** before it's acknowledged back to the database server. This buys real fault tolerance (a burned-down data center loses nothing), but it was reportedly far too slow: the database thinks it's just updating two integers (a handful of bytes), but the underlying data *pages* it reads/writes are 8KB or 16KB blocks — the actual network traffic per transaction is multiple full pages sent across to 4 replicas across an inter-AZ link, and that network cost dominates. This is exactly the "mirrored MySQL" baseline in the paper's Table 1 that Aurora beats by 35x.

### 3. A database tutorial — what you need to understand Aurora's split
Aurora's design only makes sense once you understand how a conventional single-machine transactional database (MySQL, which Aurora is based on) implements transactions and crash recovery, because Aurora's whole trick is to take this software and split it across a network in an unusual way.

**Transactions.** A transaction wraps multiple operations across possibly different data items so the *entire sequence* appears atomic to everyone else — e.g., a bank transfer: add $10 to X, subtract $10 from Y, with no other transaction allowed to observe an intermediate state. On a crash mid-transaction, recovery must ensure either *all* of the transaction's modifications are visible or *none* are. Clients also expect the database to tell them definitively whether a transaction committed, and a committed transaction must be **durable** — still there after a crash and reboot. The data a transaction touches is typically **locked** for the transaction's duration, released only once the transaction commits — a detail that matters later for understanding why certain Aurora mechanisms are safe.

**On-disk structure (single-machine model).** Real data lives in **data pages** (e.g., a B-tree's nodes), each holding many records; two integers like account balances X and Y are just a few bytes somewhere inside a much larger (8–16KB) page. Separately, there is a **write-ahead log (WAL)**: critical to fault tolerance. The database also keeps an in-memory **cache** of recently-used pages.

**Normal execution.** Running `X += 10` reads X's current page into the cache and modifies it there — *not yet on disk*, to avoid ever exposing a partial transaction. Before the transaction is allowed to modify the real data pages on disk, it must first write a **complete set of log records describing the transaction** to the WAL on disk, in order. For the example transaction, this is typically 3 log records: (1) "modifying X, old value 500, new value 510," (2) "modifying Y, old value 750, new value 740," (3) a **commit record** tagged with a transaction ID, marking the whole set as finished. **Only once the commit record is durably on disk** is the database entitled to tell the client "transaction committed" — the client can now be assured the data is permanently visible.

**Why store old values too (undo+redo logging), not just new values.** A simple database could get away with only recording new values and just reapplying them on crash recovery ("redo" only). Serious databases keep the **old** value as well specifically to gain freedom: the database can write an updated page (new value) to disk *even before the owning transaction finishes*, as long as the log record is already durable — useful for long-running transactions and cache pressure. If a crash happens before that transaction's commit record is written, recovery knows (because there's no commit record) the transaction never finished, and uses the **old values in the log to undo** whatever was prematurely written to the data pages. This undo+redo logging scheme is exactly what Aurora relies on.

**Lazy page write-back + log reuse.** If the database server doesn't crash, eventually it lazily flushes the cached, modified pages (now 510, 740) to their real location on disk, overwriting the old page content, and can then reclaim/discard that portion of the log — databases like to batch many updates before paying this cost. If the server *does* crash before flushing, the pages on disk still hold old values, but recovery is guaranteed correct: scan the log, find transactions with a commit record, and **redo** (reapply) their logged writes to the stored data. This is standard crash recovery for transactional databases like MySQL, which Aurora builds on.

### 4. Aurora's architecture — the actual redesign
**High-level shape.** You still rent one Aurora database-server instance (running Amazon's own Aurora software, not your own MySQL build) sitting in one availability zone. Two interesting changes relative to RDS:

1. **Six replicas across three availability zones** (2 replicas per AZ) replace EBS's 2-replica, single-AZ scheme — far more fault tolerance.
2. **The only thing sent over the network to the replicas is log records** — never full data pages. A log record describing a small write is on the order of a couple dozen bytes (plus a bit more than the simplified textbook example, but still tiny relative to an 8KB page). So even though Aurora talks to *more* replicas (6 vs. 4 in the RDS/mirrored-MySQL setup), each message is vastly smaller, and the net effect is a large performance win — this is explicitly called out as one of their two biggest insights.

A direct consequence: Aurora's storage layer is **no longer general-purpose**. EBS only understood "blocks"; Aurora's storage servers understand that they're sitting specifically underneath a MySQL-like redo log and know how to interpret and apply log records to reconstruct pages. The paper is explicit that this blurring of the storage/database boundary — normally considered bad design practice, since general-purpose storage lets many applications reuse the same infrastructure — was worth it here because the performance gap was so extreme (35x).

The second big insight: Aurora **does not require acknowledgment from all six replicas** to proceed with a write. Instead it only needs a **quorum of 4 out of 6**. If one AZ is offline, or some servers are just transiently slow, the database server can ignore the two slowest/most-dead replicas and continue as soon as 4 of 6 ack.

Table 1 (as described in the lecture) attributes a roughly 35x transaction-throughput improvement to this combination of (a) sending only log records instead of full pages and (b) using quorum writes instead of waiting for all replicas — though the lecture notes the paper doesn't cleanly separate how much of the 35x comes from each factor.

### 5. Classic quorum replication (the abstract idea, pre-dating Aurora by decades)
Before explaining Aurora's specific numbers, the lecture presents the **general, abstract quorum-system idea**, which dates back to the late 1970s and is a different flavor of fault tolerance than Raft's log-consensus approach.

- **Setup**: `N` replicas store an object. To **write**, you must get the new value acknowledged by at least `W` of the `N` replicas. To **read**, you must get a response from at least `R` of the `N` replicas.
- **Core correctness requirement**: `R + W > N`. This guarantees any write quorum (`W` servers) and any read quorum (`R` servers) **must overlap in at least one server** — the same majority-overlap logic as Raft/Paxos, but applied to raw reads/writes of an object rather than to log-entry commitment.
- **Example**: `N=3`, `R=W=2`. A write lands on 2 of the 3 servers (say S1, S2 now hold value 23); any subsequent read must also consult 2 servers, and by the overlap guarantee, at least one of those two will be a server that saw the write (even if the read happens to include S3, which missed it, it must also include at least one of S1/S2).
- **The missing piece — version numbers, not voting.** Since a reader might see several *different* values from its read quorum, how does it know which is current? **Majority voting by popularity doesn't work**: with larger quorums you might get back several stale answers and only one correct one (the reader is only guaranteed *one* server overlapping the write, not a majority of its own read quorum agreeing). The actual mechanism: every write is tagged with a **strictly increasing version number**; the reader simply takes the value with the **highest version number** among its read quorum's responses — that is provably always the most recent write, because of the overlap guarantee.
- **Unreachable servers**: if you can't reach enough servers to form a quorum (read or write), you just **keep retrying** until enough become reachable again — no special "which servers are up" bookkeeping is needed; the automatic falling-back to "whichever `R` or `W` respond fastest" implicitly and smoothly tolerates dead or slow servers with zero extra logic for detecting who's alive.
- **Tunable read/write tradeoff.** `R` and `W` can be adjusted relative to `N` to favor one operation: e.g., `N=3, W=3, R=1` makes reads very fast (consult just 1 server) but writes slow/fragile (need all 3 up); the opposite setting favors fast writes at the cost of fragile reads. Either extreme sacrifices fault tolerance for one of the two operations, which is why real systems (including Aurora) pick intermediate values with a larger `N`.
- **Why this beats chain replication for availability**: because it only ever needs the *fastest* `R` or `W` out of `N`, a quorum system rides out transiently slow or disconnected servers automatically, with no leader-selection or liveness-detection machinery at all — compare this to chain replication (used by EBS), which blocks on *every* link in the chain.

### 6. Aurora's specific quorum numbers and fault-tolerance goals
Aurora's stated fault-tolerance goals (explicitly laid out in the lecture, reflecting real operational experience, not just theory):
- Be able to **write** even with **one entire availability zone completely dead**.
- Be able to **read** even with **one dead availability zone plus one additional dead server** elsewhere. The rationale: an AZ might be down for an extended period (a flood takes days/weeks to recover from), and during that whole window the system is relying on just the other two AZs — if one more server in those remaining AZs fails too, that still shouldn't be a disaster.
- Tolerate **transiently slow replicas** (real-world evidence from EBS-like systems shows occasional slowness from network congestion, software upgrades in progress, etc.) without blocking.
- **Fast re-replication after a failure**, because failures are often *not independent* — identical hardware from the same manufacturing batch tends to fail in correlated bursts, so after one failure there's meaningfully elevated risk of a second failure soon. (This echoes Raft's own "tolerate up to F failures" framing, but with an added emphasis on *speed* of recovery given correlated failure risk.)

Given these goals, Aurora uses `N=6, W=4, R=3`:
- `W=4`: tolerates one dead AZ (2 replicas gone) since the remaining 4 are exactly enough to write.
- `R=3`: `R + W = 3 + 4 = 7 > 6 = N`, guaranteeing overlap; tolerates one dead AZ *plus* one more dead server (3 of the remaining 4 still respond) and still correctly reads the latest data.
- With 3 dead servers total, Aurora can still **read** (reconstructing current state) but **cannot write** until it re-replicates enough to restore a 4-server write quorum.

**What Aurora's writes actually are**: not overwrites of a whole object as in the classic quorum model, but **appends of log records** to an ever-growing log. A new log record must be present on at least 4 of the 6 storage servers (a write quorum) before the transaction that generated it is allowed to proceed toward commit. Because a transaction cannot be considered committed/recoverable unless *all* of its log records (and all previously committed transactions' records) are durably quorum-replicated, Aurora must wait for write-quorum acknowledgment of **every** log record belonging to a transaction, and of all transactions that committed before it, before replying "committed" to the client.

### 7. What a storage server actually stores and does
Storage servers receive only **log records**, not new data pages. Internally, each storage server keeps a cached copy of data pages **as of some point in time**, plus, for any page that's been touched by log records it has received since that snapshot, the **sequence of log records affecting that page** that haven't yet been applied. Applying a log record to bring its page fully up to date is **deferred** — it happens on demand, not immediately on receipt, specifically when the database server (or recovery software) asks to read that page. At that point the storage server applies the pending log records to produce the current version of the page and returns it; it typically then also updates its own cached copy.

### 8. Reads vs. writes — an asymmetric protocol, and when quorum reads are actually needed
A subtlety: the database server **writes log records** but **reads data pages** — a fundamentally different kind of operation on each side, unlike the classic single-object quorum model where reads and writes are symmetric.

**Ordinary reads don't need a quorum at all.** The database server tracks, **for each of the 6 storage servers**, the highest contiguous log-entry number that server has acknowledged (log entries are simply numbered 1, 2, 3, ...; a storage server's acknowledgment of entry 79 implicitly confirms it has every entry up to and including 79). Because the database server already knows which storage servers are fully up to date, it can simply **pick any one up-to-date server and read directly from it** — no quorum read required in the common case. This is a real efficiency win over the classic abstract quorum model.

**Quorum reads are needed specifically during database-server crash recovery** — a different failure mode from a storage-server crash. If the Aurora database server's own EC2 instance crashes (hardware failure), Amazon's monitoring infrastructure automatically starts a replacement instance, points it at the same set of storage servers, and tells it to clean up any partially executed transactions. The new instance was almost certainly mid-transaction at crash time, and doesn't initially know the true "frontier" of fully-replicated log entries — it must **quorum-read** to discover this.

**The recovery procedure**: the recovering database server does quorum reads to find the **first missing log-entry number** — the lowest entry number that is *not* present on a read quorum (e.g., entries up to 302 are there, but entry 103 is missing somewhere along the way, so 103 is the cutoff, even though some entries numbered higher than 103 might exist on some servers). It then instructs all storage servers to **discard every log entry from that point onward**. Because a transaction can never have committed unless *all* of its log records were on a write quorum (and a write quorum guarantees overlap with any read quorum), no committed transaction's entries can ever fall in the discarded range — only entries from transactions that were genuinely interrupted by the crash get thrown away. For any transaction whose log entries survive the cutoff but that lacks a commit record, the database server detects this (log entries present, no commit record) and issues **undo** log entries, applying the preserved old values to roll back the partial changes — exactly the mechanism undo+redo logging (Section 3 above) exists to support.

### 9. Scaling to large databases — sharding into Protection Groups
Six replicas of the same data don't give 6x usable storage — each replica is just a full copy. To support databases larger than what fits on one machine (customers wanting 10s or 100s of terabytes), Amazon shards the data into **Protection Groups (PGs)**, each covering roughly **10 gigabytes** of data and replicated across its own set of 6 storage servers (drawn from Amazon's huge shared fleet serving many Aurora customers at once). A 20GB database uses 2 PGs; a 200GB database uses 20 PGs, and so on, with different PGs' replica sets typically (though not necessarily) disjoint.

**Splitting data pages across PGs is straightforward** (e.g., odd-numbered B-tree pages to PG1, even to PG2) — but **splitting the log is not obviously obvious**. Aurora's answer: when the database server sends out a log record, it inspects **which data the record modifies**, determines which Protection Group(s) store that data, and sends the record **only to the PG(s) actually affected**. So each PG stores a subset of data pages plus exactly the subset of the log relevant to those pages — the log itself is implicitly partitioned by data ownership, with no separate log-sharding mechanism needed.

### 10. Fast parallel re-replication after a storage-server failure
A physical storage server doesn't just hold one customer's 10GB segment — it holds **segments from roughly a hundred (or more) different customers' Protection Groups simultaneously**, on a disk that might total a terabyte or more. When that physical server crashes, the system has lost not 10GB but potentially a full terabyte+ of aggregate data spread across ~100 different PGs.

**Why the naive fix is too slow**: if recovery worked by having one single surviving replica send its entire terabyte of data to one single replacement machine over, say, a 10 gigabit/second network link, that would take on the order of 1,000–10,000 seconds — unacceptably long, especially given correlated-failure risk (every extra second increases exposure to a second failure pushing a PG below its write-quorum threshold).

**Aurora's actual fix — massive parallelism across many machine pairs**: for each of the ~100 affected segments (one per PG that had a replica on the dead machine), Aurora picks a **different** replacement storage server to host the new replica, and a **different** surviving source server (one of the PG's other live replicas) to copy from. Because each of these ~100 segment-copy operations uses a disjoint pair of machines, they can all run **in parallel**, limited only by the aggregate bandwidth of the switching fabric connecting the fleet. With ~100-way parallelism, the effective total copy time drops from ~1,000–10,000 seconds down to roughly 10 seconds — a ~100x speedup purely from exploiting the fact that a storage server's lost data is actually a hundred *independent* small re-replication jobs, not one big one.

### 11. Read-only replica databases (Figure 3's full picture)
Many real workloads (e.g., web applications) see far more reads than writes — the lecture cites a typical ratio on the order of 100:1, since rendering one web page might read hundreds of database items but write almost nothing. Aurora's storage design inherently supports only **one writer** (log entries must be sequentially numbered, which is trivial with a single writer and very hard to coordinate correctly with many concurrent, uncoordinated writers) — but it can support **up to 15 read-only replica databases** reading from the same underlying storage.

A read-only replica serves client read requests by sending **page requests directly to the storage servers**, bypassing the main read-write database entirely, and caches the pages it fetches for future reads. To keep those caches reasonably fresh, the **main read-write database also streams a copy of its log to every read-only replica**, which each replica applies to update its own cached pages — this is the set of horizontal lines shown connecting the main database to the replica databases in the paper's Figure 3. This necessarily means read replicas lag the main database by some small delay (the lecture suggests on the order of tens of milliseconds), which is acceptable for most read-only web-page-style workloads.

**Two complications this introduces**:
1. **Replicas must not apply uncommitted transactions.** The log stream the main database sends must mark which entries belong to transactions that have actually committed, and read-only replicas must withhold applying a transaction's log entries to their caches until they see that transaction's commit marker.
2. **Atomic visibility of complex multi-step structural changes (mini-transactions / VDL vs. VCL).** Complex on-disk structures like B-trees sometimes need multi-step maintenance operations (e.g., rebalancing) that leave the structure transiently invalid partway through. If a read-only replica (or any reader) directly observed a data page mid-rebalance, it could see corrupted/illegal structure and malfunction. The paper's "mini-transactions," **VDL (Volume Durable LSN)**, and **VCL (Volume Complete LSN)** machinery exists so the database server can tell storage servers: this entire bounded sequence of log entries must be revealed to readers **atomically** — either entirely before it, or entirely after it, never midway. A storage server serving a page request is therefore careful to return data reflecting the state either strictly before or strictly after one of these atomic sequences.

### 12. The lecture's closing synthesis — three lessons to take away
1. **Understand how transactional databases work, generally** — not specific to this paper. The interaction between transaction-processing logic and the underlying storage system is a recurring, pervasive source of both performance and crash-recoverability complexity across systems design broadly.
2. **Overlapping read/write quorums** (classic quorum systems, late-1970s vintage) are a distinct but closely related technique to Raft's own majority-overlap argument — both exploit the same arithmetic guarantee, applied to different problems (raw object storage vs. log-entry commit).
3. **Co-designing the database and storage layer**, instead of preserving a clean general-purpose-storage boundary, is normally considered bad practice (general-purpose infrastructure is reusable across many applications) — but here the performance gap (35x) was large enough that blurring this boundary was clearly worth it. A related tidbit: Amazon was explicitly willing to spend **more CPU** (6 replicas' worth of CPUs all independently applying redo-log entries to reconstruct pages) in exchange for sending **less data over the network** — a strong signal about which resource (network capacity) was actually scarce/expensive for them relative to CPU.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| EC2 | Rented virtual machines on Amazon hardware | Great for stateless web servers; bad for databases needing durable local storage |
| EBS | Chain-replicated pair of storage servers emulating a disk | Durable across single-server crash; not across a whole-AZ outage; single-mount only |
| Availability zone (AZ) | One physical data center; 2–3 nearby AZs connected by redundant fast networks | The unit of fault isolation Aurora is designed around |
| RDS / Figure 2 setup | DB server + local EBS pair + cross-AZ mirroring server + its own EBS pair (4 replicas, 2 AZs) | Fault-tolerant across an AZ loss, but sends full 8KB pages across the network — too slow |
| Aurora's core trick #1 | Ship only small log records over the network, never full data pages | Log records are dozens of bytes vs. 8–16KB pages — the main source of the 35x speedup |
| Aurora's core trick #2 | Quorum writes (4 of 6), not all-replica writes | Tolerates slow/dead replicas without blocking on the slowest one |
| N, W, R quorum | N replicas; write needs W acks; read needs R acks; require R+W>N | Guarantees every read quorum overlaps every write quorum — always sees the latest version |
| Version numbers | Each write tagged with a strictly increasing number | Lets a reader pick the correct (highest-version) value instead of relying on (broken) majority voting |
| Aurora's N/W/R | N=6, W=4, R=3 | Tolerates 1 dead AZ for writes; 1 dead AZ + 1 more dead server for reads |
| Storage server contents | Old page snapshot + pending log records affecting it | Log application is deferred until a read actually needs the up-to-date page |
| Why DB reads skip quorum | DB tracks each storage server's highest contiguous log entry received | Lets the DB just read from one known-up-to-date server, avoiding quorum-read overhead |
| Quorum reads during DB recovery | Find the first missing log entry across a read quorum | Marks the safe cutoff point; entries after it are discarded (never includes committed data) |
| Undo+redo logging | Log stores both old and new values per write | Enables safe rollback (undo) of interrupted transactions found during recovery |
| Protection Group (PG) | ~10GB shard of a database, replicated on its own 6 storage servers | How Aurora scales past single-machine storage limits |
| Log sharding by data ownership | A log record goes only to the PG(s) whose data it modifies | Solves "how do you split a log across shards" without a separate log-partitioning mechanism |
| Parallel re-replication | ~100 independent segment-copy jobs across disjoint machine pairs | Turns a ~1000-10000 second recovery into ~10 seconds via ~100x parallelism |
| Read-only replicas | Up to 15 replicas reading pages directly from storage + applying the main DB's log stream | Offloads the typical 100:1 read-heavy workload without touching the single writer |
| VDL / VCL / mini-transactions | Machinery marking a bounded log-entry sequence as atomically visible | Prevents a reader from ever observing a B-tree (or similar structure) mid-rebalance |

## Explain it simply (the Feynman test)
Imagine you're keeping a recipe notebook with a friend across town, and you want it to survive your house burning down. The dumb way: every time you change one ingredient amount, you photocopy the *entire* notebook (hundreds of pages) and mail the whole thing to your friend, then wait for them to confirm they got it, before you're allowed to use the new amount yourself. That's slow — you're mailing hundreds of pages to record a one-word change. The smart way (what Aurora does): instead of mailing the whole notebook, you just write a sticky note that says "page 42, change '2 cups flour' to '3 cups flour'" and mail *that* — tiny, cheap, fast. Your friend doesn't even need to flip to page 42 and update their actual copy of the notebook right away; they just stick the note in a pile. Only when someone actually needs to *read* page 42 does anyone bother applying the pile of sticky notes to produce the current version of that page. And instead of mailing your sticky note to just one friend and hoping they don't also have their house burn down, you mail it to six friends in three different neighborhoods, but you don't wait for all six to reply — you only wait for four, so one slow or offline friend doesn't hold up your cooking. That's quorum replication: fast because the message is tiny, resilient because enough — not all — copies exist, and correct because any future "let me check the latest version" always has to ask enough friends that at least one of them is guaranteed to have seen your sticky note.

## First-principles breakdown

**Claim 1 — "Shipping only log records instead of full pages is why Aurora is dramatically faster, independent of the quorum trick."**
1. Strip the framing: this is fundamentally a claim about *information density per network message*, not about databases specifically.
2. Ground truths it depends on: (a) the actual *semantic content* of a typical write (e.g., "X: 500→510") is a few bytes; (b) a page-oriented storage system is forced to transmit page-sized units (8–16KB) because that's its unit of read/write, even when the modified content within the page is tiny; (c) network bandwidth between availability zones is a scarcer, more latency-sensitive resource than local CPU cycles spent reconstructing a page from a log.
3. What's empirically grounded vs. assumed: the byte-count argument (dozens of bytes vs. 8–16KB) is arithmetic, not speculative — it's grounded in how B-tree/page-oriented databases are actually built. What's *not* independently verified in the lecture is how much of the 35x figure comes specifically from this change versus the quorum change (the lecture explicitly flags this as something the paper doesn't cleanly separate out).
4. Rebuilt plainly: you're trading "send the finished product every time" for "send the diff, and let the receiver (lazily) reconstruct the product only when someone actually needs it" — a classic space/time tradeoff that works precisely because *reads* of any given page are far less frequent, in this workload, than *writes* to the log.
5. Boundary condition this reveals: this trick stops paying off if the ratio of "log record size" to "fraction of the page it touches" gets worse — e.g., a bulk update that rewrites most of a page's content would generate many log records approaching the size of the page itself, eroding the savings. It also assumes storage-server CPU to apply pending log records on read is cheap and available, which may not hold at extreme read concurrency.

**Claim 2 — "Quorum replication (W=4, R=3 out of N=6) gives Aurora the same consistency guarantee as waiting for all 6 replicas, just faster."**
1. Plain claim: you don't need every replica to agree before proceeding; you need enough that any future reader is mathematically guaranteed to see the latest write.
2. Ground truths: (a) `R + W > N` is pure arithmetic — it guarantees overlap for the same reason Raft's majority-overlap argument does (two groups that are each "enough" of a fixed total cannot be disjoint); (b) this guarantee requires every write to carry a strictly increasing version number, since overlap alone doesn't tell the reader *which* overlapping value is newest without some ordering signal; (c) it requires that "enough" literally means counting *all configured* replicas, not just currently reachable ones — exactly analogous to how Raft majorities are counted.
3. What's empirically grounded vs. assumed: the overlap guarantee itself is airtight given the counting assumption. What the lecture is more tentative about is the specific choice of N=6, W=4, R=3 — this is presented as Amazon's own judgment call about their operational fault model (how long an AZ outage might last, how correlated hardware failures are), not a provably optimal configuration derivable from first principles alone.
4. Rebuilt plainly: "quorum consistency" is really just "enough overlap to guarantee correctness, chosen to be smaller than 'everyone' specifically so you can tolerate some servers being dead or slow without blocking."
5. Boundary/hidden assumption surfaced: the whole scheme assumes writes are the only operation needing durability guarantees from the storage layer — Aurora explicitly exploits a workload-specific asymmetry (the database server already knows which replicas are caught up, so it can skip quorum *reads* in the common case) that a more general quorum store (without that extra side-channel bookkeeping) couldn't assume. This optimization is not a free property of quorum systems in general — it's bolted on because Aurora controls both sides of the protocol (the one database writer and the storage layer), which a general-purpose multi-writer quorum store could not assume.

## Visual representation

```mermaid
flowchart TB
    subgraph AZ1["Availability Zone 1"]
        DB[Aurora Database Server<br/>single writer]
        S1[Storage Server 1]
        S2[Storage Server 2]
    end
    subgraph AZ2["Availability Zone 2"]
        S3[Storage Server 3]
        S4[Storage Server 4]
    end
    subgraph AZ3["Availability Zone 3"]
        S5[Storage Server 5]
        S6[Storage Server 6]
    end
    DB -->|log record| S1
    DB -->|log record| S2
    DB -->|log record| S3
    DB -->|log record| S4
    DB -->|log record| S5
    DB -->|log record| S6
    R1[Read-only Replica 1] -.->|page requests + log stream from DB| S1
    R2[Read-only Replica up to 15] -.->|page requests + log stream from DB| S3
    DB -.->|log stream| R1
    DB -.->|log stream| R2
```

```mermaid
sequenceDiagram
    participant C as Client
    participant DB as Aurora DB Server
    participant S1 as Storage 1 (AZ1)
    participant S2 as Storage 2 (AZ1)
    participant S3 as Storage 3 (AZ2)
    participant S4 as Storage 4 (AZ2)
    participant S5 as Storage 5 (AZ3)
    participant S6 as Storage 6 (AZ3)
    C->>DB: Transaction (e.g. transfer X->Y)
    DB->>DB: Modify pages in local cache only
    DB->>S1: Append log record (old+new values)
    DB->>S2: Append log record
    DB->>S3: Append log record
    DB->>S4: Append log record
    DB->>S5: Append log record
    DB->>S6: Append log record
    Note over S1,S6: Only small log records sent, never full 8KB pages
    S1-->>DB: ack
    S2-->>DB: ack
    S3-->>DB: ack
    S4-->>DB: ack
    Note over DB: 4 of 6 acks received (write quorum W=4) — proceed, ignore slowest 2
    DB-->>C: Transaction committed
```

```mermaid
flowchart LR
    A[Storage server crashes:<br/>~100 PG segments lost at once] --> B[For each of ~100 segments,<br/>pick a disjoint replacement server<br/>+ a disjoint surviving source server]
    B --> C[Run ~100 segment copies<br/>in parallel across disjoint machine pairs]
    C --> D[Total recovery time drops from<br/>~1000-10000s to ~10s via ~100x parallelism]
```

## Worked example — built directly in your vault
See `Examples/Lecture10-network-bytes-comparison.md` — a worked, concrete-numbers comparison of bytes sent over the network per transaction under (a) the RDS/mirrored-MySQL design (full 8KB pages × multiple pages × 4 replicas across 2 AZs) versus (b) Aurora's design (small log records × 6 replicas across 3 AZs, with only a 4-of-6 quorum required to proceed), showing concretely where a double-digit multiplier in network bytes — and hence the paper's claimed 35x throughput improvement — plausibly comes from.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth, the direct translations are:
1. **Map this onto Oracle/PostgreSQL WAL shipping and read replicas.** Oracle's redo log shipping (Data Guard) and PostgreSQL's WAL-based streaming replication are the direct conceptual ancestors of Aurora's "ship only the log" trick — if you've configured a standby database fed by shipped redo/WAL records rather than full table dumps, you've already used this exact idea, just without Aurora's quorum-based multi-AZ fan-out or its deferred-apply storage layer.
2. **The next time you design a system with a 100:1 (or similarly skewed) read:write ratio, consciously separate the write path from the read path**, the way Aurora separates its single writer from up to 15 read-only replicas sharing one log stream — in Spring terms, this is the same motivation behind `@Transactional(readOnly = true)` routing to read replicas via `AbstractRoutingDataSource`, except now you understand the staleness tradeoff (replicas lag by the log-shipping delay) and the correctness hazard (don't let a reader see uncommitted or mid-structural-change data) that the paper's VDL/VCL machinery exists to solve.
3. **When evaluating any "scale-out" storage or database product, ask explicitly: what is the actual unit shipped over the network on a write — the whole object, a diff, or a log record?** This single question (page-shipping vs. log-shipping) is the entire source of Aurora's headline performance number, and it transfers directly to evaluating things like Kafka's log-based replication, change-data-capture pipelines, or any event-sourced architecture you might design.
4. **Practice reasoning about quorum sizing (N, W, R) the next time you configure a distributed cache, Cassandra-style datastore, or S3-compatible object store's replication/consistency settings** — many of these expose literal `W`/`R`/consistency-level knobs that are this exact quorum math, just without Aurora's extra log-record-specific optimizations layered on top.

Checklist for this week:
- [ ] Look up whether your current employer's production database uses any form of log-shipping replication (Oracle Data Guard, PostgreSQL streaming replication, MySQL binlog replication) and identify whether it ships full pages, row changes, or statements — compare that choice against Aurora's log-record approach.
- [ ] If you've ever configured a read replica in Spring/JPA, re-read your routing-datasource config with this lecture's "replicas lag because they apply a streamed log" model in mind, and check what staleness window your application actually tolerates.
- [ ] Work through Aurora's N=6, W=4, R=3 numbers on paper for one more scenario the lecture doesn't explicitly cover: exactly 2 entire availability zones going down simultaneously — confirm for yourself whether reads, writes, both, or neither remain possible.

## What the source doesn't tell you — community perspective (Wikipedia, Hacker News, 2026)
- **Aurora's basic design has aged into a product line, not stayed static.** Per Wikipedia, Aurora (released October 2014) added PostgreSQL compatibility in 2017, Aurora Serverless in 2018 (and Serverless v2 later added true scale-to-zero, per an Hacker News comment from 2025), fast copy-on-write cloning in 2017, and "Backtrack" (rewind without a new cluster) in 2018 — none of which this 2020 lecture, focused purely on the 2017 SIGMOD paper's core replication design, needed to cover.
- **Aurora won the SIGMOD Systems Award in 2019** specifically for "fundamentally redesigning relational database storage for cloud environments" (Wikipedia) — independent confirmation that the academic database community regarded this design as a genuine, durable contribution, not just a one-off engineering win.
- **A widely repeated misconception, debated on Hacker News (2025, in a thread on "We were wrong about GPUs"), is about exactly what Aurora is**: some practitioners describe it as "not a database but a scalable storage layer decoupled from the query engine," while AWS's own documentation calls it "a fully managed relational database engine... with a high-performance storage subsystem" — i.e., Aurora genuinely is both: a modified MySQL/PostgreSQL query engine *plus* the redesigned storage layer this lecture describes, and the storage-layer design has reportedly been reused to back other AWS database products (DocumentDB, Neptune) running different query engines on top of the same underlying log-replicated storage.
- **A real operational critique from that same Hacker News thread**: Aurora charges for I/O separately from compute/storage, and a practitioner (a self-described skilled DBA) argues this pricing model makes I/O cost very hard to estimate in advance precisely *because* of the distributed, log-shipping storage layer this lecture describes — accurately predicting I/O now requires understanding page reconstruction and quorum behavior, not just traditional query-plan analysis.
- **Competitive pushback on Aurora's scalability model**: a 2019 Hacker News discussion on CockroachDB's TPC-C benchmark results explicitly contrasts Aurora's design (one writer, many read replicas, data not partitioned across nodes) with CockroachDB's approach (data actually partitioned/sharded across nodes with configurable replication), with one commenter characterizing Aurora as fundamentally "read-optimized" rather than horizontally scalable for writes — a direct, practitioner-level echo of this lecture's own observation that Aurora's storage model inherently supports only one writer.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background, this lecture maps unusually cleanly onto things you've likely already configured at a surface level without necessarily having the underlying theory: Oracle Data Guard / PostgreSQL streaming replication (log-shipping, same core idea as Aurora's redo-record shipping), read-replica routing in a Spring app (the same single-writer/many-readers split Aurora formalizes at the storage layer), and quorum-style consistency knobs in any NoSQL store you've touched (Cassandra's `QUORUM` consistency level is literally this lecture's `R`/`W` math). The open question worth deciding for yourself: for your own systems-architect roadmap, is the valuable takeaway here "learn to recognize when co-designing a storage layer with its one application is worth sacrificing general-purpose reusability" (a design-judgment skill), or "learn the specific quorum-overlap math well enough to configure it correctly in an off-the-shelf system" (an operational skill)? This lecture's content genuinely supports both, and which one matters more depends on whether you expect to be designing novel storage systems or configuring/operating existing ones like Aurora, Cassandra, or CockroachDB.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, the two specific design changes (log-only shipping, quorum writes) that together produce Aurora's claimed 35x throughput improvement over mirrored MySQL-on-EBS.
- [ ] Be able to explain why Aurora's database server normally skips quorum reads entirely, and specifically when (database-server crash recovery) it has to fall back to a quorum read.
- [ ] Be able to derive, from N=6/W=4/R=3, exactly which combinations of AZ-plus-server failures still permit reads, still permit writes, or permit neither.
- [ ] Review the undo+redo logging mechanism (Section 3) before reading about Aurora's crash-recovery log-truncation procedure (Section 8) — the latter only makes sense in terms of the former.

## Questions / things to decide for your own vault
- Do you want a cross-link added between this lecture's quorum-replication section and Lecture 6's majority-overlap section, explicitly contrasting Raft's log-consensus quorum (used to agree on a single ordered sequence of commands) with Aurora's classic NRW quorum (used to agree on the latest version of stored data)? Flagged here as a good candidate for the eventual MOC's "recurring theme" summary once Lectures 7-9 exist.
- Is it worth building a small script modeling the ~100-way parallel re-replication scenario from Section 10, to see how total recovery time scales with the number of affected Protection Groups and available network bandwidth? Flagged as optional — not built in this pass.

## Practice
- Exercises: [[Lecture 10 - Exercises]] · Answers: [[Lecture 10 - Exercises - Answers]]
- Quiz: [[Lecture 10 - Quiz]] · Answers: [[Lecture 10 - Quiz - Answers]]
- First-principles assignments: [[Lecture 10 - First-Principles Assignments]] · Answers: [[Lecture 10 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture10` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Amazon Aurora — Wikipedia](https://en.wikipedia.org/wiki/Amazon_Aurora) — used for the community-perspective section: release/feature history (PostgreSQL support, Serverless, Backtrack, fast cloning), the 2019 SIGMOD Systems Award, and the official architecture description (six-way replication across three AZs)
- [Hacker News: "We were wrong about GPUs" discussion (2025)](https://news.ycombinator.com/item?id=43053844) — practitioner debate on what Aurora architecturally is, its I/O pricing model critique, and its reuse across DocumentDB/Neptune
- [Hacker News: CockroachDB TPC-C benchmark discussion (2019)](https://news.ycombinator.com/item?id=21541002) — practitioner contrast of Aurora's single-writer, read-optimized model against CockroachDB's partitioned-write model
- [Hacker News: "Databricks in talks to acquire Neon" discussion (2025)](https://news.ycombinator.com/item?id=43899016) — note on Aurora Serverless v2's later scale-to-zero capability

## Footnotes
[^1]: Verbitski, Alexandre; Gupta, Anurag; Saha, Debanjan; et al. (2017). "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases." SIGMOD '17. https://dl.acm.org/citation.cfm?id=3056101 — the paper this lecture is based on; source of Table 1 (35x throughput comparison) and Figures 2-3 referenced throughout.
[^2]: "Awards - SIGMOD/PODS 2019." https://sigmod2019.org/awards — confirms Aurora's SIGMOD Systems Award, cited via Wikipedia's Amazon Aurora article.

## Claude's pick — what I'd flag as most important
- The single most important idea in this lecture is the **reframing of "replicate more for fault tolerance" as a network-bytes problem, not a server-count problem** — going from 4 replicas to 6 made the system *faster*, not slower, purely because what's replicated shrank from full pages to log records. That inversion of the naive intuition ("more replicas = more overhead") is the whole lecture in one sentence.
- The **deferred, on-demand log-application at the storage layer** (Section 7) is a subtle but reusable systems-design pattern: don't do work (applying log records to reconstruct a page) until something actually needs the result, and let the "something" (a read) trigger it lazily.
- The **parallel re-replication trick** (Section 10) generalizes well beyond Aurora: whenever a "failure" actually represents many small, logically independent units of lost data co-located on one physical machine, recovery time scales with how many *disjoint* machine pairs you can recruit in parallel, not with the raw data volume lost — a pattern worth recognizing in any sharded storage system's failure-recovery design.

## Related
- Previous: [[Lecture 9 - More Replication, CRAQ]] *(if built)*
- Next: Lecture 11 — Cache Consistency: Frangipani *(not yet built)*
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
