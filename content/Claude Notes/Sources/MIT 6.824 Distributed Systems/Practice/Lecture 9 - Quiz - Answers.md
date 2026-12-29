---
title: "Lecture 9 — Quiz — Answers"
tags: [book-notes, practice, mit-6824, lecture9, quiz, answers]
---

# Lecture 9 — Quiz — Answers

Answer key and explanations for [[Lecture 9 - Quiz]]. Unit note: [[Lecture 9 - More Replication, CRAQ]].

## Medium

**M1. Correct: B.** `create` is exclusive: it succeeds only if the path didn't already exist, and the caller is told which outcome occurred — this is exactly what lets a client know whether *it* won a lock race. (A is false — retries of `create` are not automatically idempotent; C and D describe features ZooKeeper's `create` doesn't have.)

**M2. Correct: C.** Ephemeral znodes are tied to the creating client's session and are deleted once ZooKeeper believes that client has died (no heartbeats). (A describes "sequential," not "ephemeral"; B and D are not real ZooKeeper properties.)

**M3. Correct: C.** Reads in plain chain replication always go to the tail, which answers from its own current state — the one node guaranteed to reflect every write that has fully committed. (A is the write path, not reads; B and D don't match the fixed topology the lecture describes.)

**M4. Correct: B.** The herd effect is exactly this: every waiting client is watching the same resource, so a single release notifies and triggers a retry from all of them simultaneously, most of which fail and have to re-wait. (A, C, D don't describe this mechanism.)

**M5. Correct: B.** Chain replication's commit rule is specifically that a write must reach (and be applied by) the tail — at that point it is known to have already passed through, and be known to, every node in the chain. (A describes a durability mechanism, not chain replication's commit rule; C describes Raft's majority rule, a different scheme; D is not how chain replication works — the configuration manager decides membership, not individual write commitment.)

**M6. Correct: B.** The configuration manager's entire job is to be the single, already-safe (majority-replicated) authority that decides current chain membership, so there's never ambiguity about who's in the chain even during partitions. (A, C, D are not its role per the lecture.)

## Hard

**H1. Correct: B.** If a client simply kept re-waiting on the same next-lower file, it would wait forever in the case where that predecessor died (its ephemeral file auto-deleted) rather than released — the notification for *that* file already fired (on deletion), so re-listing is necessary to discover the new, possibly different, next-lower file to watch. (A is not the actual reason given; C and D are not real ZooKeeper mechanics.)

**H2. Correct: C.** Because every write must flow through every node in sequence in chain replication, a single slow node anywhere in the chain delays every write currently moving through the pipeline, not just new ones — there's no majority-based escape hatch the way Raft has. (A is wrong because reads at the tail are unaffected only if the tail itself isn't the slow node, but the question is about writes specifically being blocked; B understates the effect — it's not just "new" writes, any write mid-flight through that node is slowed; D describes a capability chain replication, as taught, doesn't have.)

**H3. Correct: B.** The mini-transaction pattern gives atomicity for one read-modify-write operation on a single object/key — it is explicitly not a general transaction mechanism supporting arbitrary multi-key read/write sets the way a real database transaction does. (A is wrong — it is made atomic, just narrowly; C and D are not accurate descriptions of the mechanism.)

**H4. Correct: B.** Every node already receives and caches every version via the normal forward write propagation — what it's missing is only the knowledge of *which* of its locally-held versions is the latest one the tail has actually committed, which is why a cheap version-number question suffices instead of re-fetching the data. (A is false — the tail does hold the actual data too; C and D are not real constraints mentioned in the mechanism.)

**H5. Correct: B.** The entire reason chain replication needs a configuration manager is to have a membership authority that cannot disagree with itself even under partitions — if that authority is a single unreplicated server, it reintroduces exactly the single-point-of-failure/split-brain risk the whole two-layer design (lecture section 2.5–2.6) was built to avoid. (A, C, D are not the primary problem.)

## Very Hard

**VH1. Correct: B.** This is precisely the "gray failure" gap the lecture explicitly flags as unresolved (note section 2.7): the configuration manager's view (both reachable from it) says nothing about whether the two nodes can reach *each other*, so each may independently and "legitimately" (from its own local view) conclude the other has failed and try to take over — producing split-brain despite the configuration manager being fully healthy and fully trusted by both. It differs from an ordinary partition (which the scheme handles fine) specifically because the configuration manager's authority is *necessary but not sufficient* here — it was never designed to verify pairwise reachability between chain-adjacent nodes, only each node's reachability from itself. (A ignores that the configuration manager's reachability checks don't cover this case; C and D describe unrelated/incorrect behaviors.)

**VH2. Correct: B.** CRAQ's fast-path benefit depends on the dirty window (time between a node applying a write and the tail's commit ack reaching that node) being short relative to how often reads and writes occur. A long ack-propagation delay combined with moderately frequent writes means the object spends a larger fraction of its time dirty at nodes near the head, forcing more reads onto the slow "ask the tail" path — eroding CRAQ's scaling benefit back toward the plain-chain-replication bottleneck for that specific object, exactly as the note's first-principles section (Claim 2, boundary condition) predicts. (A is wrong — ack latency directly determines dirty-window length; C and D describe behaviors the mechanism doesn't have.)

**VH3. Correct: B.** Raft's own safety guarantee (Lecture 6) is that the configuration manager's internal consensus never produces two different "current configurations" even during a leader crash and re-election — it just temporarily cannot *issue a new one* until a new leader is elected. Meanwhile the chain-replication group has no idea anything is happening at the configuration-manager layer; it simply keeps operating under whatever configuration it was last told, which remains perfectly safe (no split-brain) even if it's now missing the dead node's removal — the chain just can't be updated to exclude that dead node until the configuration manager recovers, which is a liveness/availability cost, not a safety violation. (A, C, D all describe incorrect failure propagation — this is exactly the scenario Raft's majority-overlap and term mechanisms from Lecture 6 are built to prevent from becoming unsafe.)

**VH4. Correct: B.** ZooKeeper's watch mechanism is specifically tied to a particular path's create/delete/modify event — an `exists` call on a whole directory doesn't give the client an event to wait on for "a specific lower-numbered file was just deleted"; without watching that specific file, the client has no efficient, event-driven way to know exactly when to re-check, and would be reduced to inefficient polling instead of the scalable, notification-driven design the algorithm relies on. (A and D are factually wrong about ZooKeeper's API; C mischaracterizes the actual problem, which is about notification mechanics, not staleness.)

## Related
- Questions: [[Lecture 9 - Quiz]]
- Unit note: [[Lecture 9 - More Replication, CRAQ]]
