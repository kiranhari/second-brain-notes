---
title: "Lecture 11 - Quiz"
tags: [practice, quiz, mit-6824, lecture11]
---

# Lecture 11 — Quiz

No answers here — see [[Lecture 11 - Quiz - Answers]].

## Medium

**M1.** What does Petal actually know about files, directories, or file systems?
A. It understands inodes but not directory structure
B. It understands directories but not file content
C. Nothing — it only understands numbered blocks
D. It understands file names but not permissions

**M2.** What is the single governing invariant that drives Frangipani's cache coherence protocol?
A. A workstation may never hold a lock longer than 30 seconds
B. A workstation may never cache data unless it also holds the lock protecting that data
C. A workstation may never hold more than one lock at a time
D. A workstation must contact Petal before every read, regardless of locks

**M3.** In the lock protocol's "idle" state, what is true of the lock?
A. The workstation has given the lock back to the lock server
B. The workstation is actively using the lock inside a system call
C. The workstation has finished its system call but still holds the lock for possible future use
D. The lock has expired and must be reacquired

**M4.** Why does a workstation holding an idle lock need to receive a Revoke message before giving it up?
A. Because idle locks automatically expire after a fixed timeout
B. Because workstations don't voluntarily release locks they're not actively using
C. Because Petal requires explicit revocation before any write
D. Because the lock server cannot track idle locks otherwise

**M5.** What does a workstation holding a dirty cached block do before sending a Release message in response to a Revoke?
A. Nothing extra — it releases immediately
B. It notifies all other workstations directly
C. It writes the modified data back to Petal first
D. It increments the block's version number locally only

**M6.** What kind of changes does a Frangipani workstation's write-ahead log record?
A. Every byte of file content that is written
B. Only metadata changes (inodes, directory entries, allocation bitmaps)
C. Only lock-acquisition events
D. A full snapshot of the workstation's cache

## Hard

**H1.** Why does Frangipani achieve atomicity for multi-step operations almost "for free"?
A. Because Petal itself enforces transactional semantics on multi-block writes
B. Because it reuses the same lock-holding mechanism needed for coherence, just held for an operation's full duration instead of per-step
C. Because each operation is logged twice, once before and once after
D. Because the lock server serializes all operations globally regardless of which data they touch

**H2.** A workstation is in the middle of a `rename` operation (lock state: busy) when the lock server sends it a Revoke for one of the directories involved. What does the workstation do?
A. Immediately writes back and releases the lock, aborting the rename
B. Ignores the revoke permanently
C. Finishes the current operation first, transitions the lock to idle, and only then processes the revoke
D. Forwards the revoke to the lock server that originally granted it

**H3.** Why does Frangipani store each workstation's write-ahead log in Petal (shared storage) rather than on that workstation's local disk?
A. Local disks in the 1990s were too small to hold a log
B. So that a different, live workstation can read and replay the log after a crash
C. So that Petal can compress the log for storage efficiency
D. Because Petal requires all writes to pass through a log first, by protocol

**H4.** A log entry describes a group of several block modifications belonging to one file-system operation. Why must all of these modifications be grouped together in a single log entry rather than logged as separate independent entries?
A. So recovery can detect and apply all of them, or none, never applying only some of an operation's writes
B. So the lock server can grant all the locks in one message
C. So Petal can batch the writes into one disk seek
D. So version numbers only need to be tracked once per operation

**H5.** Why is a workstation's write-ahead log always written to Petal before any of the operation's actual data writes?
A. Petal requires logs to arrive first by network protocol priority
B. So that if a crash happens, a complete description of the intended changes is guaranteed to already exist durably, even if none or only some of the actual writes happened
C. So the workstation can discard its cache immediately after logging
D. Because data writes are larger and take longer to transmit than log writes

## Very Hard

**VH1.** Workstation 1 deletes file F from directory D (log version for D: 4) and successfully writes this to Petal before releasing the lock on D. Workstation 2 then acquires the lock on D, creates a new file also named F, and writes D to Petal at version 5, then releases. Workstation 1 then crashes due to an unrelated stale log entry for D that was never cleaned from its circular log (recorded at version 4). What does recovery do when it encounters this stale entry?
A. Replays it, since it is the most recent entry in workstation 1's log
B. Skips it, because Petal's current version for D (5) is not less than the log entry's version (4)
C. Merges it with workstation 2's create operation
D. Asks the lock server to arbitrate which version is correct

**VH2.** Why is it safe for a recovery workstation to read and write Petal blocks without acquiring any locks at all, even during a total power failure where all lock-server state has been lost?
A. Because Petal itself enforces mutual exclusion on every block automatically
B. Because recovery only ever runs after all other workstations have been shut down
C. Because for any block a crashed workstation's log entry touches, either the lock was never released (so nobody else could have modified it) or it was released only after a write-before-release flush (so the version check alone correctly detects staleness) — both cases make lock-free replay safe
D. Because version numbers are cryptographically signed and cannot be forged

**VH3.** Suppose Frangipani's lock server could grant a lock to a second workstation before receiving a Release from the first workstation that held it idly. What specific guarantee from this lecture would be violated first?
A. The atomicity of multi-step operations only
B. The cache coherence invariant — the second workstation could read Petal data before the first workstation's dirty modifications were flushed back, seeing stale data
C. The crash-recovery version-numbering scheme only
D. Nothing — Frangipani's design already tolerates this case safely

**VH4.** Why does the lecture argue that Frangipani's heavy reliance on client-side caching is actively counterproductive for a system like GFS supporting MapReduce-style big-data computations, even though caching was essential to Frangipani's own performance?
A. GFS files are too small to benefit from any caching strategy
B. Because workloads reading through very large volumes of data sequentially gain little or nothing from caching, while Frangipani's target workload was small, frequently reused files accessed repeatedly from the same workstation
C. Because GFS does not support write-back caching at the protocol level
D. Because Petal-style virtual disks are incompatible with GFS's chunk architecture
