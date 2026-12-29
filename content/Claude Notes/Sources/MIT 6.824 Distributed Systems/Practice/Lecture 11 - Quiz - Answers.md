---
title: "Lecture 11 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture11]
---

# Lecture 11 — Quiz — Answers

See the questions in [[Lecture 11 - Quiz]].

## Medium

**M1. C — Nothing — it only understands numbered blocks.**
Petal is explicitly described as knowing "absolutely nothing about file systems or files or directories" — it behaves like an ordinary networked disk, addressed purely by block number. (A) and (B) both wrongly attribute some file-system awareness to Petal. (D) is also wrong for the same reason.

**M2. B — A workstation may never cache data unless it also holds the lock protecting that data.**
This is stated as "the really overriding invariant." (A) describes the periodic 30-second flush, a separate mechanism. (C) is false — workstations commonly hold many locks (dozens or hundreds) at once. (D) is false — the entire point of caching is to avoid contacting Petal once the lock and data are already held.

**M3. C — The workstation has finished its system call but still holds the lock for possible future use.**
This is the idle state definition. (A) describes releasing, the opposite. (B) describes the busy state. (D) is not how idle locks are described — they don't expire on their own; they're revoked when needed.

**M4. B — Because workstations don't voluntarily release locks they're not actively using.**
The lecture explicitly states workstations accumulate idle locks and the lock server must send a Revoke to get one back, precisely because release isn't voluntary once idle. (A) is false — no fixed timeout is described for idle locks themselves (leases apply to crash detection, a different mechanism). (C) and (D) are not supported by the lecture.

**M5. C — It writes the modified data back to Petal first.**
This is the write-before-release rule. (A) violates the coherence invariant. (B) is not how coherence is implemented (no peer-to-peer notification exists). (D) is incomplete — the version number is incremented as part of the actual Petal write, not held purely locally without writing back.

**M6. B — Only metadata changes (inodes, directory entries, allocation bitmaps).**
The lecture is explicit: "the log doesn't actually contain the data that is written to the contents of files... it just contains information enough to make the file system's structures recoverable." (A) is explicitly ruled out. (C) and (D) are not what the log records.

## Hard

**H1. B — Because it reuses the same lock-holding mechanism needed for coherence, just held for an operation's full duration instead of per-step.**
The lecture frames this explicitly as reusing locks for "almost opposite purposes" — not a new mechanism. (A) is false — Petal has no file-system-level transactional awareness; it's just a block store. (C) and (D) describe mechanisms not present in the lecture's description.

**H2. C — Finishes the current operation first, transitions the lock to idle, and only then processes the revoke.**
The lecture states explicitly that a workstation holding a busy lock "will not give up a lock until it's finished using" the file for that system call, after which it transitions to idle and then handles the revoke. (A) would break atomicity mid-operation. (B) and (D) aren't described mechanisms.

**H3. B — So that a different, live workstation can read and replay the log after a crash.**
This is stated as the specific, deliberate reason: "for extremely good reasons, Frangipani workstations store their logs in Petal... if the workstation crashes, its log can be gotten at by other workstations." (A) is not the stated reason. (C) and (D) are not described in the lecture.

**H4. A — So recovery can detect and apply all of them, or none, never applying only some of an operation's writes.**
Explicitly stated: "it's also important that all the writes for a given operation are grouped together in the log so that on recovery the recovery workstation can do all of the writes for an operation or none of them, never half of them." (B), (C), (D) are not supported reasons.

**H5. B — So that if a crash happens, a complete description of the intended changes is guaranteed to already exist durably, even if none or only some of the actual writes happened.**
This is the core write-ahead logging guarantee as applied here: "if a workstation could ever reveal even one of its writes... to Petal, it must have already put the log entry describing the whole operation" into Petal first. (A), (C), (D) are not the stated rationale.

## Very Hard

**VH1. B — Skips it, because Petal's current version for D (5) is not less than the log entry's version (4).**
The replay rule is: replay only if the log entry's version is strictly greater than Petal's current stored version. Here 4 is not greater than 5, so the entry is correctly skipped, exactly matching the worked example in the note (version 3 vs. 4 there; this question uses 4 vs. 5 as a variant). (A) describes the bug this mechanism prevents. (C) and (D) describe mechanisms not present in Frangipani.

**VH2. C — Because for any block a crashed workstation's log entry touches, either the lock was never released (so nobody else could have modified it) or it was released only after a write-before-release flush (so the version check alone correctly detects staleness) — both cases make lock-free replay safe.**
This is the explicit two-case argument given in the lecture for why recovery can safely skip locking entirely, which matters specifically because a total power failure could destroy all lock-server state, making any locking-based recovery protocol impossible to run correctly anyway. (A) misattributes a guarantee Petal does not provide at this layer. (B) is false — other workstations keep running normally during recovery. (D) is not described — no cryptographic signing is mentioned.

**VH3. B — The cache coherence invariant — the second workstation could read Petal data before the first workstation's dirty modifications were flushed back, seeing stale data.**
Granting a lock before receiving the prior holder's Release would break the "write dirty data back to Petal before releasing, and release before the next grant" ordering that the entire coherence protocol depends on — the second workstation could then read stale (pre-modification) data from Petal. (A) is a secondary consequence, not the first guarantee broken (atomicity concerns multi-step operations holding multiple locks, a related but distinct property from a single lock's grant ordering). (C) and (D) are not correct.

**VH4. B — Because workloads reading through very large volumes of data sequentially gain little or nothing from caching, while Frangipani's target workload was small, frequently reused files accessed repeatedly from the same workstation.**
The lecture states directly: "if you're reading through ten terabytes of data it's really counterproductive almost to cache it," contrasted with Frangipani's workgroup-file-sharing use case where the same small set of files is reused repeatedly by the same user. (A), (C), (D) are not reasons given in the lecture.
