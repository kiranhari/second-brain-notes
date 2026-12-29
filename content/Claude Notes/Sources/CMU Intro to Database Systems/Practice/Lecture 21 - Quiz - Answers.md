---
title: "Lecture 21 - Quiz - Answers"
tags: [book-notes, practice, cmu-db]
---

# Lecture 21 — Quiz — Answers

Questions: [[Lecture 21 - Quiz]]

## Medium

**M1. B** — Steal determines whether an uncommitted transaction's dirty page may be evicted and overwrite the last-committed version on disk (§3). (A) describes isolation/dirty-reads, not steal. (C) and (D) aren't what steal governs at all.

**M2. B** — Force requires every dirty page a transaction touched to be flushed to disk before the system may acknowledge that transaction's commit (§3). (A) is too fine-grained (force is a commit-time guarantee, not per-write). (C) describes buffer-pool eviction under memory pressure, unrelated to force. (D) confuses force with checkpointing.

**M3. B** — The master pointer always points at the current, committed-only page table/directory (§4). (A) describes the *shadow* page table, the opposite of master. (C) is a concept from MVCC (Lecture 20), not shadow paging. (D) confuses shadow paging with WAL.

**M4. B** — This is the lecture's core rule: the log record must be durable before the corresponding data page is written (§6). (A) reverses the rule. (C) isn't required — only ordering matters, not a single atomic batch. (D) is false — uncommitted transactions' update records are written too, just without a commit record.

**M5. C** — WAL specifically enables steal (since undo is always possible from the log) and no-force (since redo is always possible from the log) together (§6). (A) is the no-steal+force combination that shadow paging implements instead. (B) and (D) are not the combination the lecture identifies as WAL's enabling pair.

**M6. B** — A single query affecting a billion rows produces one logical log record, versus one record per row/page for physical logging (§8). (A) is false — logical logging still needs some notion of before-state conceptually, though it doesn't store per-row undo. (C) is directly contradicted by the lecture ("no magic wand" — replay takes as long as original execution). (D) is false — non-determinism is exactly logical logging's named weakness.

**M7. B** — A checkpoint record is only trustworthy evidence that the dirty pages as of that point got flushed to disk (§10). (A) is false — a checkpoint doesn't require quiescent commits, just a flush of dirty pages, and "all committed" was never the property claimed. (C) is false — old segments can usually be reclaimed, but "delete entirely" overstates it and ignores retention rules (e.g., regulatory). (D) is not something checkpoints affect.

**M8. C** — LMDB is named explicitly as the most prominent production shadow-paging system (§4). (A) and (B) use WAL, the opposite family. (D) is wrong — SQLite's *current* default is WAL mode, not shadow paging (its old pre-2010 rollback journal mode was shadow-paging-flavored, but that's not its current default).

## Hard

**H1. B** — The lecture's described straw-man: copy the page, include only the committing transaction's change, and write that copy out, leaving the uncommitted transaction's change untouched and private (§3). (A), (C), and (D) are not the fix the lecture describes, and (C)/(D) in particular are explicitly raised and rejected or left unresolved in the Q&A.

**H2. B** — Recovery relies on exactly this signal: a transaction's update records with no matching commit record means it must be undone (§6, §10). (A) is false — the records aren't deleted, they're exactly what recovery consults. (C) is false — steal explicitly allows uncommitted changes to reach disk; that's the whole point of needing undo. (D) confuses logical logging with the actual mechanism (commit-record presence/absence), which applies regardless of logging scheme.

**H3. B** — Recording a logical slot (not an exact byte offset) lets the engine move bytes around within a page (e.g., during compaction) without breaking already-written log records that only reference the slot, not the byte position (§8). (A) is incidental, not the reason. (C) is false — physiological logging still records before/after values. (D) is not stated or implied in the lecture.

**H4. B** — Batching commits in a 5ms window adds up to that window's worth of latency to any individual commit while letting many transactions' flushes be combined into one physical write, raising throughput (§7). (A) overstates the cost — it's a bounded, small latency window, not a collapse of durability guarantees. (C) is unrelated — WAL is still required; group commit just batches its flushes. (D) is a non sequitur — group commit works with any logging scheme.

**H5. B** — A single atomic write to the master pointer switches which page table/directory is "current," making an arbitrary number of modified pages visible (or not) as a single logical unit, even though no single hardware write could cover all of them at once (§4). (A), (C), and (D) are not mechanisms the lecture describes, and (C)/(D) describe guarantees hardware does not actually provide.

**H6. A** — Because the main file is only overwritten with new content *during* commit, and the journal always holds the pre-change version, recovery can always safely and unconditionally copy the journal's content back into the main file to restore pre-transaction state, regardless of how far the crash interrupted the commit (§5). (B) is not the stated or true reason. (C) is false — physiological-style diffing is not what the journal records; it holds whole original pages. (D) is false — SQLite's rollback-journal era was explicitly single-writer, not designed for concurrent writers.

## Very Hard

**V1. B** — Shadow paging's recovery is trivial by construction: on crash, you simply ignore whatever was in the shadow area and trust the master pointer, with no redo/undo *process* to interrupt at all — so a second crash mid-"recovery" has nothing stateful in progress to corrupt (§4, §11's aside about ARIES needing to handle exactly this double-crash case that shadow paging sidesteps). (A), (C), and (D) are not properties the lecture attributes to shadow paging.

**V2. B** — Because the naive blocking checkpoint protocol doesn't record which specific transactions were active at the moment the checkpoint was taken, recovery has no shortcut and must scan backward past the checkpoint into earlier log entries to discover T's full update history before it can undo T correctly (§10, explicitly raised as one of the three named weaknesses). (A) is false — force doesn't factor into the naive checkpoint design as described, and T's pages being flushed isn't guaranteed mid-transaction. (C) is false — ignoring T would silently leave its effects applied if steal let any of its dirty pages reach disk. (D) is false — T never committed, so redo doesn't apply.

**V3. B** — If the log's view of "T committed" and the version chain's view of "T's version is visible" ever disagreed after a crash and recovery, some reader could end up seeing a tuple version from a transaction the log doesn't consider committed (or vice versa, missing a version from one it does) — a correctness violation, not just an abstract overlap (§11's explicit forward-reference, reasoned out further in the Lecture 20 note's "Deeper commentary" section). (A) is false — the lecture shows them composing, not being exclusive. (C) is false — MVCC reduces but doesn't eliminate the need for undo (uncommitted versions must still be cleaned up/ignored). (D) is false and contradicts §9's explicit discussion of WAL-based replication working the same way regardless of versioning scheme underneath.

**V4. A** — Non-determinism has a real, implementable fix (capture actual function outputs at original execution, replay those values instead of re-invoking the function) — but there is no equivalent trick for making an hour-long query's replay faster than an hour, since the replay is, by definition, re-executing the same logical work (§8, "no magic wand"). This makes the time-bound property a structural ceiling on logical logging's usefulness for minimizing recovery time, independent of how well the non-determinism problem is solved. (B) is false and irrelevant to the comparison. (C) is false — physical logging doesn't have a replay-time-equals-original-time property at all, since it just reapplies byte diffs. (D) is false — physiological logging, like physical logging, replays fast page/slot-level changes rather than re-executing original logic, so it does not share logical logging's bound.
