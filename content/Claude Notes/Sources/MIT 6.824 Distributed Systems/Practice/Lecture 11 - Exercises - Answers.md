---
title: "Lecture 11 - Exercises - Answers"
tags: [practice, exercises, answers, mit-6824, lecture11]
---

# Lecture 11 — Exercises — Answers

See the questions in [[Lecture 11 - Exercises]].

## 1. Trace the cache coherence protocol end to end
- B sends a **Request** for the lock on `Q` to the lock server.
- The lock server sees A currently holds `Q` (idle), so it sends A a **Revoke**.
- Because A's lock is idle (not busy — no system call is mid-flight), A can act on the revoke immediately. Per the write-before-release rule, A must first write its dirty cached data for `Q` back to Petal (this is the "no cache data without a lock" invariant in reverse: before giving up the lock that licenses holding the cached copy, the modified copy must be made durable and visible in the shared store).
- Only after that write completes does A send **Release** to the lock server.
- The lock server, having recorded that B is waiting, now sends B a **Grant**.
- Only now does B read `Q` from Petal.
- This ordering (write-back strictly before release, and release strictly before grant-to-next-requester) is exactly what guarantees B can never read `Q` before A's modification is durable — there is no window in which B could acquire the lock and read stale data, because the lock server literally will not grant the lock to B until the Release message (which only ever follows the write-back) arrives.

## 2. Explain why atomicity is "almost free"
- Before starting the `rename`, the workstation acquires the locks for **both** the source directory and the destination directory (and any other affected metadata, e.g., the file's inode if its parent pointer changes) — all of them, up front.
- It then performs both modifications (removing the entry from the source directory, adding it to the destination directory) in its own cache/log, eventually writing both to Petal.
- It does not release **either** lock until **both** modifications are completely done.
- Because nobody else can acquire a lock on either directory while the workstation holds it, nobody else can observe an in-between state — they will either see the pre-rename state (if they can't get any lock yet) or the fully-completed post-rename state (once both locks are eventually released).
- The shared part: the underlying lock acquire/release primitive, and the lock server's bookkeeping, are identical to what coherence already needs. The new part: the *policy* of holding every lock needed for an entire multi-step operation simultaneously, rather than acquiring and releasing locks one at a time per sub-step, is what Frangipani adds specifically for atomicity — it doesn't require any new message types or new server, just a different usage discipline of the same mechanism.

## 3. Design a crash scenario and trace recovery
- Workstation 1's log entry (fully written to Petal) describes two modifications: write inode block 50 to some new version/data, write directory block 12 to some new version/data.
- Workstation 1 crashes before either data write reaches Petal.
- The lock server eventually times out workstation 1's lease (no Release received after a Revoke) and asks workstation 3 to recover.
- Workstation 3 scans workstation 1's log, finds the complete log entry (it passes the completeness/checksum check), and replays both of its described modifications: it writes block 50 and block 12 to Petal with the versions/data specified in the log entry (since, by assumption, nothing else modified these blocks in the meantime, so the log's version numbers will be newer than whatever is currently in Petal for 50 and 12).
- Resulting state: both block 50 (the new inode) and block 12 (the new directory entry) end up exactly as if workstation 1 had finished the operation itself — the create operation completes successfully via recovery, fully reconstructed from the log alone, with none of the actual data writes having ever been performed by the crashed workstation itself.

## 4. Explain why the log must live in Petal, not locally
- If the log were on workstation 1's own local disk, then after workstation 1 crashes, that disk (and the log on it) is unreachable to every other workstation — nobody else can read it to discover what workstation 1 was in the middle of doing.
- Recovery depends entirely on a *different*, live workstation being able to read the crashed workstation's log and replay it. A local-disk log makes this structurally impossible in the general case (the crashed machine might be powered off, network-partitioned, or physically dead) — there would be no way to ever safely release the crashed workstation's locks, since nobody could determine what partial work needs to be completed or discarded. The system would be forced into the "never release a crashed workstation's locks" failure mode described in the note (correct but makes the affected files permanently unavailable).

## 5. Trace a version-number conflict of your own design
Example: Workstation A renames file `X` to `Y` inside directory `D` (removes `X`'s entry, adds `Y`'s entry) at version 7, writes it to Petal, releases the lock. Workstation B then acquires the lock on `D`, creates a brand-new file also named `X` (reusing the now-free name), writes `D` to Petal at version 8, releases. Workstation A then crashes before cleaning its log, and its stale rename log entry (recorded with version 7) is still present. Workstation C recovers A's log and finds the log entry for `D` with `log_version=7`; it checks Petal's current version for `D`, finds it's 8; since 7 is not greater than 8, the stale rename entry is correctly skipped — if it had been blindly replayed, it would silently erase workstation B's newly created file `X` by reverting `D` to A's old (now outdated) version.

## 6. Explain why recovery doesn't need locks
Two exhaustive cases for any block the crashed workstation's log entry touches:
- **Case 1: the crashed workstation never released the corresponding lock before crashing.** Then, by the coherence invariant ("no cached data without the lock"), no other workstation could possibly have been allowed to modify that same data in the meantime — there is no conflicting newer write to worry about, so recovery replaying the log entry is simply correct.
- **Case 2: the crashed workstation did release the lock before crashing.** By the write-before-release rule, it must therefore have already written that data to Petal (with the corresponding version) before releasing — meaning the log entry's version number can never be newer than what's already stored in Petal, so the version-number check will correctly detect the entry is stale and skip it.
In both cases, the version-number check alone produces the correct outcome without recovery ever needing to acquire a lock or consult any locking state — which is exactly why recovery remains safe even after a total power failure that destroys all lock-server bookkeeping.
