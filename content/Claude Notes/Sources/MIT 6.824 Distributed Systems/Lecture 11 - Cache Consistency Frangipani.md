---
title: "Lecture 11 — Cache Consistency: Frangipani"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 11
tags: [book-notes, distributed-systems, frangipani, cache-coherence, write-ahead-logging, crash-recovery, distributed-transactions, mit-6824]
status: done
---

# Lecture 11 — Cache Consistency: Frangipani

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 11: "Cache Consistency: Frangipani." Source: YouTube, `https://www.youtube.com/watch?v=-pKNCjUhPjQ` (fetched via auto-generated transcript, full 1:20:02 lecture, 14 Mar 2020). Course site: https://pdos.csail.mit.edu/6.824/. Assigned reading: Thekkath, Mann, Lee, "Frangipani: A Scalable Distributed File System," SOSP 1997.

> [!summary] One-line takeaway
> Frangipani gets cache coherence, atomic multi-step file-system operations, and crash recovery almost "for free" out of a single mechanism — a distributed lock service — by using the *same* locks for three different jobs: to force readers to see the latest writes (coherence), to hide a multi-step operation's intermediate states from everyone else (atomicity), and, combined with a per-workstation write-ahead log stored in the shared disk rather than locally, to let any other workstation safely finish a crashed workstation's unfinished work.

## Why this matters
This lecture is explicitly framed by the lecturer as "a fairly old distributed file system paper" worth reading not for its historical impact (it had little) but because it cleanly demonstrates three ideas that recur constantly in distributed systems — cache coherence protocols, distributed transactions, and distributed crash recovery — and, more importantly, how those three mechanisms interact and reuse each other. It sits right after the Raft/ZooKeeper/Aurora run of lectures (6–10) and right before Lecture 12's "Distributed Transactions," making Frangipani a concrete, worked bridge between consensus-style replication (locks, majorities, logs) and classic database-style transaction/recovery machinery — but applied inside a file system instead of a database.

## Direct quotes from the source
> [!quote] On why this old paper is worth reading
> "this is a fairly old distributed file system paper the reason why we're reading it though is because it has a lot of interesting and good design having to do with cache coherence and distributed transactions and distributed crash recovery as well as the interactions between them"

> [!quote] On the central caching tension
> "we absolutely want very strong consistency if the person down the hall says they've done something in the file system I should be able to see it... which means that the file system has to do something to ensure that readers see even the most recent rights"

> [!quote] On the single invariant underlying cache coherence
> "the really overriding invariant here is that no workstation is allowed to cache data to hold any cached data unless it also holds the lock associated with that data"

> [!quote] On how atomicity is obtained almost for free
> "trans Pandu's hold all the locks... an interesting thing about this use of locks is that frangipani is using locks for — almost opposite purposes — for cache coherence frangipani uses the locks to make sure that writes are visible immediately to anybody who wants to read them... this use of locks is all about making sure people don't see the writes until I'm finished with an operation"

> [!quote] On why the log lives in the shared disk, not locally
> "for extremely good reasons frangipani workstations store their logs in petal in the shared storage... if the workstation crashes its log can be gotten at by other workstations"

> [!quote] On the version-number fix for stale log replay
> "we cannot just replay workstation one's log without further thought because it may... essentially a log entry in workstation one's log may be out of date by the time it's replayed during recovery... the way frangipani solves this is by associating version numbers with every piece of data in the file system as stored in petal and also associating the same version number with every update that's described in the log"

## The chapter in full (so you never need to go back to the source)

### 0. What Frangipani is, and the three servers involved
Frangipani is a **network file system** meant to be a drop-in replacement for an ordinary local Unix file system, usable by existing, unmodified Unix programs (a text editor, a compiler) — the same kind of experience Athena's AFS gave: log in at any workstation and get your home directory and shared project directories. The system has three kinds of machines:
1. **Workstations**, each running an instance of the **Frangipani server** — a kernel module that implements the file system logic (handling `open`/`read`/`write`/`create`/`rename`/etc. system calls) and that holds almost all of the system's complexity and CPU time.
2. **Petal**, a separate, shared **virtual disk service** running on server-room machines. Petal replicates data (servers "come in pairs"; if one crashes you can still get at your data) using its own separate fault-tolerance machinery — "a lot like the chain replication kind of systems we talked about earlier" — which is explicitly out of scope for this lecture. From Frangipani's point of view, Petal is just an ordinary disk accessed over the network: you read or write a numbered block, and for the most part it behaves like "a disk drive that's used over the network by all these Frangipanis." Petal itself knows **nothing** about files, directories, or file systems — it only understands block numbers.
3. **Lock servers** — a third kind of server, logically separate (though the real system often ran lock servers on the same hardware as Petal servers). The lecture simplifies to "pretend there's one lock server," though locks could be sharded across several. The lock server holds a table of named locks (really keyed by Unix **inode numbers**, though the lecture mostly talks about them as if named by file) and, for each lock, who currently owns it (if anyone).

### 1. Design goals that shaped the architecture
The authors were researchers in a lab of roughly 50 people who wanted: (a) **shared storage** for home directories and shared project files, where "if I edit a file I'd really like the other people I work with to be able to read the file I just edited," and (b) the ability to **sit down at any workstation** (their own, a colleague's, a public one) and get the same environment. Because the user population was small and fully trusted, **the design has essentially nothing to say about security** — the lecturer notes it "would not work in an environment like Athena where you can't really trust the users or the workstations." Performance-wise, the key empirical observation was that most of the time a user mostly reads and writes *their own* files; active cross-workstation sharing is the exception, not the rule. That observation justifies aggressive local caching: after a user has used their files for a while, local cache access costs microseconds instead of the milliseconds a Petal round trip would cost.

Crucially, Frangipani supports **write-back caching**, not just read caching: creating a file, writing to it, deleting it, renaming it — as long as no other workstation needs to see the change yet, all of this is done *purely in the local cache* (new inode, new directory entry, etc.) without any immediate write to Petal. The lecturer calls this "enormously helpful for performance... like a factor of a thousand difference" versus an RPC to a server for every modification.

### 2. The decentralization consequence
Because a workstation must be able to perform operations like "create a file" entirely out of its own local cache, **all of the file-system logic and intelligence has to live in each workstation**, not in the shared Petal service — Petal, "to a first approximation," knows nothing about files or file systems at all. This has a nice scaling side effect: since most CPU time for file-system operations is spent locally, each new workstation added to the system brings its own new user's load *and* its own new CPU capacity to handle that load, giving the system "a certain degree of natural scaling scalability" — new users don't slow down existing ones (modulo the central Petal storage eventually needing to be scaled up with more storage servers).

### 3. The three challenges caching and decentralization create
The lecture frames the entire rest of the talk around three problems this architecture creates, each addressed by its own (interacting) mechanism:

**Challenge 1 — Cache coherence.** If workstation 1 creates file `/a` purely in its own cache, and workstation 2 immediately lists the root directory, workstation 2 must see the new file — "users will be very confused if... person down the hall... created a file and said oh, go read it, and then I try to read it and it's totally not there." This is the classic **cache coherence** property: even if I have a stale cached copy of something, if someone else modifies it, my cache must automatically come to reflect their change (as opposed to merely being told my copy is now invalid).

**Challenge 2 — Atomicity ("doism" in the transcript, i.e. "atomicity").** Multiple workstations may concurrently modify the *same* directory with different operations — e.g., workstation 1 creating `/a` and workstation 2 creating `/b` at the same time. Both of these touch the shared root directory's data structure. The system must make both operations appear instantaneous and non-interfering, so that the end state has both `a` and `b` existing — not a lost update where one operation's directory modification overwrites the other's.

**Challenge 3 — Crash recovery.** Because of write-back caching, a workstation might crash having made some modifications only in its local cache (and, worse, having written *some but not all* of a multi-step operation's changes back to Petal) before giving up its locks. The rest of the system must still make progress and must never see corrupted ("rekt") file-system data structures because of one workstation's crash — even though, inevitably, one workstation can crash while others keep running. (Note: "crash" here specifically means a workstation/Frangipani-server crash; Petal has its own separate, unrelated fault-tolerance story, not covered in this lecture.)

### 4. Mechanism 1 — the cache coherence protocol, driven by locks
Frangipani's cache coherence is implemented using the lock service, re-using a mechanism the system needs anyway. Each workstation's Frangipani module keeps a **lock table**: for every lock it holds, what kind of lock it is and the cached content (data blocks, directory contents, etc.) that lock protects. The lock server keeps the mirror-image table: for every named lock, who currently owns it.

**Lock modes, per workstation:**
- **Busy** — the workstation is actively in the middle of using the locked data (inside a specific system call like create/rename/read/write).
- **Idle** — the workstation finished the system call that needed the lock but **keeps holding the lock anyway**, because it's "extremely advantageous... to accumulate locks for all of the recently used files" rather than give them back immediately, since the same files are likely to be used again soon. In the common case where nobody else ever touches my files, my workstation accumulates "dozens or hundreds of locks in idle state."

**The one governing invariant:** *no workstation may hold cached data unless it also holds the lock protecting that data.* Operationally, this decomposes into two ordering rules:
1. **Acquire-before-read:** a workstation must acquire the lock from the lock server *before* it reads the corresponding data from Petal into its cache. (Acquire lock → then read from Petal.)
2. **Write-before-release:** before giving up a lock, if the cached data under that lock was modified ("dirty"), the workstation must first write the modified data back to Petal, and only once Petal acknowledges the write does it release the lock back to the lock server and erase the cache entry. (Write dirty data to Petal → then release lock.)

**The four-message coherence protocol** between a workstation and the lock server:
- **Request** — workstation → lock server: "I'd like this lock."
- **Grant** — lock server → workstation: the lock is now yours (sent either immediately, if free, or once the current holder gives it up).
- **Revoke** — lock server → the *current holder*: "someone else wants this lock, please give it up." Since workstations don't voluntarily release idle locks, the lock server must actively ask for one back when a second workstation wants it. If the lock is currently **busy** (mid-operation), the holder does *not* comply immediately — it finishes its current operation first, then transitions to idle, and only then processes the revoke.
- **Release** — workstation → lock server, in response to a revoke: sent only after the workstation has, per the write-before-release rule, flushed any dirty cached data for that lock back to Petal. The lock server, having recorded that some other workstation is waiting, replies with a **Grant** to the new requester once the release arrives.

**Worked example from the lecture:** Workstation 1 wants to read then modify file `Z`. It has no lock yet, so it sends Request → gets Grant (nobody held it) → reads `Z` from Petal → modifies it in its cache. Later, workstation 2 wants to read `Z` too: it sends Request; the lock server, seeing workstation 1 holds it, sends workstation 1 a Revoke; workstation 1 writes its modified data for `Z` back to Petal, then sends Release; the lock server then sends workstation 2 a Grant; only now can workstation 2 read `Z` from Petal — and because workstation 1 was forced to flush before releasing, workstation 2 is guaranteed to see the fresh data, never stale data. This sequencing — "the locking machinery forces reads to see the latest writes" — is the entire coherence mechanism.

**Optimizations mentioned:**
- **Lazy lock retention (idle state)** is itself described as an optimization versus the simplest possible protocol (immediate release after each use).
- **Shared (read) vs. exclusive (write) locks**: the simplified exclusive-only description above is a simplification. In the real system, many workstations can simultaneously hold a **shared read lock** on a file nobody is writing. If a writer shows up, the lock server must first revoke *everyone's* shared read lock (forcing every reader to drop its now-possibly-stale cached copy) before granting the write lock — guaranteeing nobody can be reading stale data concurrently with a write.
- **Periodic flush regardless of locking:** to bound data loss from a crash, every workstation writes back all of its dirty cached data to Petal every 30 seconds regardless of lock revocations, mimicking ordinary Unix/Linux behavior — "if my workstation crashes unexpectedly, I may lose the last 30 seconds of work, but no more." The lecturer explicitly frames much of Frangipani's design as deliberately mimicking ordinary single-machine Unix behavior so users of the distributed system aren't surprised by it.

### 5. Mechanism 2 — atomicity via distributed transactions (reusing the same locks, for the opposite purpose)
A single file-system call like `create`, `rename`, or `delete` touches multiple pieces of underlying data (e.g., `create` touches a newly allocated inode *and* a new directory entry). Other workstations must never observe a half-finished version of such a multi-step operation — the operation must appear **atomic** (instantaneous).

Frangipani achieves this with a **full distributed-transaction system**, built almost entirely on the machinery it already needed for coherence: before starting a complex operation, a workstation **acquires every lock it will need for every piece of data the operation touches**, performs *all* of the operation's updates (in its cache, eventually writing them all to Petal), and only *then* releases any of the locks. Because nobody else can acquire any of those locks until the whole set is released, nobody else can observe an intermediate state.

The lecturer highlights this as a conceptually elegant reuse: the **same lock mechanism serves two almost opposite purposes**. For coherence, locks exist to make sure writes become visible immediately to the next reader who asks. For atomicity, locks exist to make sure nobody sees any write until the entire operation is completely finished. Frangipani gets the second property "almost for free" simply by choosing to hold every lock for an operation's full duration rather than per-step.

### 6. Mechanism 3 — write-ahead logging and crash recovery
The hardest, most detailed part of the lecture. The problem: a workstation can crash mid-operation, having acquired locks, modified its cache, and written *some but not all* of its pending Petal writes, before either finishing or giving up its locks.

**Two broken approaches, ruled out explicitly:**
- **Just release a crashed workstation's locks immediately.** Unsafe: if the crashed workstation had, say, written a new directory entry for a file but not yet written the newly initialized inode, the inode in Petal might still contain garbage (or a previous file's data) — releasing the locks exposes this half-finished, corrupted state to everyone else.
- **Never release a crashed workstation's locks.** Safe (no partial state is ever exposed) but unusable: anyone needing those files would wait forever.

**The real solution — per-workstation write-ahead logging, with an unusual twist on where the log lives.** Before making *any* Petal write for a complex operation, a workstation first appends a log entry describing the *entire* set of updates it's about to make, and only once that complete log entry is safely durable in Petal does the workstation begin sending the actual data writes. This guarantees that whenever any individual write for an operation might be visible in Petal, the full log entry describing *all* of that operation's writes is already durably present too — so a complete description of "what I was trying to do" always exists before any fragment of "doing it" becomes visible.

Two deliberate departures from a conventional transaction log, both explicitly called out as unusual by the lecturer:
1. **One log per workstation, not one shared system-wide log.** Most transaction systems keep a single global log recording every transaction in commit order. Frangipani instead gives each workstation its own private, separate log.
2. **Logs are stored in Petal (shared storage), not on local disk.** Nearly every logging system keeps its log on the local disk of the machine running the transactions. Frangipani's workstations instead write their logs into the shared Petal storage specifically **so that another, live workstation can read a crashed workstation's log** after the crash — this is the single design choice that makes decentralized recovery possible at all.

**Log structure (the paper is not fully explicit; the lecture reconstructs the likely format):** each workstation's log occupies a known, fixed range of blocks in Petal, used **circularly** — the workstation writes entries in increasing order and wraps back to the start once full (requiring log cleaning, i.e. reclaiming space once entries are no longer needed, which the lecture flags but doesn't detail). Each log entry carries a strictly increasing **log sequence number**; this is how a reader of the log later detects where the log actually ends after a crash (scan forward until sequence numbers stop increasing — the last valid entry is the one with the highest number). Each log entry also contains an **array of modification descriptions**, one per piece of data the operation touched, each with: a Petal **block number**, a **version number** (see section 7 below), and the **data to be written**. Critically, **the log only records metadata changes** — inodes, directory entries, free-block/inode allocation bitmaps — **never actual file content/user data**; file content writes aren't logged, only enough information to make the file system's own structures recoverable.

**Normal-case sequence when a lock is revoked** (no crash): the workstation (1) flushes any still-in-memory-only portion of its own log to Petal first (logs are kept only in memory as long as possible, for speed, and only forced to Petal when necessary), (2) then writes the modified data blocks covered specifically by the lock being given up, (3) then sends Release. A student question raised whether step 1 ("write the *whole* log") is overkill if only a small suffix of the log actually touches the revoked lock's data — the lecturer agrees this is a real, uncaptured optimization opportunity (writing just the relevant log prefix) but notes the full log generally has to be written back eventually anyway, so the savings may be limited; as described, Petal writes the whole log.

### 7. Crash recovery mechanics: the three crash points, and the version-number puzzle
Because the log is *always* written to Petal before any of the operation's actual data writes, there are only a limited number of places a crash can occur relative to that sequencing: (a) mid-way through writing the log itself (before any data writes went out), (b) after the log is fully written but mid-way through writing the data blocks, or (c) after the whole operation (log + all data) completed, possibly even after giving up some locks.

**Detecting a crash and triggering recovery.** Frangipani's locks are **leases**. When the lock server sends a Revoke to a workstation holding a lock someone else wants and gets no Release back within the lease period, it concludes the workstation has crashed and initiates recovery: it asks a **different, live workstation** to read the crashed workstation's log from Petal and replay it, reporting back when done — only then does the lock server release the crashed workstation's locks. (This is exactly why storing logs in shared Petal storage, not local disk, matters — a different, live workstation must be able to read it.)

**Case (a) — crash before any log entries were written, or no relevant entries exist:** the recovering workstation finds nothing to replay, and does nothing beyond releasing locks. The file system reverts to being consistent as of just before the crashed workstation began its modifications; the last few operations are simply lost (consistent with the 30-second periodic-flush loss bound).

**Case (b)/(c) — some log entries exist:** the recovering workstation scans the crashed workstation's log from the start until sequence numbers stop increasing (the true end of the log), and for each complete log entry, **replays** each described modification directly into Petal — writing the same block/data the crashed workstation would have written. A log entry is only trusted/replayed if it is verifiably **complete** (implying some checksum-like integrity check, though the paper is vague on the exact mechanism) — "the whole point of this is to make sure that only complete operations are visible in Petal, and never a partial operation." This is also why all of an operation's writes must be grouped into one log entry: recovery must apply all of an operation's writes, or none, never half.

**The subtler wrinkle — stale log replay (the heart of this lecture's hardest idea).** Naively replaying a crashed workstation's log entries is not always correct, because by the time recovery runs, *other* workstations may have already modified the very same data the crashed workstation's log entry describes. Worked example from the lecture: workstation 1 deletes file `F` from directory `D` (acquires the lock, logs it, writes it, and — crucially — gives up the lock for `D` afterward); workstation 2 subsequently acquires the lock for `D` and creates a *new*, unrelated file also named `F`; *then* workstation 1 crashes (for some unrelated reason, perhaps a stale log entry it never cleaned up) and workstation 3 is asked to recover workstation 1's log. If workstation 3 blindly replays workstation 1's old "delete `F`" log entry, it will delete workstation 2's brand-new file — silently destroying live data because of an unrelated, already-superseded crash-time log entry.

**The fix — version numbers.** Every piece of metadata stored in Petal (every inode, every directory block, etc.) carries a **version number**. When a workstation is about to modify a piece of metadata, it reads the current version number, and the log entry it writes for that modification records *version + 1* as the new version the write will establish; when (if) the write actually reaches Petal, Petal's stored version number becomes that new, higher value. **Recovery replay rule:** for each described update in a log entry, compare the log entry's recorded version number against whatever version number is *currently* stored in Petal for that block; replay (actually perform) the write **only if** the log entry's version is strictly newer (higher) than what's already in Petal — otherwise skip it, because some other workstation's subsequent write has already superseded it. In the worked example: workstation 1's delete-`F` log entry carries version 3 for directory `D`; workstation 2's later create (which required acquiring the lock workstation 1 gave up, and therefore necessarily saw version 3) writes `D` back with version 4; when workstation 3 replays workstation 1's log and sees Petal's version for `D` is already 4 ≥ the log entry's version 3, it correctly skips the stale delete rather than re-applying it.

**Why recovery can safely skip the locking protocol entirely.** A striking design point: the recovery workstation reads and writes Petal blocks **without acquiring any locks at all** — which the lecturer notes is actually *necessary*, because recovery might be running after a total power failure where "all knowledge of who had what locks is lost," so recovery can't meaningfully participate in a locking protocol that may no longer have any state. This works safely because of a two-case argument: either the crashed workstation *never* gave up the lock for some piece of data (in which case, by the coherence invariant, no other workstation could possibly have modified it either, so there's no conflicting fresher write to worry about), or it *did* give up the lock — but by the write-before-release rule, giving up a lock implies it had *already* written that data to Petal with the corresponding version, which means the version-number check above will correctly detect that the log entry is already stale and skip it. Either way, the version-number mechanism alone — with no locking at all during recovery — is sufficient to make replay safe even while other, live workstations are concurrently reading and writing the very same data under their own current locks.

### 8. Performance and legacy, briefly
The lecturer notes the paper's own performance numbers are hard to interpret 20+ years later (very different hardware/environment), but roughly: adding more Frangipani workstations didn't slow existing workstations down, giving the system "reasonable scalability" for the application-level workload it targeted. Looking back, Frangipani's techniques are interesting and worth remembering, but it had **little direct influence** on later storage-system evolution — not because the ideas were wrong, but because the environment it targeted (small, trusted workgroups of people at individual workstations sharing files) isn't where the subsequent action in distributed storage went. Modern large-scale systems (big data centers, big websites) favor either databases (for small, transactional items of data — "people really like transactions... but they need them for very small items of data") or big-file storage systems like GFS optimized for huge sequential reads/writes (e.g., MapReduce), where client-side caching of the Frangipani kind is actively counterproductive: "if you're reading through ten terabytes of data, it's really counterproductive almost to cache it." Frangipani's intense focus on local caching + fine-grained cache coherence + locking solved a real problem for its era's workgroup-file-sharing use case, but that use case itself became less central to where distributed storage research and practice moved next.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| Petal | Shared virtual-disk service; replicated, but knows nothing about files/directories | Pure block-storage substrate; all file-system logic lives in Frangipani workstations instead |
| Write-back caching | Modifications (even `create`/`delete`/`rename`) happen only in local cache first | ~1000x faster than an RPC per operation; also what forces all the lecture's hard problems to exist |
| Lock server | Separate server holding a table of named (really: inode-numbered) locks and their current owner | The single mechanism reused for coherence, atomicity, and crash recovery |
| Busy / idle lock state | Busy = mid-operation; idle = finished but retained for later reuse | Idle retention is itself a performance optimization; drives the need for a revoke protocol |
| No-cache-without-lock invariant | A workstation may never hold cached data without also holding the protecting lock | The single rule the whole coherence protocol is built to enforce |
| Request / Grant / Revoke / Release | The 4-message lock protocol | Forces write-before-release, so readers always see the latest write |
| Shared vs. exclusive locks | Many readers can share a read lock; a writer needs all readers' locks revoked first | Real system's refinement of the simplified exclusive-only model |
| Distributed transaction (atomicity) | Hold every lock an operation needs for its whole duration, release only at the end | Same locks as coherence, used for the opposite purpose — hiding writes until done |
| Write-ahead log | Complete description of an operation's writes, made durable in Petal before any of those writes | Standard crash-recovery mechanism; guarantees no partial operation is ever visible |
| Log-in-Petal (not local disk) | Each workstation's log is stored in shared Petal storage, not its own local disk | The specific design choice that makes it possible for another live workstation to recover a crashed one |
| Log sequence number | Strictly increasing per-entry number within a workstation's log | Lets a recovering reader detect exactly where a log actually ends |
| Version number | Attached to every piece of metadata and to every log entry describing a modification to it | Lets recovery distinguish "this update is still needed" from "this update was already superseded" |
| Lease-based lock timeout | Locks expire if a holder stops responding | What actually triggers crash detection and recovery in the first place |
| Lock-free recovery replay | Recovery reads/writes Petal directly, holding no locks at all | Necessary because post-crash locking state may be entirely lost; made safe purely by version numbers |

## Explain it simply (the Feynman test)
Imagine 50 people sharing one big filing cabinet (that's Petal — it just holds paper, it doesn't know what any of the paper means) in a locked back room. Each person has a desk (their workstation) and, to work fast, they keep *copies* of the papers they're using right on their own desk instead of walking to the back room every time. That's caching.

Now three problems show up. First: if I scribble a note on my desk-copy of a page, how does the person down the hall, who has their own desk-copy of the same page, find out? The fix is a librarian (the lock server) who hands out one "permission slip" per page — you're not allowed to even look at a page unless you're holding its slip, and before you hand your slip back you *must* first photocopy your scribbled version back into the master filing cabinet. That way, the next person who gets the slip is guaranteed to get the newest copy.

Second problem: what if, while writing a new entry in the shared phone book, I need to add my name on one line and update a page-count number on another line — and I don't want anyone reading the phone book mid-way, seeing my new name but the old page count? Easy fix, reusing the same slips: I just grab *every* slip I need for the whole job before I start, and I don't give any of them back until the entire job is completely done. Nobody else can even look until I'm 100% finished.

Third, hardest problem: what if I collapse at my desk mid-task, having scribbled some things but not finished copying them all back to the filing cabinet, while still holding my permission slips? We can't just take my slips away (my half-finished scribbles would get exposed as if they were final). We also can't *never* take them away (everyone else would be stuck forever). The fix: before I ever touch the real filing cabinet, I first write a complete "here's exactly what I'm about to do" note and file *that* note itself in the shared filing cabinet (not on my own desk!) — so if I collapse, anyone else can walk over, read my note from the shared cabinet, and finish the job for me exactly as I intended. The only extra wrinkle: by the time someone finishes my note for me, somebody else might have already redone part of the same work (e.g., reused the same phone-book line for something new) — so every page in the cabinet also carries a little edition number, and my note says "this is edition 4"; if the cabinet already shows edition 5 or higher, the rescuer knows my instruction is stale and skips it instead of overwriting the newer work.

## First-principles breakdown

**Claim 1 — "Reusing the same lock mechanism for coherence and atomicity is nearly free, not a coincidence."**
1. Plain claim: one distributed-lock service, with one acquire/hold/release discipline, is enough to deliver two superficially different guarantees (freshness and all-or-nothing visibility).
2. Ground truths it depends on: (a) a lock, once acquired, controls *all* access to the data it protects — nobody else can read *or* write that data without it; (b) coherence only requires "writer flushes before releasing, reader can't read until it acquires," which is a statement purely about *when a single lock changes hands*; (c) atomicity only requires "nobody else can touch any of the operation's data until every one of its locks is released," which is a statement purely about *how many locks are held simultaneously and for how long*. Both properties are really just different policies for *when you choose to acquire and release the same underlying primitive* — not two different primitives.
3. Empirically grounded vs. assumed: this is a real engineering observation specific to Frangipani's design, not a universal law — it depends on the designers choosing fine-grained, per-datum locks in the first place. A system with coarser locks (e.g., one global lock) or no locks (optimistic concurrency, as later lectures cover) would need entirely separate mechanisms for these two properties.
4. Rebuilt plainly: "coherence" is really just "release, but only after writing back"; "atomicity" is really just "hold everything until done." Both are policies about timing a release, layered on the same acquire/release primitive — which is why one mechanism does double duty.
5. Boundary this reveals: the moment an operation's lock set is *large* or *long-held* (e.g., renaming across many directories, or a long-running batch operation), the atomicity policy directly fights the coherence policy's performance goal — holding locks longer to guarantee atomicity means other workstations wait longer to get fresh data. Frangipani's design implicitly assumes most operations are small and short, which matches its small-workgroup target use case but would not hold up under, say, a bulk file-tree operation.

**Claim 2 — "Storing each workstation's write-ahead log in shared storage, keyed by version numbers, is what makes decentralized recovery possible without locks."**
1. Plain claim: putting the log somewhere *other* workstations can read, and tagging every write with a monotonically increasing counter, together let a stranger safely finish your half-done work without needing to know anything about your locking state.
2. Ground truths: (a) a write-ahead log, by definition, durably records intent before action — this alone guarantees "all or nothing" *if you can read the log*; (b) a log stored only locally is useless to anyone if the machine holding it is dead and unreachable (the literal problem Frangipani faces, since the "machine" here is a whole workstation, not a disk that outlives it); (c) version numbers give a total order on "who touched this data most recently" *without* needing a global lock-state table, because the order is embedded directly in the data itself, redundantly, at the point of write.
3. Empirically grounded vs. assumed: the lecture explicitly flags that the paper is "not super explicit about the format of a log entry" and that log-entry completeness detection "implicitly means there's gonna be some sort of checksum arrangement or something" that isn't fully specified — so part of this mechanism's correctness, as taught, rests on an assumed-but-unspecified integrity check, not a fully nailed-down algorithm.
4. Rebuilt plainly: the log is "durable intent," placed somewhere a rescuer can reach; the version number is "a timestamp baked into the data itself" so the rescuer never needs to ask anyone else what time it is.
5. Boundary this reveals: this whole scheme assumes a **single, globally consistent version counter per datum**, which only works because Frangipani's locking discipline already guarantees at most one workstation ever modifies a given piece of data at a time (no concurrent writers to the same block). The moment that assumption is relaxed — e.g., optimistic/lock-free concurrent writes to the same datum, which Lecture 14 (Optimistic Concurrency Control) explores — a simple ">" comparison on a single version number is no longer sufficient to resolve conflicts, and something richer (vector clocks, conflict resolution, or an abort-and-retry protocol) becomes necessary.

## Visual representation

```mermaid
flowchart TB
    subgraph WS1["Workstation 1 (Frangipani)"]
        App1[Unix app: editor / compiler]
        FP1[Frangipani kernel module<br/>lock table + cache]
        App1 <--> FP1
    end
    subgraph WS2["Workstation 2 (Frangipani)"]
        App2[Unix app]
        FP2[Frangipani kernel module<br/>lock table + cache]
        App2 <--> FP2
    end
    LS[Lock server<br/>table of named locks + owners]
    Petal[(Petal — shared virtual disk<br/>replicated, knows nothing about files)]
    FP1 -- "1. Request / Grant / Revoke / Release" --> LS
    FP2 -- "1. Request / Grant / Revoke / Release" --> LS
    FP1 -- "2. read/write blocks<br/>(data + each workstation's own log)" --> Petal
    FP2 -- "2. read/write blocks<br/>(data + each workstation's own log)" --> Petal
```

```mermaid
sequenceDiagram
    participant W1 as Workstation 1
    participant LS as Lock server
    participant P as Petal
    participant W2 as Workstation 2
    W1->>LS: Request lock(Z)
    LS-->>W1: Grant lock(Z)
    W1->>P: read Z
    Note over W1: modifies Z only in local cache
    W2->>LS: Request lock(Z)
    LS->>W1: Revoke lock(Z)
    Note over W1: write-before-release rule
    W1->>P: write modified Z (new version)
    W1->>LS: Release lock(Z)
    LS-->>W2: Grant lock(Z)
    W2->>P: read Z (guaranteed fresh)
```

```mermaid
sequenceDiagram
    participant W1 as Workstation 1 (crashes)
    participant LS as Lock server
    participant P as Petal (log + data)
    participant W3 as Workstation 3 (recovery)
    W1->>P: 1. write complete log entry (version N) — FIRST
    W1--xW1: crash (before/during data writes)
    LS->>W1: Revoke (lease)
    Note over LS: no Release — lease expires
    LS->>W3: "Workstation 1 is dead — replay its log"
    W3->>P: read Workstation 1's log (stored in Petal, so reachable)
    loop each complete log entry
        W3->>P: read current version of target block
        alt log entry version > Petal's stored version
            W3->>P: replay write (apply the update)
        else log entry version <= Petal's stored version
            Note over W3: skip — already superseded by a later writer
        end
    end
    W3-->>LS: recovery done
    LS-->>LS: release Workstation 1's locks
```

## Worked example — built directly in your vault
See `Examples/Lecture11-frangipani-wal-lock-pseudocode.md` — a pseudocode sketch of (1) the acquire-lock → read → modify → write-before-release protocol a workstation follows for an ordinary operation, and (2) the version-number-gated replay loop a recovery workstation runs over a crashed workstation's log, including the specific stale-delete-vs-new-create scenario worked through in section 7 of this note, so the exact "skip if Petal's version ≥ log entry's version" logic is something you can trace by hand rather than only read about.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth, the direct translations are:
1. **Map Frangipani's "no cache without lock" rule onto any distributed cache you've built or maintained (Hazelcast, Redis-as-cache, a custom write-through cache in front of Oracle).** The next time you design cache invalidation, ask explicitly: is staleness prevented by *forcing* a reader to acquire something (lock/lease/version check) before trusting its cached copy, or are you relying on a weaker, best-effort invalidation message that could race? Frangipani's model is the strong, "prove freshness before you read" end of that spectrum.
2. **The next time you implement a multi-step update across several tables or documents (e.g., an Oracle multi-table update, or a MongoDB multi-document "transaction"), consciously ask whether you're getting atomicity by holding every needed lock/row-lock for the operation's full duration (Frangipani's approach, and classic 2PL) or via an optimistic/MVCC mechanism — and know which one your database is actually giving you by default.** Oracle's row-level locking during a transaction is architecturally the same idea as Frangipani holding every lock until an operation's complete.
3. **The next time you build or operate a system with a write-ahead log (a message queue's commit log, a database's redo log, or your own service's durability layer), ask: where does the log live relative to the thing that wrote it?** Frangipani's choice to store each workstation's log in the *shared* store rather than locally is the specific design decision that makes decentralized recovery by a third party possible at all — this is directly analogous to why Kafka's log segments or a cloud database's log (recall Aurora from Lecture 10) are stored durably and remotely rather than only on the writer's local disk.
4. **Practice spotting "version number as poor-man's vector clock" the next time you see optimistic locking (`@Version` in JPA/Hibernate, ETags in HTTP, or MongoDB's document versioning).** Frangipani's version-number replay-skip rule is architecturally identical to a JPA `@Version` column causing an `OptimisticLockException` — both exist to detect "someone else already moved this forward since I last looked."

Checklist for this week:
- [ ] If you use JPA/Hibernate's `@Version` column or any ETag-based concurrency control at work, write down in one sentence how it maps onto Frangipani's "skip replay if Petal's version ≥ log entry's version" rule.
- [ ] Trace, on paper, what happens if a Frangipani workstation crashes *after* writing its full log but *before* writing any data blocks — confirm for yourself the recovery workstation will fully, correctly complete the operation from the log alone.
- [ ] Pick one distributed cache you've worked with and identify explicitly: does it enforce "no cached data without a current lock/lease," or does it rely on a weaker best-effort invalidation? Write down which, and why that choice was made (performance vs. correctness tradeoff).

## What the source doesn't tell you — community perspective (2026)
- **Frangipani had little lasting influence on how storage systems evolved, and the lecturer says so explicitly** — the environment it targeted (small, trusted workgroups sharing files from individual workstations) was overtaken by two different directions: database-style systems for small transactional data, and GFS-style big-file systems optimized for huge sequential I/O where client-side caching is actively harmful ("if you're reading through ten terabytes of data it's really counterproductive almost to cache it"). This is the lecture's own stated verdict, not an outside critique — but it's worth taking seriously as a reason Frangipani is taught for its *ideas*, not as a system anyone should actually deploy today.
- **Modern research explicitly revisits exactly this cache-coherent, persistent-memory-cache distributed file system space** — e.g., "Assise" (OSDI 2020) and "LineFS" (SOSP 2021), both built around a persistent, replicated coherence protocol managing client-local cache as a linearizable, crash-recoverable layer in front of slower/remote storage — reported in Hacker News discussion to improve write latency up to 22x and failover time up to 103x versus Ceph/NFS-style systems, suggesting Frangipani's core idea (fine-grained, lock-driven cache coherence for a distributed file system) is still an active, unsolved-well-enough research area more than two decades later, just now applied to persistent memory instead of RAM-backed disk caches.
- **A widely echoed practitioner criticism of distributed/network file systems generally (Hacker News, SeaweedFS discussion)**: nobody has really built a network file system that does cache coherency "correctly" without resorting to exactly the kind of fine-grained versioning information Frangipani introduces — "you can't do cache invalidation correctly without storing fine grained versioning information that local filesystems don't need" — which frames Frangipani's version-number mechanism not as an idiosyncratic hack but as close to the minimum necessary machinery for the problem it solves, echoed in modern commentary nearly 30 years later.
- **The general journaling-file-system literature (Wikipedia) clarifies a distinction the lecture glosses over**: Frangipani's log, which records *only metadata* changes and never file content, is architecturally a **logical journal** rather than a **physical journal** — trading some crash-recovery robustness (its content writes aren't protected by the log at all) for much better write performance, exactly the tradeoff ext3/ext4's default metadata-only journaling mode makes on ordinary Linux machines today.
- **Practitioner commentary on write-ahead logging and consensus systems (Hacker News, "Consensus Is Harder Than It Looks" discussion) raises a gap this lecture doesn't address**: real write-ahead logs must also defend against storage-layer corruption (bit rot, torn writes, misdirected sector writes), not just workstation crashes — Frangipani's lecture-level treatment assumes Petal and the log mechanism simply work once written, leaving disk-level data-integrity failure modes entirely to Petal's own (unexamined, in this lecture) fault-tolerance layer.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background, the cleanest mapping is between Frangipani's lock-driven coherence/atomicity and anything you've configured with Oracle's row/table locking plus its redo-log-based crash recovery — Frangipani is essentially "Oracle's transaction/recovery model, but the 'rows' are file-system metadata blocks and the 'database server' is decentralized across many workstations instead of living on one machine." The open question worth deciding for yourself: in your own architect roadmap, do you treat Frangipani primarily as a historical curiosity (interesting ideas, limited modern direct use), or as a useful mental model the next time you evaluate a persistent-memory-cache distributed storage system (e.g., if Assise/LineFS-style systems become relevant to something you build)? This lecture's content is best used as a clean, worked example of "lock reuse across coherence/atomicity/recovery," a pattern you should recognize even in systems that don't look anything like a file system.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, the single invariant ("no cached data without a lock") that drives Frangipani's entire coherence protocol, and the four messages (Request/Grant/Revoke/Release) that implement it.
- [ ] Be able to explain why holding every lock an operation needs for its *entire* duration gives atomicity almost "for free," reusing the exact same lock mechanism coherence needs.
- [ ] Be able to walk through, from memory, why a crashed workstation's log must be stored in *shared* storage (Petal) rather than locally, and why recovery replay is safe to run without acquiring any locks at all.
- [ ] Be able to reconstruct the stale-delete-vs-new-create worked example (section 7) and explain exactly how version numbers prevent the wrong outcome.

## Questions / things to decide for your own vault
- Do you want a short cross-link added later from this note to Lecture 12 (Distributed Transactions) once it's built, since that lecture formalizes the "hold locks for an operation's duration" idea this lecture introduces informally?
- Is it worth building, as a follow-on Example, a tiny simulated "two workstations + one lock server + one shared log store" toy in Go or Python to watch the version-number replay-skip logic actually execute on synthetic crash scenarios? Flagged as optional, not built in this pass.

## Practice
- Exercises: [[Lecture 11 - Exercises]] · Answers: [[Lecture 11 - Exercises - Answers]]
- Quiz: [[Lecture 11 - Quiz]] · Answers: [[Lecture 11 - Quiz - Answers]]
- First-principles assignments: [[Lecture 11 - First-Principles Assignments]] · Answers: [[Lecture 11 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture11` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Journaling file system — Wikipedia](https://en.wikipedia.org/wiki/Journaling_file_system) — used for the community-perspective section's physical-vs-logical journal distinction, and the write-ahead-logging/crash-recovery background framing
- [LineFS: SmartNIC Offload of a Distributed File System with Pipeline Parallelism — Hacker News discussion](https://news.ycombinator.com/item?id=29456135) — Assise/LineFS, modern persistent-memory successors to exactly Frangipani's problem space (distributed, crash-recoverable, cache-coherent file system)
- [SeaweedFS — Hacker News discussion](https://news.ycombinator.com/item?id=13319678) — practitioner commentary (koverstreet) on why cache coherency in network/distributed file systems still isn't solved well, framing Frangipani's version-number mechanism as close to necessary rather than idiosyncratic
- [Consensus Is Harder Than It Looks (2020) — Hacker News discussion](https://news.ycombinator.com/item?id=26075705) — practitioner notes on write-ahead-log/consensus implementation pitfalls (checksum handling, storage fault models) relevant to the gaps this lecture leaves unaddressed

## Footnotes
[^1]: Thekkath, Chandramohan A.; Mann, Timothy; Lee, Edward K. (1997). "Frangipani: A Scalable Distributed File System." SOSP '97 — the paper this lecture is based on (assigned reading for this lecture, per the course site).
[^2]: Each log entry's exact on-disk format is explicitly described in this lecture as not fully specified by the paper itself ("the paper's not super explicit about the format of a log entry") — the block number / version number / data triple and the implied checksum-based completeness check are the lecturer's own reconstruction, not a verbatim quotation from the paper.

## Claude's pick — what I'd flag as most important
- The single biggest idea in this lecture is that **one lock mechanism, used with different acquire/release timing policies, delivers three unrelated-sounding guarantees** (freshness, atomicity, and — combined with version numbers — safe crash recovery). If you remember one thing, remember that "hold a lock until you've written back" gives coherence, and "hold every needed lock until the whole operation is done" gives atomicity, from the exact same primitive.
- The **version-number replay-skip rule** is the single most transferable piece of engineering in this lecture — it is architecturally identical to optimistic-locking mechanisms (JPA `@Version`, HTTP ETags) you may already use, and recognizing that connection is worth more than memorizing Frangipani's specific details.
- The lecture's own closing verdict — that Frangipani had limited lasting influence because its target environment (small trusted workgroups, workstation-local caching) stopped being where the action was — is a useful, honest reminder that a technically excellent design can still be a historical dead end if the surrounding world moves in a different direction; worth remembering before assuming "good design" automatically implies "future-proof design."

## Related
- Previous: [[Lecture 10 - Cloud Replicated DB, Aurora]]
- Next: [[Lecture 12 - Distributed Transactions]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
