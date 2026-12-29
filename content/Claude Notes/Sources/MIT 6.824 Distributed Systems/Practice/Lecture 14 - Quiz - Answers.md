---
title: "Lecture 14 — Quiz — Answers"
tags: [practice, quiz, answers, mit-6824, lecture14]
---

# Lecture 14 — Quiz — Answers

Companion to [[Lecture 14 - Quiz]]. Full note: [[Lecture 14 - Optimistic Concurrency Control]].

## Medium

**M1. B.** FaRM assumes all replicas are in one data center, eliminating speed-of-light delay as a concern; the remaining bottlenecks it designs around are CPU time and network overhead on the servers. (A is wrong — FaRM deliberately avoids per-write disk persistence via NVRAM. C is Spanner's bottleneck, explicitly contrasted against in the lecture. D is never discussed as a bottleneck in the lecture.)

**M2. C.** The battery system detects the power failure and alerts all servers; that alert is what triggers the stop-processing-and-copy-RAM-to-SSD sequence. (A, B, and D describe mechanisms not mentioned in the lecture; the alert is specifically power-failure-triggered, not generic.)

**M3. B.** The entire RAM-to-SSD save sequence is gated on the battery system detecting a power failure specifically; an ordinary software crash or hardware fault reboots the machine without ever going through that alert, so RAM contents are lost with no save having occurred. (A mischaracterizes this as a deliberate scope choice rather than a mechanism limitation — it's both, but B is the precise mechanism. C and D are not supported by the lecture.)

**M4. C.** One-sided RDMA means the initiating side's NIC does all the work (reading/writing remote memory); the target side's software never participates or is even notified. (A is false — one-sided RDMA supports both reads and writes. B and D misdescribe the architecture.)

**M5. B.** Under OCC, reads happen without any locking or permission check — the transaction just reads whatever is currently there and checks for consistency later, at commit time. (A and C describe pessimistic/locking behavior, which OCC specifically avoids. D is not part of FaRM's read path.)

**M6. C.** The lock bit (one high bit) and version number (remaining bits) are packed into a single word specifically so a single atomic CAS instruction can check and set both together. (A, B, and D are not part of FaRM's object header as described in the lecture.)

## Hard

**H1. C.** A version mismatch (11 vs. the current 12) means someone else committed a change to the object since the client originally read it — exactly the conflict OCC's validation exists to catch — so the primary replies NO regardless of the lock bit's state. (A describes pessimistic blocking behavior, which FaRM's primary never does. B ignores the version check entirely, which would break correctness. D is not part of the protocol — there's no automatic retry at the primary level.)

**H2. B.** The hardware RDMA acknowledgment confirms the COMMIT-PRIMARY message was durably appended to that one primary's log; the actual *decision* to commit was already finalized earlier, when every involved primary replied YES during the lock phase. Since that decision is already made and durable, every primary is guaranteed to eventually process its own COMMIT-PRIMARY record even if the coordinator doesn't wait around to confirm each one individually. (A is false — FaRM does guarantee eventual application. C is incorrect — correctness still depends on all primaries eventually applying it, the client just doesn't need to wait for confirmation of each one. D is wrong — all primaries matter, not just the first.)

**H3. B.** A pure read-only transaction skips the lock phase and commit-primary phase entirely; it only needs the cheap one-sided RDMA "validate" re-read (checking version+lock unchanged) for each object it read. (A describes the heavier lock-phase machinery, which read-only transactions specifically avoid. C and D are not supported — TX_COMMIT is still called, just with a lighter-weight path, and there's no configuration-manager involvement for this.)

**H4. C.** x=1 AND y=1 cannot arise from any one-at-a-time (serial) execution of these two statements: whichever transaction runs first will see the other's variable still at 0, satisfying its own condition, but by the time the second transaction runs, the first transaction's write has already made the second transaction's condition false. The other three outcomes are all consistent with some serial ordering or a mutual/partial abort. (A, B, D are all legal, explicitly discussed outcomes in the note's Section 13.)

**H5. A.** Blocking a conflicting request would require the primary to track a queue of waiting requesters and wake them up later — exactly the kind of active, ongoing lock-manager bookkeeping that OCC is designed specifically to avoid needing for the read path; immediate rejection keeps the primary's logic simple and stateless per-request. (B is not a real hardware limitation — RDMA could in principle deliver a delayed response; it's a design choice, not a physical constraint. C and D are unsupported by the lecture.)

## Very Hard

**VH1. B.** A value-only check cannot distinguish "nothing touched this object" from "something touched it and then touched it back to the same value" (the classic ABA problem) — exactly the scenario where the object is read at 10, changed to 20, changed back to 10, then validated: the value matches, but two writes genuinely occurred in between, which a version-number check (which increments on every write regardless of final value) would correctly catch and a value-only check would miss. (A, C, D either don't involve a value returning to its original state, or don't present the ABA ambiguity at all.)

**VH2. B.** High contention means frequent lock/version-check rejections, forcing repeated abort-and-retry cycles that redo previously-done work — the lecture's own acknowledged downside ("works best if there's relatively few conflicts"), and the first-principles breakdown's Claim 2 notes this wasted-compute cost can make OCC worse than a pessimistic design (which pays wasted *time*, not wasted *work*) under sufficiently high, sustained contention. (A ignores the abort/retry cost entirely. C and D describe mechanisms not present in FaRM as taught in this lecture.)

**VH3. C.** The lecture's argument is specifically about **decision-making that requires active server-side software** — checking whether a record is locked, finding the latest committed version among possibly-multiple in-flight versions, distinguishing committed from uncommitted writes. One-sided RDMA has no software on the remote side to make these decisions, so protocols built around them (2PC with locking, Spanner's MVCC) cannot be expressed purely with one-sided RDMA. (A, B, D are not the lecture's stated reasoning and are factually inconsistent with how RDMA and FaRM actually work — e.g., FaRM does use one-sided RDMA for reads, contradicting B.)

**VH4. B.** The lecturer explicitly raises whether FaRM uses exponential backoff when retrying an aborted transaction, drawing the analogy to Raft's randomized election timeouts. Both scenarios involve multiple independent actors who, absent randomization/backoff, might retry/restart in a way that collides again at a predictable rate (repeated split votes in Raft; repeated abort-retry-abort cycles on the same hot object in FaRM) — randomization/backoff desynchronizes them, increasing the odds that at least one succeeds on a given attempt. (A, C, D invent mechanisms not discussed in either lecture.)

**VH5. A.** T1's COMMIT-PRIMARY processing both clears the lock bit and increments the version number as part of the same atomic update (Section 11, Phase 3) — so by the time T2's LOCK message reaches the primary, the object is unlocked (passing that check) but at a higher version than what T2 originally read (failing that check), which is why the rejection is attributed to the version mismatch specifically, not the lock bit. (B, C, D misstate the mechanism or invent details not in the lecture.)
