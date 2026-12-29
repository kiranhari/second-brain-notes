---
title: "Lecture 4 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture4]
---

# Lecture 4 — Quiz — Answers

See questions in [[Lecture 4 - Quiz]].

## Medium

**M1. Answer: B.**
Fail-stop means the computer halts rather than continuing to run and producing incorrect output. (A) describes exactly what fail-stop *excludes* — a computer that keeps running and computes wrong answers is the dangerous case replication can't help with. (C) and (D) aren't part of the lecture's definition.

**M2. Answer: C.**
The lecture is explicit: bugs in the replicated software (or in the replication scheme itself, or hardware design defects) are not covered — both replicas would compute the same wrong answer and agree. (A), (B), and (D) are all named examples of events that *do* produce fail-stop failures replication can handle.

**M3. Answer: B.**
State transfer means sending a copy of the primary's entire state (e.g., RAM contents) to the backup. (A) describes replicated state machine, not state transfer — the lecture explicitly contrasts the two. (C) and (D) aren't part of either scheme as described.

**M4. Answer: B.**
The lecture's stated reason RSM is usually preferred: operations (e.g., "read/write key 27") are typically much smaller than the full state (which might be gigabytes), so sending only operations is cheaper. (A) is false — RSM still requires a backup server processing the same operations. (C) inverts the lecture's own point that synchronization *is* a real, nontrivial concern for RSM. (D) is not something the lecture claims.

**M5. Answer: B.**
The lecture states today's paper's design only supports single-processor (uniprocessor) virtual machines, and that multi-core interleaving is a source of non-determinism the design doesn't handle. (A), (C), and (D) are not claims made in the lecture.

## Hard

**H1. Answer: B.**
This is the lecture's stated fix for non-deterministic instructions: the primary executes the real instruction and forwards its result; the backup does not execute the instruction itself but instead waits for and fakes that same result. (A) would produce divergence, which is exactly what this mechanism avoids. (C) and (D) are not described in the lecture.

**H2. Answer: B.**
The bounce buffer exists specifically so that neither replica's guest OS can observe packet data in memory before the simulated arrival interrupt officially fires — since real DMA timing could otherwise vary slightly between primary and backup, creating exactly the kind of divergence RSM schemes must avoid. (A), (C), and (D) are not reasons given in the lecture.

**H3. Answer: B.**
This is the lecture's split-brain scenario: with no way to tell "the other is dead" from "the network is broken," both sides may independently conclude the other is dead and attempt to go live simultaneously, diverging state. (A), (C), and (D) are not described; in fact (D) is explicitly contradicted — this very scenario is why a test-and-set arbitrator is needed.

**H4. Answer: A.**
The output rule guarantees that output is never released until the backup has acknowledged all log records (including the one for the triggering request) up to that point — so if a client saw a reply, the backup must already have that request buffered. (B) describes an unrelated, separate scenario (section 19 of the note) about connection closure, not a requirement of the output rule itself. (C) is false — the backup does not need to have already computed the reply, only to have the input buffered. (D) is not part of the mechanism — there's no local disk in this design at all.

## Very Hard

**V1. Answer: B.**
The lecture walks through exactly this: the backup must first consume all buffered log entries (catching up) before going live, which can cause it to regenerate an identical output packet — a seemingly-impossible duplicate reply. This is deemed acceptable specifically because the backup's bit-for-bit identical state reproduces the same TCP sequence number, so the client's TCP stack silently discards the duplicate at the transport layer, never surfacing it to the application. (A) contradicts the lecture's explicit statement that the backup *must* consume buffered entries to catch up. (C) and (D) describe mechanisms not discussed in the lecture.

**V2. Answer: B.**
Morris explicitly concedes this is "a bit of a bummer" and a real single point of failure, then speculates (without claiming the paper confirms it) that VMware's own test-and-set server is itself likely replicated and fault-tolerant, given VMware's business of selling highly-available storage systems — and points out that students' own Lab 2/3 Raft-based service is powerful enough to build a fault-tolerant test-and-set server themselves. (A), (C), and (D) all overstate or misstate what Morris actually says — he never claims the paper proves anything about this, nor that VMware eliminated the need for arbitration.

**V3. Answer: C.**
The entire replicated-state-machine guarantee rests on primary and backup executing an identical sequence of instructions with inputs/events delivered at identical points in that sequence (the instruction-number mechanism detailed in the note's sections 14-15). If events arrive out of order, the backup could apply, say, a later input's result before an earlier one, or deliver an interrupt at the wrong relative point in its own execution — producing a different final state even though every event eventually arrived and was acknowledged under the output rule. The output rule governs *when output may be released*, not *the order in which the backup applies inputs*; these are separate requirements, and violating ordering breaks the RSM guarantee regardless of the output rule being followed correctly. (A) and (B) both wrongly assume ordering doesn't matter for correctness; TCP's reordering handling (B) is irrelevant here since the logging channel's ordering, not the client's TCP connection, is what's being violated. (D) is false — ordering matters for network-packet inputs too, as shown by the timer-interrupt example (section 14), which depends entirely on exact instruction-number placement.
