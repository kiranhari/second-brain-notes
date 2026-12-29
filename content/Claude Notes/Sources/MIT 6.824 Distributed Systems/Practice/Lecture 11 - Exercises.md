---
title: "Lecture 11 - Exercises"
tags: [practice, exercises, mit-6824, lecture11]
---

# Lecture 11 — Exercises

No answers here — see [[Lecture 11 - Exercises - Answers]].

1. **Trace the cache coherence protocol end to end.** Workstation A holds an idle exclusive lock on file `Q` with dirty (modified, unflushed) cached data. Workstation B now wants to read `Q`. Walk through, message by message (Request/Grant/Revoke/Release), exactly what happens, in what order, before B is allowed to read `Q` from Petal — and explain why this ordering is what guarantees B never sees stale data.

2. **Explain why atomicity is "almost free."** A `rename` operation needs to modify both the source directory and the destination directory. Explain, step by step, how Frangipani ensures no other workstation ever observes a state where the file exists in neither directory or in both directories simultaneously — and explain explicitly which part of the mechanism is shared with the cache-coherence protocol and which part (if any) is new.

3. **Design a crash scenario and trace recovery.** Workstation 1 is executing a `create` operation that touches two blocks: a new inode (block 50) and a directory entry (block 12). It successfully writes its complete log entry to Petal, then crashes before writing either data block. Describe exactly what workstation 3 (doing recovery) will do, and what the resulting state of blocks 50 and 12 will be.

4. **Explain why the log must live in Petal, not locally.** Suppose, hypothetically, Frangipani stored each workstation's write-ahead log on that workstation's own local disk instead of in Petal. Explain precisely what would break about crash recovery, and why.

5. **Trace a version-number conflict of your own design.** Construct a scenario (different from the delete/create example in the note) involving two workstations modifying the same directory at different times, where blind log replay without version numbers would produce an incorrect result, and show how the version-number check prevents it.

6. **Explain why recovery doesn't need locks.** Explain, in your own words, the two-case argument for why a recovery workstation can safely read and write Petal blocks directly, without acquiring any locks, even while other live workstations are concurrently using the lock service normally.
