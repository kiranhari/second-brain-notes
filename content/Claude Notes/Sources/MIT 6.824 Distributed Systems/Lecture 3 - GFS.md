---
title: "Lecture 3 — GFS"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 3
tags: [book-notes, distributed-systems, gfs, storage, consistency, course-notes]
status: done
---

# Lecture 3 — GFS

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)*, Lecture 3: GFS. Instructor: Robert Morris, MIT CSAIL. Video: [Lecture 3: GFS — YouTube](https://www.youtube.com/watch?v=EpIgvowZr00), published 13 Feb 2020. Course site: https://pdos.csail.mit.edu/6.824/. Paper discussed: Ghemawat, Gobioff, Leung, "The Google File System," SOSP 2003. Fetched (transcript extracted) 2026-12-28. This note is built from the lecture's full auto-generated transcript, not a secondhand summary.

> [!summary] One-line takeaway
> GFS buys huge, cheap, automatically-sharded storage by deliberately giving up strong consistency — a single master handles naming/metadata while many chunkservers hold the 64MB data chunks, and its primary/lease write protocol trades a chance of duplicate or missing records (and a real split-brain risk) for simplicity and speed.

## Why this matters
Lecture 1 ended its "consistency" section with an abstract tension: strong consistency is correct but slow; weak consistency is fast but surprising. GFS is the course's first real system built squarely on that tradeoff, and the first of the "big storage" case studies the rest of the semester keeps returning to (Lectures 2's RPC/threads are the plumbing; GFS is the first real building). The lecture opens by walking through a *deliberately bad* replication design precisely so you recognize every one of GFS's real design choices (the master, the lease, the version number) as a direct patch over one of those failure modes.

## Direct quotes from the source
> [!quote] On the central tradeoff this whole lecture is building toward
> "if you have replication... you risk weird inconsistencies... of course clever design you can get rid of inconsistency... but if you do that it almost always requires extra work and extra... chitchat between all the different servers and clients in the network that reduces performance so if you want consistency you pay for it with low performance"

> [!quote] On GFS's heretical idea
> "the paper sort of proposed a fairly heretical view that it was okay for the storage system to have pretty [weak] consistency... this paper actually does not guarantee return correct data... the hope is that they take advantage of that in order to get better performance"

> [!quote] On why a single master was an acceptable design choice
> "in a sort of academic paper you probably have some fault-tolerant replicated automatic failure-recovering master... but this paper said look you know they can get away with a single master and it worked fine"

> [!quote] On the core hazard that motivates the lease mechanism
> "if I the master sort of designated a new primary for that chunk now we'd have two primaries processing writes... totally diverging copies of the data... that's called... split brain... it's caused or it's usually said to be caused by network partition"

> [!quote] On what record append actually guarantees
> "under this scheme we have good properties for appends that the primary sent back a successful answer for, and sort of not-so-great properties for appends where the primary sent back a failure — the records, the replicas just absolutely [may] be different, all different sets of replicas"

## The chapter in full (so you never need to go back to the source)

### 1. Setting the scene: why big storage systems are hard (0:00–15:04)
Morris frames the whole semester's "big storage" thread before touching GFS specifically. Storage turned out to be the one abstraction that generalizes incredibly well across distributed systems — rather than every system needing its own bespoke data-movement design, a huge amount of distributed-systems thought has gone into either building good storage systems, or building other systems (MapReduce, BigTable, etc.) that simply assume a well-behaved big storage system sits underneath them. GFS is a good vehicle for this because it is "reasonably straightforward and easy to understand," touches the course's recurring themes (parallel performance, fault tolerance, replication, consistency) from hardware all the way up to the application, and — unlike many academic systems — was a real, successful, long-lived production design.

**The narrative loop that recurs "many times" in this course:**
1. The starting point is almost always **performance** — harness hundreds of machines to get a huge amount of work done.
2. The natural move is **sharding** — split data across many servers so you can read/write many of them in parallel.
3. At that scale, "you're just gonna see constant faults" — thousands of servers means failures are hourly/daily events, so you need **automatic fault tolerance**, with no human needed to intervene per failure.
4. The most powerful way to get fault tolerance is **replication** — keep two or three copies so one failing doesn't lose data.
5. The instant you have replication, **if you're not careful the copies drift out of sync** — "what you thought was two interchangeable replicas... what you get back depends on which one you talk to."
6. Fixing that drift (getting **consistency**) is possible with clever design, but "almost always requires extra work and extra chitchat between all the different servers and clients" — which costs you the performance you started out chasing.

This is the tension the entire lecture is really about: **you rarely get to keep all of performance, fault tolerance, and strong consistency at once.**

**The intuitive model of strong consistency.** Think of a single, single-threaded server with one copy of the data, processing client requests one at a time to completion. Two useful properties fall out of this mental model:
- Concurrent requests can be processed in *either* order, but **whichever order the server actually picks determines the one correct answer** for every subsequent read — there's no "right" order a priori, only consistency with *some* valid serial order.
- Every later read must reflect every earlier completed write, in the order the server actually executed them.

Morris's worked example: client 1 writes X=1 and client 2 writes X=2 concurrently; if client 3 reads afterward and sees 2, then client 4 reading afterward had also better see 2 — not 1 — because the single-server model says the writes happened in *some* definite order, and every subsequent read must agree with that order, whichever it was.

**Why you can't stop at a single server**: it has terrible fault tolerance — one disk or one machine dying loses everything. So real systems replicate. And replication is "where all the problems start leaking in."

**The deliberately bad replication design (11:04–15:04)**, presented as a warning for exactly what GFS has to avoid: two servers, each with a full copy of the key/value table. For fault tolerance, *every* write must reach both servers, and *either* server alone must be able to answer reads (otherwise losing one server loses availability). The problem: nothing in this design forces the two servers to apply concurrent writes **in the same order**.
- Client 1 writes X=1, client 2 writes X=2, concurrently, to both servers.
- If server A's network happens to deliver client 1's packet first, A ends at X=1.
- If server B's network happens to deliver client 2's packet first, B ends at X=2.
- A client reading from A sees 1; a client reading from B sees 2 — even though the single-server mental model says *all* clients should agree on one final value.
- **A "fix" that doesn't actually fix it**: always read from server 1 if it's up, otherwise server 2. This avoids the two-readers-disagree problem *as long as server 1 stays up* — but the instant server 1 crashes, every client's answer can suddenly flip from 2 to 1 (or vice versa) **with no write having happened at all**, which is just as impossible under the single-server model as the original bug.
- Morris's conclusion: fixing this for real "requires more communication... and because of the... inevitable cost... there's a whole range of different solutions" offering different consistency/performance tradeoffs — which is exactly the landscape GFS sits inside, with "better but not perfect" behavior.

### 2. Where GFS came from, and what it deliberately didn't try to be (15:04–23:40)
**Context, circa 2003**: the web was exploding, and decades of academic distributed-systems research existed but had seen little industrial use — GFS (and this paper) was one of the first times those ideas got applied at genuinely huge scale. Google had enormous datasets that couldn't fit on one disk — full web crawls, (later) YouTube video, MapReduce intermediate files, and huge server log files kept for later analysis — and needed both bulk storage and *fast parallel* access (e.g., for MapReduce).

**Goals:**
- **Big and fast.** GFS automatically splits every file across many servers (sharding is automatic, not something each application team re-invents).
- **Global/shared.** One company-wide, general-purpose file system, so that if one team crawls the web, another team can simply read those files (access-controls permitting) instead of every team building its own bespoke storage.
- **Automatic fault recovery.** With hundreds of servers, a human walking to the machine room per failure is not viable.

**Explicit non-goals** (these matter as much as the goals, because they explain every subsequent design shortcut):
- **Single data center only** — no attempt to replicate across distant sites; a valuable but much harder goal left for later systems/lectures.
- **Internal use only** — GFS was never sold directly to customers; it was infrastructure for Google's own engineers (though products built on top were sold).
- **Tailored for big, sequential reads/writes**, not small random-access records (contrast: a bank's balance database, which GFS explicitly is not trying to be).
- **Throughput-oriented, not low-latency** — "batch flavor," optimized for big multi-megabyte operations, not snappy small ones.

**Why this paper mattered despite modest technical novelty.** Published at SOSP 2003 (the top systems conference), none of GFS's individual ideas (sharding, replication, fault tolerance) were new — but the paper described a system *actually running* at a scale (hundreds of thousands of machines, eventually) far beyond anything academia had built, grounded in real production experience about what did and didn't work and what was cost-effective.

**The paper's most controversial move: tolerating weak consistency on purpose.** The academic mindset at the time was that a storage system *should* return correct data — "why build a system that returns the wrong data?" GFS's authors instead argued it was *okay* for the system to sometimes serve imperfect data, betting that the performance win was worth it. Morris's cynical gloss: on the public web, almost nobody will notice if one of 20,000 search results is missing or reordered — unlike, say, a bank balance, which absolutely cannot be wrong. GFS pushes some of the burden back onto applications: the paper recommends applications attach **checksums and clearly marked record boundaries** to their own data, so they can detect and recover from GFS occasionally serving imperfect data.

**A second controversial choice: a single master**, where an academic paper of the era might have proposed a fault-tolerant, replicated, automatically-recovering cluster of masters. GFS's authors found a single master "worked fine" for their purposes — simpler, at the cost of some fragility addressed later in the lecture (and exposed starkly in the retrospective at the end).

### 3. Architecture: clients, one master, many chunkservers (23:40–31:40)
This is Figure 1 of the paper. Hundreds of **clients** talk to one logical **master** (which may have standby replicas) and many **chunkservers** (each typically with one or two disks). The clean separation: **the master only knows naming/location — where chunks live; chunkservers only know how to store raw chunk data.** These two concerns can be designed almost completely independently.

- Every file is divided into fixed-size **64MB chunks**. A 1GB file might have its first chunk on one set of servers, second chunk on another, etc. To read any byte range, a client must first ask the master which chunk(s) contain it, then go talk directly to a chunkserver.

**Master metadata — two tables that matter for understanding consistency and fault behavior:**

| Table | Maps | Example entry |
|---|---|---|
| File table | file name → array of chunk handles | `"webcrawl.txt"` → `[H1, H2, H3, ...]` |
| Chunk table | chunk handle → chunk metadata | `H7` → `{servers: [S3,S9,S12], version: 4, primary: S9, lease expiry: t+60s}` |

**What's stored where — the master's memory vs. disk split** (Morris works this out live, flagging his own uncertainty on a couple of entries):

| Field | Volatile (RAM only) or non-volatile (also on disk)? | Why |
|---|---|---|
| Array of chunk handles per file | **Non-volatile** — must survive a reboot | There's no other way to recover which chunks make up a file if the master forgets |
| List of chunkservers holding each chunk | **Volatile** — not written to disk | On reboot, the master just asks every chunkserver what it holds (a "heartbeat"-style exchange) and rebuilds this live |
| Chunk version number | **Non-volatile** | Needed to distinguish a chunkserver with a stale, out-of-date copy from one with the current copy — this distinction must survive a master crash or you could mistake stale data for fresh |
| Identity of the primary | **Volatile** | If the master forgets, it can safely wait out the lease (60s) and then know for certain no old primary is still active, before picking a new one |
| Lease expiration time | **Volatile** | Same reasoning as primary identity |

**Why a log instead of a B-tree/database on disk**: appending to a sequential log file is a single efficient write (no disk-seek cost); a B-tree/hash-table-style on-disk structure would require seeking to a random location for every update. The cost of this choice: replaying the entire log from the beginning of time on every reboot would be far too slow after years of operation, so the master also periodically **checkpoints** its full state to disk (which itself takes real time — seconds to perhaps a minute); on restart it loads the most recent checkpoint and replays only the log entries written after that checkpoint. This implicitly caps how fast the master can make metadata-changing decisions, since every metadata change (new chunk, new version number) must first be durably logged.

### 4. The read path (31:40–39:44)
1. The application has a file name and byte offset/range in mind. The client library divides offset by 64MB to compute the chunk index, then asks the **master** for the chunk handle and the list of chunkservers holding it.
2. The master looks up the file table (file name → chunk array), indexes into the right chunk, looks up the chunk table (chunk handle → server list), and returns the handle + server list to the client.
3. The client **caches** this chunk-handle-to-server mapping — if it reads the same chunk again (e.g., in repeated 64KB sub-reads), it doesn't need to re-ask the master every time.
4. The client picks one of the returned chunkservers — the paper says clients try to guess which replica is topologically closest (same rack/switch) — and sends it the chunk handle + offset directly.
5. The chunkserver stores each chunk as an ordinary file in the local Linux filesystem, named by its chunk handle; it simply opens that file and returns the requested byte range.
6. **Reads that span a chunk boundary** are split by the client-side GFS library into two (or more) separate reads, each resolved against the master and then fetched from (potentially different) chunkservers, then stitched back together into one buffer before returning to the application — the application itself never thinks in terms of chunks at all, only file names and byte offsets.
7. **Replicas are not guaranteed to be identical** (this is foreshadowed here and becomes central in the write-path discussion) — "notionally they're all supposed to be replicas... [but] they're not necessarily identical," and applications are expected to be able to tolerate this.

### 5. The write path: record append, primary election, and the lease (39:44–1:01:40)
The lecture focuses specifically on **record append** (the client interface GFS emphasizes): "append this buffer of bytes to this named file," rather than a generic positioned write.

**Step 1 — find the primary (or elect one).** The client asks the master to append to a named file; the master must tell it who holds the file's last chunk, because the client itself may not know how long a heavily-contended file currently is.

**Case: no primary currently assigned for this chunk.** The master must:
1. **Find up-to-date replicas** — a replica is "up to date" only if its stored version number for this chunk equals the master's own remembered current version number. This matters because a chunkserver that was offline for a while (days, say) may be holding a *stale* copy from before it went down — version numbers are exactly how the master tells a current replica apart from a stale one, which is precisely why version numbers must be non-volatile (surviving a master crash is what keeps this distinction meaningful).
2. If **no** chunkserver reports back the current version (e.g., right after a building-wide power failure, while servers are still rebooting at different rates), **the master simply waits** rather than risk treating a stale replica as current — Morris is explicit that the master "will wait forever" rather than ever serve a known-stale chunk as if it were fresh.
3. Once enough up-to-date replicas are found, the master **picks one as primary**, the rest as secondaries, **increments the version number and writes it to disk** (so even a master crash immediately afterward won't lose track of this upgrade), and tells all of them (primary + secondaries) the new version number, which they also persist to disk.
4. The master grants the primary a **60-second lease** — permission to act as primary only until that lease expires.
5. (Morris flags, live and honestly, a genuine ambiguity he's not 100% sure the paper resolves cleanly: exactly which order the master writes its own version-number update to disk relative to notifying the primary/secondaries and waiting for their acknowledgment. He walks through why naively doing it in either order has an edge case that doesn't fully hold together, and leaves it as an open question — a rare, valuable moment of "the paper doesn't spell out every detail, and that's worth noticing.")

**Case: a primary already exists for this chunk.** The master simply returns the existing primary/secondary identities with **no version-number change at all** — the version number only increments when a *new* primary is being designated.

**Step 2 — the actual append, once a primary is known (Figure 2 of the paper):**
1. The client pushes a copy of the data it wants appended to **all** replicas (primary and every secondary) — each writes it to a **temporary location**, not yet appended to the file.
2. (An important nuance raised in Q&A: the paper actually describes the data being pushed along a **chain** — client sends to the nearest replica, which forwards to the next, and so on — specifically to avoid saturating any one inter-switch link, rather than every replica independently receiving a copy straight from the client.)
3. Once all replicas have acknowledged holding the data, the client sends a separate control message to the **primary**: "please append this."
4. The primary may be fielding append requests from many different clients concurrently; it picks **some serialization order**, and for each request in that order: looks at the current end-of-chunk offset, checks there's enough room left in the 64MB chunk, writes the record at that offset, and tells every secondary to write the *same* record at the *same* offset.
5. Each secondary either succeeds (replies yes) or fails (e.g., out of space, disk error, dropped network message — replies no or doesn't respond). **The primary only replies "success" to the client if every secondary said yes.** If even one secondary failed, the primary replies "no" to the client.

**The critical, intentional wrinkle**: when the primary replies "no," it does **not** roll back the secondaries that *did* succeed. The replicas that successfully wrote the record keep that data; only the replica(s) that failed are missing it. The paper's own stated expectation is that the client, on receiving an error, simply **restarts the entire append protocol from step 1** (re-asking the master for the current last chunk) rather than trying anything cleverer like explicit rollback or retry-in-place.

**Consequence**: since a retried append gets a *new* offset (whatever the chunk's end happens to be by then), a failed append's partially-written data is never overwritten or cleaned up — it just sits at its original offset in whichever replicas received it, as a kind of **padding/garbage region** that differs between replicas. Reading the same logical file through different replicas can therefore yield genuinely different byte sequences: in Morris's worked example (appending A successfully, then B with one secondary failing, then C), reading replica 1 might show `A, B, C`; reading replica 2 might show `A, [blank padding], C, B` (B retried and landed later); reading replica 3 might show `A, C, B`. Every replica agrees on which records exist (eventually, once retries succeed), but **not on their order or exact byte offsets** — this is literally the "duplicate records, and gaps/padding" behavior the paper warns applications to expect and defend against with their own checksums/record markers.

### 6. Split brain and the lease mechanism (1:01:40–1:07:25)
**The failure mode the lease exists to prevent.** Suppose the master is periodically pinging the primary to check it's alive, and the primary stops responding. The naive fix — "immediately designate a new primary" — is unsafe, because the master's inability to reach the primary might mean the primary is dead, **or** it might mean only the *master-to-primary* network path is broken while the primary is alive and well, still happily serving other clients. If the master designates a second primary in that second scenario, **both primaries now accept writes independently**, and their copies of the chunk diverge with neither one aware the other exists. This specific failure — two components each unilaterally acting as sole authority, unaware of each other, typically due to a **network partition** — is named explicitly on the board: **split brain**.

Morris also walks through a subtler variant: even if the master is scrupulously careful to always tell clients the current primary, a **stale, in-flight network message** can still cause the same problem. If the master decides to switch primaries and sends out "new primary is server 2" to new askers while an old, already-sent "primary is server 1" message is still in flight to some other client, that client will act on stale information and send a write to the old primary — which (per the scenario) might still be alive and willing to serve it — producing exactly the same divergence.

**The fix: time-limited leases, not liveness checks.** The master never designates a primary unconditionally — only for a bounded lease (60 seconds in the lecture's running example). A primary is contractually obligated to **stop serving any requests the instant its own lease clock expires**, with no need to hear from the master to know this. Consequently, if the master can't reach a primary and wants to replace it, it doesn't need to *confirm* the old primary is dead — it only needs to **wait out the remainder of the lease period**. After that wait, the master can be certain the old primary has unilaterally stopped acting as primary (even if it's actually still alive and simply ignoring requests), and only then can it safely designate a new one without any risk of two primaries operating concurrently. The lease converts "detect the failure" (hard, maybe impossible under partition) into "wait out a bounded timer" (easy, always works).

### 7. What a genuinely strongly-consistent redesign would need (1:15:56–1:20:13)
A student asks what it would take to upgrade this design to the "no surprises" single-server mental model from the start of the lecture. Morris is candid that he doesn't have a full answer (building strong consistency properly is "an entire new complex design"), but lists the specific gaps GFS's design leaves open — material that doubles as a preview of what Labs 2–3 (Raft, then a replicated key/value store) will actually require you to build:
1. **Duplicate detection at the primary** — so a retried append (after a prior failure) doesn't get appended twice.
2. **Secondaries must actually execute what the primary tells them**, rather than being allowed to simply fail/error out with no consequence — if a secondary has permanently failed (disk unplugged), there needs to be an explicit mechanism to *remove* it from the replica set, rather than silently tolerating partial application of an operation.
3. **Don't expose data to readers until success is certain** — this likely requires something like **two-phase commit**: a first round where the primary asks "can you do this?" and secondaries merely *promise* without executing, and only once *all* promise does the primary tell everyone to actually commit — named explicitly in the lecture as "two-phase commit," "the way a lot of real-world... strongly consistent systems work."
4. **Explicit resynchronization on primary failover** — when a primary crashes mid-operation, the new primary (one of the former secondaries) must reconcile the *tail* of its operation history against the other secondaries before resuming service, since the crash may have happened mid-replication.
5. **Reads must be routed through a lease-protected path too** — either all reads go through the primary (the only party that reliably knows what's actually been committed), or secondaries need their own lease-like mechanism establishing when they're allowed to answer a read at all.

Morris notes this list was essentially built by reasoning backward from what Labs 2 and 3 (Raft, then a replicated fault-tolerant key/value store) require you to implement — i.e., **this is literally the syllabus for the rest of the semester's programming labs**, derived directly from GFS's own gaps.

### 8. Retrospective: how GFS actually aged at Google (1:20:13–end)
Morris points to a retrospective interview/article about GFS's first 5–10 years in production. High-level verdict: **tremendously successful** — widely used across Google, and a foundational layer for other major systems (BigTable was built as a layer on top of GFS; so was MapReduce). But several real limitations emerged at scale:
- **The single master ran out of memory.** As Google's data and file count grew, the master's in-RAM per-file/per-chunk metadata eventually couldn't fit even with more RAM added — there's a hard ceiling on how much RAM one machine can hold.
- **The single master also became a request-rate bottleneck** — a lone master's kernel/network stack can only process so many requests per second from thousands of concurrent clients, especially once writes (which must hit disk) are in the mix.
- **Some applications genuinely struggled with the odd semantics** (duplicate records, padding, order differing by replica) that the lecture spent most of its time walking through.
- **No automatic master failover.** The original design required *human intervention* to replace a permanently crashed master — which could take "tens of minutes or more," far too slow a recovery time for some applications.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Chunk | 64MB fixed-size piece of a file; GFS's unit of storage, replication, and location tracking | Any system built on a chunked/sharded storage model |
| Master | Single server holding file→chunk and chunk→location/version/primary/lease metadata, in RAM + logged to disk | Contrast with Raft's replicated, fault-tolerant coordinator (Lab 2) |
| Chunkserver | Stores chunk data as ordinary Linux files; dumb relative to the master, "smart" relative to raw disk | — |
| Version number | Master-assigned, non-volatile per-chunk counter distinguishing up-to-date replicas from stale ones | Analogous to Raft's term numbers |
| Primary / lease | One chunkserver temporarily authorized (60s) to serialize and coordinate writes for a chunk | Primary-backup replication (Lecture 4) |
| Record append | GFS's signature write operation: "append this data somewhere in this file," offset chosen by the primary | Contrast with a positioned `write(offset, data)` |
| Split brain | Two components each unilaterally believing they're the sole primary, usually from a network partition | Any leader-election design (Raft, Lecture 5+) |
| Weak/defined consistency | GFS may expose duplicate, padded, or differently-ordered data across replicas; apps must tolerate it via checksums/markers | Contrast with Lecture 1's strong-consistency spec |
| Two-phase commit | Named as the missing ingredient for turning GFS into a strongly consistent system: promise-then-commit in two rounds | Distributed transactions, later lectures |
| Checkpoint + log | Master persists metadata via append-only log (fast writes) plus periodic full checkpoints (bounded recovery time) | Any system with a write-ahead log |

## Explain it simply (the Feynman test)
Imagine a huge shared filing cabinet system for an entire company. There's one **front-desk clerk** (the master) who doesn't hold any of the actual paper — they just keep an index card for every document saying which storage room (chunkserver) and which shelf (chunk) it's on. The actual paper lives in dozens of storage rooms, each run by its own storage clerk who just fetches whatever folder you ask for by its label.

To **read** something, you ask the front-desk clerk "where's page 500 of the quarterly report?" They look it up on their index card, say "storage room 7, shelf 12," and you walk over yourself and ask that storage clerk directly — the front desk never touches the actual paper.

To **add a new line to a shared log file** (record append), it's trickier, because lots of people might be scribbling onto the same growing log at once. So one of the storage rooms holding that log gets temporarily deputized as the "boss copy" (the primary) for the next 60 seconds (the lease) — like a librarian who's allowed to decide the exact order everyone's new entries get written in, for one minute, after which someone else has to be re-deputized. Everyone sends their new entry to the boss copy *and* every backup copy; only if *every single copy* confirms "got it, written" does the boss tell you "success." If even one backup messes up, the boss says "sorry, try again" — but critically, **the copies that already wrote your entry don't erase it**. So if you retry, your entry might now exist *twice*, in different spots, across different storage rooms. That's exactly the "weird but tolerated" behavior the lecture spends so much time on — GFS trades a small, bounded amount of occasional duplication/disorder for not having to do the slow, careful bookkeeping that would prevent it entirely.

**Split brain, simply**: imagine the front-desk clerk tries calling the boss copy's storage room and gets no answer, so they deputize a *different* room as the new boss — but it turns out the first boss room's phone line (not the room itself) was just broken, and it's still happily taking requests from people who haven't heard about the switch yet. Now you have two "boss" rooms simultaneously accepting different scribbles with nobody comparing notes — that's split brain. The fix isn't "call harder to check if the old boss is really dead" (you can't reliably tell a dead room from a room with a broken phone) — it's "every boss's deputization automatically expires after one minute, no phone call needed," so the front desk just has to **wait out the clock** before it's ever safe to deputize someone new.

## First-principles breakdown

**Claim examined**: "GFS getting away with weak consistency and a single master was a reasonable engineering tradeoff, not a flaw."

1. **Plain restatement**: GFS deliberately allows readers to sometimes see duplicate, missing, or differently-ordered data across replicas, and relies on one unreplicated master for all metadata — in exchange for a much simpler, faster system than one that guaranteed neither of these shortcuts.
2. **Decomposition into ground truths**: this tradeoff is only "reasonable" if (a) the actual cost of occasional inconsistency to the applications using the system is low (true for a web index with 20,000 results; false for a bank balance), and (b) the actual cost of the single master's limits (RAM ceiling, request-rate ceiling, slow manual failover) stays below whatever workload Google was actually running at the time. Both of these are *empirical, workload-dependent* facts, not universal truths about distributed storage.
3. **Empirical vs. narrative**: the lecture's own retrospective section is the evidence here, and it's genuinely mixed — the design held up for "the first five or ten years," which is a real, substantial success, but the *exact* failure modes the design accepted up front (master memory, master request rate, manual failover time) are precisely what eventually forced Google to retire GFS in favor of Colossus. This is not a story where the tradeoff was simply "worth it" forever; it was worth it for a bounded period, under bounded scale, and the paper itself seems aware of this (it explicitly scopes GFS to a single data center and to Google's own internal, sequential-batch-heavy workloads).
4. **Rebuilt plainly**: a single point of coordination (the master) and a weak consistency model are both bets that a *specific* set of workload characteristics (huge sequential files, tolerant applications, one data center) will hold long enough to be worth the simplicity they buy. Neither choice is "correct" or "wrong" in the abstract — they're correct exactly as long as the assumptions behind them hold, and the retrospective shows precisely the moment (growth in file count and client load) at which those assumptions stopped holding.
5. **Boundary this reveals**: any claim that "system X's design choice was good" implicitly carries an unstated scale and workload envelope. The honest version of "GFS's single master was a good design" is "GFS's single master was a good design for Google's workload and scale circa 2003–2010" — which is exactly the boundary the lecture's own retrospective names (RAM limits, request-rate limits) as the point where the original bet stopped paying off.

**Claim examined #2**: "The lease mechanism solves split brain."

- **Ground truth**: in an asynchronous network, you cannot distinguish "the remote machine crashed" from "the network between us is broken" from the sender's side alone — this is a basic, unavoidable fact about distributed systems (closely related to the FLP impossibility result and the broader "you can't reliably detect failure, only time it out" principle this course will return to repeatedly).
- **Chain**: since you can't *detect* that the old primary has truly stopped, the only sound move is to design the primary to **unilaterally self-disqualify** after a fixed, mutually-known deadline, removing the need for detection entirely. The master doesn't need to know the old primary stopped acting as primary — it only needs to know that *enough time has passed* that the old primary is contractually required to have stopped itself.
- **Boundary**: this only works because the lease duration is short and known to both sides, and because the primary's own clock is trusted to roughly track real time. If clocks could drift arbitrarily, or if a "dead" primary could somehow keep serving past its lease due to a stuck clock, the whole guarantee collapses — which is exactly why real systems built on this pattern (Raft's leader leases, for instance) have to be careful about clock synchronization assumptions, a subtlety GFS's own lecture treatment glosses over but that later lectures will make explicit.

## Visual representation

### GFS architecture (Figure 1 of the paper, 23:40–31:40)
```mermaid
flowchart TD
    subgraph Clients["Hundreds of clients"]
        C1[Client 1]
        C2[Client 2]
    end

    M["Master\nfile table: name -> chunk handles (NV)\nchunk table: handles -> servers (volatile),\nversion (NV), primary (volatile), lease (volatile)"]

    subgraph Chunkservers["Chunkservers (hundreds, 1-2 disks each)"]
        S1[(Chunkserver 1)]
        S2[(Chunkserver 2)]
        S3[(Chunkserver 3)]
    end

    C1 -->|"1. file name + offset"| M
    M -->|"2. chunk handle + server list"| C1
    C1 -->|"3. read/write chunk directly"| S1
    C1 -.->|caches handle->servers mapping| C1

    S1 -.->|heartbeat: what chunks do I hold| M
    S2 -.->|heartbeat| M
    S3 -.->|heartbeat| M

    M -->|"log + periodic checkpoint"| MDisk[(Master's own disk)]

    style M fill:#333,color:#fff
```

### Record-append write path (Figure 2 of the paper, 39:44–1:01:40)
```mermaid
sequenceDiagram
    participant Client
    participant Master
    participant Primary
    participant Secondary1
    participant Secondary2

    Client->>Master: Append to file F — who holds the last chunk?
    alt No primary yet for this chunk
        Master->>Master: find up-to-date replicas (match version #)
        Master->>Master: pick primary, increment version, persist to disk
        Master->>Primary: you are primary, version N, 60s lease
        Master->>Secondary1: you are secondary, version N
        Master->>Secondary2: you are secondary, version N
    end
    Master-->>Client: primary = P, secondaries = [S1, S2]

    Client->>Primary: push data (temp location)
    Client->>Secondary1: push data (temp location)
    Client->>Secondary2: push data (temp location)

    Client->>Primary: please append this record
    Primary->>Primary: pick offset (serializes concurrent appends)
    Primary->>Secondary1: write record at offset X
    Primary->>Secondary2: write record at offset X
    Secondary1-->>Primary: ack (or fail)
    Secondary2-->>Primary: ack (or fail)

    alt All replicas acked
        Primary-->>Client: success
    else Any replica failed
        Primary-->>Client: failure (successful replicas KEEP their write!)
        Note over Client: client restarts whole append from step 1 -> new offset -> possible duplicate/padding across replicas
    end
```

### Split brain and the lease fix
```mermaid
flowchart LR
    A["Master can't reach Primary\n(network partition OR primary is dead — indistinguishable)"] --> B{Naive fix:\nimmediately pick new primary?}
    B -->|Yes, unsafely| C["Two primaries both accepting writes\n= SPLIT BRAIN, diverging data"]
    B -->|No — wait out the lease| D["Old primary's lease expires;\nit self-disqualifies, no detection needed"]
    D --> E["Only now is it safe to\ndesignate a new primary"]
```

## Worked example — built directly in your vault
Built `Examples/Lecture3-gfs-master-metadata.md`: a concrete, filled-in instance of the master's two metadata tables (file table + chunk table) for a small 3-chunk file, showing exactly which fields are volatile vs. non-volatile per the lecture's own reasoning (Section 3 above), plus a step-by-step trace of what changes in those tables across (a) a normal record append, (b) a master reboot, and (c) a primary-reassignment-after-timeout — so you can see the abstract table definitions actually mutate across the scenarios the lecture describes only in prose.

## Real-world implementation guide
GFS itself is 2003-era, single-datacenter infrastructure you won't be deploying directly — but its design *pattern* (a cheap, authoritative metadata service + dumb, horizontally-scaled data servers + lease-based mutual exclusion) recurs constantly in systems you will build or operate, including work adjacent to your [[project_dsa_architect_roadmap|DSA/System Design roadmap]] and your Java/Spring/Oracle background:
1. **Separate naming/metadata from bulk data storage explicitly**, the way GFS splits master vs. chunkserver — in a Spring-based system this is the difference between a lightweight metadata table (in Oracle/Mongo) pointing at object keys, and a blob store (S3-like) holding the actual bytes; don't let one service do both jobs if the data is large and the metadata is small and hot.
2. **Treat "cannot reach node X" as fundamentally ambiguous** (dead vs. partitioned) in any leader/primary design you build — never let a coordinator unilaterally promote a new leader without either a lease the old leader is contractually bound to respect, or a quorum-based mechanism (Raft, covered in Lab 2) that makes dual-leadership provably impossible rather than just unlikely.
3. **Decide, explicitly and up front, which operations in your system can tolerate GFS-style "fuzzy" results** (occasional duplicates, reordering) versus which need the two-phase-commit-style guarantees Morris sketches in Section 7 — don't discover this distinction in production the way GFS's own users eventually did (per the retrospective).

Checklist for this week:
- [ ] Read the actual 2003 GFS paper (Ghemawat, Gobioff, Leung) end to end — this lecture assumes it, and Figure 1/Figure 2 referenced throughout this note are the paper's own diagrams.
- [ ] Walk through `Examples/Lecture3-gfs-master-metadata.md` and, for each of the three scenarios (append, reboot, primary reassignment), predict which table fields change *before* reading the worked trace — then check your prediction against the volatile/non-volatile table in Section 3.
- [ ] In your own words, write down one place in a system you've worked on (Oracle/Mongo-backed, Spring) where a "retry after failure" path might silently create a GFS-style duplicate — is there a safeguard (idempotency key, unique constraint) that already prevents it, or not?

## What the source doesn't tell you — community perspective (Wikipedia, ACM Queue, Hacker News; 2024–2026)
- **GFS was retired in 2010, replaced by Colossus** — confirming, from outside the lecture, exactly the retrospective Morris summarizes: the single-master limitations (metadata RAM ceiling, request-rate ceiling) that the lecture names as GFS's biggest weaknesses were real enough that Google eventually built a successor rather than patching GFS indefinitely. *(Source: Wikipedia, "Google File System.")*
- **The actual retrospective article the lecture references** is very likely McKusick & Quinlan, "GFS: Evolution on Fast-Forward," *ACM Queue* 7(7), 2009 — a Hacker News thread ("Origin and Evolution of the Google File System (GFS)") links to exactly this piece, and it independently covers the same themes the lecture's retrospective section hits: GFS's single-master design, its weak consistency model, and the operational pain points that eventually motivated Colossus. This is good independent confirmation that Morris's summary is faithful to Google engineers' own stated account, not an outside guess.
- **GFS's performance numbers put real floors under "batch, not low-latency."** Benchmarks cited on Wikipedia (from the original paper, for a 15-server deployment) show ~80–100MB/s read throughput, only ~30MB/s write throughput, and a notably slower ~5MB/s for appending to existing files — directly bearing out the lecture's claim that GFS trades per-operation latency for aggregate throughput, and that appends (the operation the lecture spends the most time on) were the *slowest* of GFS's basic operations, not an incidental detail.
- **Open question the lecture explicitly leaves unresolved**: Morris himself says he isn't certain whether the master writes its own version-number update to disk before or after notifying the primary/secondaries of a new primary assignment, and flags that he doesn't think either ordering fully closes the gap on its own. This is a genuine, lecturer-acknowledged ambiguity in a widely-taught paper — worth remembering that even a "solved," heavily-cited systems paper can have corners that remain genuinely unclear even to an expert instructor, which is itself a useful calibration on how much confidence to place in any single paper's description of its own edge cases.

## Deeper commentary — how this applies to your setup specifically
The master/chunkserver split and the lease-based mutual-exclusion pattern map directly onto your [[project_dsa_architect_roadmap|DSA + System Design architect roadmap]]: any system-design-interview prompt involving "a service that needs one authoritative coordinator plus many interchangeable workers" (job schedulers, distributed caches, sharded databases) is testing exactly this pattern, and the specific failure mode to name out loud in an interview is split brain, with the fix being a lease or a quorum, not a liveness ping. Given your Oracle/Mongo background: Oracle's own primary/standby replication and Mongo's replica-set primary election both face this *exact* problem (can't distinguish "primary is down" from "network to primary is down"), and both solve it with variations on the same idea — Mongo's replica sets use a *quorum-based* election (a majority of nodes must agree before a new primary is elected) rather than GFS's simpler single-master-grants-a-lease approach, precisely because Mongo doesn't have GFS's luxury of one trusted, always-correct arbiter. Worth sitting with that contrast: GFS's single master makes the lease approach simple but reintroduces a single point of failure (per the retrospective); Raft/Mongo-style quorum election removes that single point of failure but requires more machinery (the entire subject of Lab 2).

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Read the 2003 GFS paper (Ghemawat, Gobioff, Leung), focusing on Figure 1 (architecture) and Figure 2 (write control/data flow) referenced repeatedly in this note.
- [ ] Walk through `Examples/Lecture3-gfs-master-metadata.md` and verify your own volatile-vs-non-volatile predictions against the table in Section 3 of this note.
- [ ] Identify, in your own prior work, one place where a client-side retry-after-failure could silently produce a GFS-style duplicate, and whether an idempotency safeguard already exists there.

## Questions / things to decide for your own vault
- Whether to build a small, toy "pseudo-GFS" (master + 2 chunkservers, in-memory, no real networking) later in this vault, as a hands-on bridge toward Lab 1/2's real distributed implementations — this lecture's content would support it but it's a bigger lift than Lecture 1's sequential word-count example.
- Whether to track, as a running cross-lecture note, every place this course names a specific "ground truth" about distributed systems that recurs (e.g., "you can't distinguish crash from partition," introduced concretely here) — GFS's lease is the first clean worked example of this; Raft will almost certainly restate it.

## Practice
- Exercises: [[Lecture 3 - Exercises]] · Answers: [[Lecture 3 - Exercises - Answers]]
- Quiz: [[Lecture 3 - Quiz]] · Answers: [[Lecture 3 - Quiz - Answers]]
- First-principles assignments: [[Lecture 3 - First-Principles Assignments]] · Answers: [[Lecture 3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/mit-6824/lecture3` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Google File System — Wikipedia](https://en.wikipedia.org/wiki/Google_File_System) — retirement in favor of Colossus (2010), benchmarked throughput numbers, design/interface summary
- [Origin and Evolution of the Google File System (GFS) — Hacker News discussion](https://news.ycombinator.com/item?id=4526499) linking to [McKusick & Quinlan, "GFS: Evolution on Fast-Forward," ACM Queue 7(7), 2009](http://queue.acm.org/detail.cfm?id=1594206) — likely the retrospective article the lecture itself references

## Footnotes
[^1]: Ghemawat, Sanjay; Gobioff, Howard; Leung, Shun-Tak. "The Google File System." SOSP 2003. Referenced throughout the lecture as "the paper," including its Figure 1 (architecture, ~23:48) and Figure 2 (write control/data flow, ~51:50).
[^2]: McKusick, Marshall Kirk; Quinlan, Sean. "GFS: Evolution on Fast-Forward." ACM Queue, 7(7), 2009. The retrospective Morris refers to at ~1:20:21 ("a link in the notes to a sort of retrospective interview about how well GFS played out over the first five or ten years of its life at Google").

## Claude's pick — what I'd flag as most important
- The lease mechanism is the single most reusable idea in this lecture: "you cannot detect failure, only time it out" is a fundamental limit of asynchronous distributed systems, not a GFS-specific trick, and it will resurface in Raft's own leader-election design (Lab 2) almost unchanged.
- The deliberately bad two-server replication example at the start (11:04–15:04) is worth re-reading on its own — it's the cleanest, smallest possible illustration of why "just keep two copies" is not automatically fault tolerance, a trap easy to fall into in real system design.
- The retrospective's specific list of what eventually broke (master RAM, master request rate, manual failover time) is a better lesson than any abstract "single points of failure are bad" platitude — it shows *exactly which* resource ran out first, which is the habit worth carrying into every future design review.

## Related
- Previous: [[Lecture 2 - RPC and Threads]]
- Next: [[Lecture 4 - Primary-Backup Replication]]
- MOC: [[MIT 6.824 Distributed Systems - MOC]] *(not yet built — pending remaining lectures)*
