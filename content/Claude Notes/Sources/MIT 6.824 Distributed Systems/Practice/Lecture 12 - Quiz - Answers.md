---
title: "Lecture 12 - Quiz - Answers"
tags: [book-notes, practice, mit-6824, lecture12, quiz, answers]
---

# Lecture 12 — Quiz — Answers

Spoiler-free companion is [[Lecture 12 - Quiz]]. Full note: [[Lecture 12 - Distributed Transactions]].

## Medium

**M1. B — Isolated.** Correct because this lecture defines "I" specifically as whether concurrent transactions can see each other's intermediate updates (goal: no). A is wrong (isolation is about visibility, not physical location). C is wrong (indexing isn't mentioned as part of ACID here). D is wrong (incremental commits contradict the "all or nothing" atomicity requirement).

**M2. B.** This is the lecture's exact definition — a concurrent execution is serializable if some one-at-a-time ordering of the same transactions produces the same result. A is too strong (defeats the purpose of concurrency). C is unrelated to the definition (disjoint-data parallelism is a *consequence*, not the definition itself). D confuses an implementation choice with the correctness definition.

**M3. B.** Two-phase locking's second rule: hold every lock until after commit or abort. A describes exactly the unsafe "early release" the lecture spends several minutes showing is incorrect. C would break the serializability guarantee entirely. D isn't part of 2PL's rules.

**M4. C — "Yes" or "No."** This is the lecture's own terminology for the prepare-phase vote. A and D use terms not used in the lecture's own protocol description. B confuses the vote with the *coordinator's* subsequent decision message.

**M5. B.** The lecture explicitly sets aside "Consistent" as not its concern today, defining it (when it does explain it) as application-declared invariants enforced by the database — this is the one ACID letter the lecture explicitly declines to dig into. A, C, D are all directly addressed (isolation via serializability, atomicity via 2PC, durability via disk writes).

**M6. C.** The participant must durably write its new values and the locks it holds to persistent storage before voting yes — this is what allows it to honor that vote even after a crash and reboot. A is directly contradicted by the lecture's emphasis on this exact requirement. B and D are not part of the prepare-phase protocol.

## Hard

**H1. B.** Since the coordinator hasn't received a full set of yes/no votes, it structurally cannot have sent any commit message yet, so it's always safe to abort unilaterally on timeout. A is overly conservative — the lecture specifically distinguishes this "waiting for votes" case (safe to abort) from the later "waiting for decision after voting yes" case (not safe to resolve unilaterally). C is unsafe and never permitted. D is never appropriate before the transaction has actually been decided.

**H2. C.** This is the central blocking property of 2PC: having already voted yes, B cannot safely infer the global outcome either way and must wait for the actual decision, however long that takes. A and B are both explicitly ruled unsafe in the lecture (A risks contradicting a commit the coordinator may have already told others to do; B risks contradicting an abort triggered by some other participant's no vote). D is not part of the base protocol as taught — participants don't poll each other for the decision.

**H3. B.** This is the lecture's own explicit framing: 2PC's participants are each doing different, necessary work and all must succeed, while Raft's replicas are doing identical work and only a majority is needed for progress — this difference, not bandwidth or storage usage, is why their availability properties differ. A and C are not the stated reasons. D is false — Raft does use a leader in the lecture's model.

**H4. B.** T1 holding `a` and wanting `b`, while T2 holds `b` and wants `a`, is a textbook deadlock — the lecture names this exact scenario shape in section 5. A is wrong because 2PL does not prevent deadlock by design; it's an acknowledged cost. C and D describe behaviors not supported by the protocol as taught.

**H5. B.** Writing the decision to disk before sending any commit/abort message is exactly what lets the coordinator recover from a crash mid-notification and resend the identical decision to every participant, preserving atomicity. A misattributes this to the wrong ACID letter. C is not how the protocol works (participants don't query the coordinator's disk directly). D is false — this logging step is explicitly required of the coordinator, separate from the participants' own pre-vote logging.

## Very Hard

**VH1. B.** Since no decision was ever durably logged and no commit message could have gone out, it is always safe for the recovered coordinator to decide (or re-decide) abort — this mirrors the "crash before sending any commit message" case from the note's section 7b, even though in this specific case all votes happened to be yes; the coordinator's own missing log record is what makes abort safe, not the actual vote tally. A is tempting but wrong — unless the decision was *durably logged*, you cannot assume anything was acted on downstream; the lecture's logging-before-deciding discipline exists precisely so recovery doesn't have to guess based on votes that might not even be remembered correctly. C and D are not part of the protocol's actual recovery procedure.

**VH2. B.** B must remain able to commit (replay the exact values and locks it durably logged) because, from its own point of view, the coordinator may well have received yeses from everyone and already be telling other participants to commit — B cannot abort without potentially contradicting a commit that has already taken effect elsewhere. A is exactly the unsafe move the lecture repeatedly warns against. C would require re-running non-idempotent operations and doesn't resolve the uncertainty about what the coordinator decided. D is not part of the protocol — participants communicate with the coordinator, not directly with the end client about transaction internals.

**VH3. B.** Replicating the coordinator (and participants) with Raft does not change the underlying logical argument from section 7c — a participant that voted yes still cannot, on pure local information, distinguish "everyone said yes and it's committing elsewhere" from "someone said no and it's aborting elsewhere." What changes is that a Raft-replicated coordinator is far less likely to actually *be* unreachable for an extended period (since any minority of its own replicas can fail without taking the whole coordinator down), so the already-correct-but-rare blocking window is triggered far less often in practice. A and C overstate what replication buys — it improves the coordinator's own availability, not the fundamental decision-uncertainty participants face. D inverts the actual benefit.

**VH4. B.** Under optimistic concurrency control, conflicts are only discovered at the end — if conflicts are frequent, this produces frequent aborts and wasted work that has to be redone from scratch, whereas locking-based control simply makes transactions wait (delaying, but not discarding, their work) when conflicts are detected up front. A is false — the lecture is explicit that the faster strategy depends on the conflict rate. C is false — OCC does detect conflicts, just only at commit time. D is false — pessimistic control frequently requires waiting; that's its defining cost.
