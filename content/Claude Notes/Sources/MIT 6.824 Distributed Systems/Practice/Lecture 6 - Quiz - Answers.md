---
title: "Lecture 6 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture6]
---

# Lecture 6 — Quiz — Answers

See the questions in [[Lecture 6 - Quiz]].

## Medium

**M1. B.** Each system replicates its core data/computation but tucks the critical "who decides on failure" decision into one unreplicated entity. A is wrong — none of these predates or depends on Raft; they're the motivating examples *for* Raft. C is wrong — the pattern is architectural, not language-specific. D is wrong — all three are fully automated, no human involved.

**M2. B.** Majority is always computed against the total configured server count, not just currently-live ones — this is explicitly called out in the lecture as a common point of confusion. A describes a dangerously wrong interpretation that would undermine the whole safety argument. C is an arbitrary wrong number. D describes something unrelated to majority counting.

**M3. B.** This is stated near-verbatim in the lecture as the property "more than anything else" that Raft relies on. A, C, and D describe real engineering concerns elsewhere in distributed systems but are not what the lecture identifies as Raft's core safety mechanism.

**M4. B.** Raft has no dedicated commit RPC; the commit index rides on whatever AppendEntries message the leader next sends. A describes what Raft specifically avoids doing. C and D describe mechanisms not used by Raft at all.

**M5. B.** Randomization, redrawn fresh at every timer reset, desynchronizes candidates probabilistically. A describes the opposite of what's needed (a fixed shared value would guarantee repeated collisions for any servers that happen to share it). C and D describe mechanisms not used by Raft's base election protocol.

## Hard

**H1. B.** 3 out of 5 is a majority; 2 out of 5 is not. Only the group that can assemble more than half of the total configured servers can elect a leader and commit entries. A is wrong because the 3-server group *can* proceed. C is wrong and would reintroduce split-brain if true. D has the logic backwards — fewer servers means less likely to reach a majority, not more capable.

**H2. B.** `Start()` only guarantees the entry is on the leader's own log — commitment requires majority replication, which hasn't necessarily happened yet by the time `Start()` returns. A, C, and D are not real behaviors of this interface.

**H3. B.** This is explicitly acknowledged in the lecture as a real gap in base Raft, with the lecturer noting a production system would need an additional message type to fix it. A, C, and D describe mechanisms Raft does not have.

**H4. B.** A stranded minority leader can never collect enough AppendEntries acknowledgments to call anything committed, so it never executes the client's command and never replies — the client simply never hears back from that stale leader (it would need to retry elsewhere, outside this lecture's scope). A is false — nothing causes automatic self-shutdown in base Raft as described. C and D describe mechanisms not covered in this lecture.

## Very Hard

**V1. B.** Neither the term-4 nor term-5 entry at slot 12 is held by a majority (each exists on only one server in the scenario as given), so by the lecture's own stated rule ("entries not on a majority might never have been committed, and Raft is entitled, but not required, to discard them"), either could legitimately be dropped. A is wrong — presence on a single server is explicitly insufficient to prove commitment. C overstates what the lecture's ground rules actually determine — the lecture does not establish a strict "always keep the higher term" rule at this point (that resolution, if it exists, is part of Lecture 7's content, not this one). D is wrong — the lecture explicitly walks through *how* this configuration could arise (two successive leader elections, each getting a client request and crashing before full replication), so it demonstrably can occur.

**V2. B.** A leaderless scheme like original Paxos effectively needs two phases per decision (first to establish who may propose, then to actually propose and get it accepted), whereas a stable, known leader can skip straight to proposing, cutting the common-case round trips roughly in half. A, C, and D are not reasons given in the lecture (and C is factually backwards — fault tolerance depends on server count, not leader/leaderless design).

**V3. B.** With no safety margin above the heartbeat interval, even a single occasionally-dropped or delayed packet (a routine, not catastrophic, network event) is enough to push a follower past its timeout and trigger an unnecessary election — exactly the scenario the lecture's "couple of times the heartbeat interval" minimum guidance exists to avoid. A ignores the lecture's explicit guidance that a safety margin is needed. C is false — nothing in Raft enforces this as a hard requirement at the protocol level (it's an engineering guideline, not a protocol rule the software itself checks). D is an arbitrary, unsupported claim.
