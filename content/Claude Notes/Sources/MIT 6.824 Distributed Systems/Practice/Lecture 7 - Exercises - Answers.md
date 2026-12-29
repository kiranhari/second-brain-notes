---
title: "Lecture 7 - Exercises - Answers"
tags: [practice, exercises, answers, mit-6824, lecture7]
---

# Lecture 7 — Exercises — Answers

See the questions in [[Lecture 7 - Exercises]].

## 1. Trace the backup
Leader log (terms): `[1,1,2,2,3,3,3]` (slots 1-7). Follower log: `[1,1,2,2,4]` (slots 1-5).

`nextIndex` starts at 8 (one past the end of the leader's log, length 7).

- **Round 1**: `prevLogIndex=7, prevLogTerm=3`. Follower's log only has 5 slots — it has nothing at slot 7. Reject. Decrement `nextIndex` to 7.
- **Round 2**: `prevLogIndex=6, prevLogTerm=3`. Follower still has nothing at slot 6. Reject. Decrement to 6.
- **Round 3**: `prevLogIndex=5, prevLogTerm=3`. Follower's slot 5 is term 4, not 3 — mismatch. Reject. Decrement to 5.
- **Round 4**: `prevLogIndex=4, prevLogTerm=2`. Follower's slot 4 is term 2 — **match**! Accept. Follower deletes everything after slot 4 (discards its stray term-4 entry at slot 5) and appends the leader's slots 5, 6, 7 (terms 3, 3, 3).

Total: **4 round trips**. This also illustrates why the fast-backup optimization (section 4 of the note) matters — a real follower with hundreds of divergent entries would take hundreds of round trips under this basic scheme.

## 2. Design a test for the Figure 8 danger
One minimal four-server construction (adapting the paper's own Figure 8 shape):
- **S1** is leader in term 2. It appends an entry E to its own log and successfully replicates it to S2 only (2 of 4 — not yet a majority of 4, assuming 4 servers means majority = 3), then crashes before reaching S3 or S4.
- **S3** is elected leader in term 3 (it can win because its log, lacking E, is at least as up to date as S2 or S4's as of this point — depending on exact setup — the key requirement is simply that S3 doesn't have E). S3 does not have E in its log at all.
- **S3** appends a *different* entry (or none) and replicates **only to S2** before also crashing. Now S2 has both the term-2 entry E and whatever S3 sent; by coincidence or further replication, suppose E ends up copied onto a *third* server (S4) through some indirect path (e.g., S4 was behind and catches up via a backup/repair cycle initiated by a server that still had E) — now E sits on a majority (S2, S4, and originally S1) without any leader in term 2, 3, or later ever having gotten a majority of *current-term* acknowledgments specifically for E.
- **S4** is then elected leader in a later term. Because the Section 5.4.1 check only compares *last*-log-entry term/length, not entry-by-entry history, S4 can legitimately win an election without ever having directly, as leader, confirmed E via a majority of its own current-term `AppendEntries` acknowledgments.
- **The danger**: if some earlier piece of code had looked at "E is on a majority right now" and concluded "E must be committed, execute it, reply to the client" — before any leader ever confirmed it via its own current term — a subsequent leader (one elected without E, or one that later decides to overwrite that slot while establishing its own current-term entries) could legally erase E during normal backup-and-overwrite, even though a client may have already been told "done." The construction's essential property is: E's majority-replicated status arose through a *chain* of events across multiple terms/leaders, never through one leader's own current-term majority-commit act — so counting replication alone, without the own-current-term restriction, is unsafe.

## 3. Dropping the Section 5.4.1 restriction
Reusing Lecture 7's own counter-example directly: with the restriction gone, server 1 (log `[...,5,6,7]`, all uncommitted) can win an election purely by having the longest log, timing out first, and voting for itself plus getting votes from servers that no longer check up-to-dateness. Once leader, server 1 sends `AppendEntries` with its own `prevLogIndex`/`prevLogTerm`, triggering the normal backup-and-overwrite mechanism (section 0) on servers 2 and 3 — which *forces* them to delete their committed term-8 entry and replace it with server 1's stale, uncommitted terms 6 and 7.

The safety property that breaks first is **Leader Completeness**: "if a log entry is committed in a given term, it will be present in the logs of every leader for every later term." Server 1, as the new leader, does NOT have the term-8 committed entry in its log at all — a direct, immediate violation. (State Machine Safety breaks as a downstream consequence once servers 2/3 re-execute the overwritten log and potentially diverge from whatever was already applied/replied-to before the overwrite, but Leader Completeness is the first and most direct failure, since it's violated the instant server 1 becomes leader, before any entries are even re-applied.)

## 4. Why volatile state is safe to lose
`commitIndex` and `lastApplied` just record "how far we've gotten" — they are *summaries* that can always be re-derived from more fundamental facts that are either persisted (the log itself) or re-collected over the network (what a majority of replicas currently hold). Specifically: after a restart, a server (especially a newly-elected or re-elected leader) doesn't need to remember its old `commitIndex` — it can send out `AppendEntries` (or, as leader, examine `matchIndex` as followers respond) and, via the same majority-overlap logic Lecture 6 established, work out what *must* have been committed before the crash, because anything now identical across a majority was necessarily committed under the old rules. `nextIndex[]`/`matchIndex[]` are leader-only, per-follower *working hypotheses* about replication progress — they're not facts about the world, they're a leader's current best guess, freshly reconstructed (starting from "end of my log," per Figure 2's initialization rule) every time a new leader takes over anyway, crash or no crash. None of these four fields hold information that is *only* knowable by having remembered it — they're all re-derivable from the persisted log plus a round of communication, which is exactly the property that makes "volatile" (as opposed to "persistent") correct and safe.

## 5. Snapshot-interaction test
1. The leader's `nextIndex` for this follower would, under normal backup-and-overwrite logic, eventually need to walk back toward index 31 or earlier to find the point of agreement.
2. But the leader's own log before index 51 has already been discarded (snapshot covers 1-50) — it has no entries at index 30 or 31 to send via `AppendEntries` at all.
3. The leader detects this (its calculated `nextIndex` for the follower has fallen at or below the snapshot's last-included index, 50) and switches to sending an **`InstallSnapshot`** RPC instead, carrying the entire snapshot (application state as of index 50) plus metadata (`lastIncludedIndex=50`, `lastIncludedTerm=<term of entry 50>`).
4. The follower receives `InstallSnapshot`, discards its own log entirely (since the snapshot supersedes everything the follower had, including its stale entries up to 30), and asks its own application layer to absorb the snapshot, jumping its state directly to "as of index 50."
5. The leader then follows up with ordinary `AppendEntries` RPCs carrying whatever log entries exist *after* index 50, bringing the follower the rest of the way to fully caught up.
6. Plain `AppendEntries` alone cannot do this because `AppendEntries` can only send entries the leader *still has in its log* — once the leader has compacted (discarded) indices 1-50, there is no log data left to send for that range; only the snapshot encodes the cumulative effect of those indices.

## 6. Classify the history
Operations: `write(X,5)` → finishes before `write(X,9)` starts. `write(X,9)` → finishes before `read(X)→9` starts. `read(X)→5` overlaps with `write(X,9)` (starts before it finishes, finishes after it finishes).

Ordering constraints:
- Real-time: `write(X,5)` before `write(X,9)` (non-overlapping, 5 finishes before 9 starts).
- `read(X)→9` must come after `write(X,9)` (it saw the value written by that write) — consistent with real time already, no new constraint beyond what's forced.
- `read(X)→5` saw value 5, so it must come after `write(X,5)` and, crucially, **before `write(X,9)`** in the chosen total order (since no write after `write(X,5)` other than possibly `write(X,9)` exists, and if `read(X)→5` came after `write(X,9)` in the order, it should have seen 9, not 5).

Check for a cycle: is there any real-time constraint that forces `read(X)→5` to come *after* `write(X,9)`? The problem states `read(X)→5` only overlaps with `write(X,9)` — it starts before `write(X,9)` finishes. That does NOT force a real-time ordering between them (overlapping operations can be placed in either order in the chosen total order, as long as the "most recent write" rule is respected). So we are free to place `read(X)→5)` **before** `write(X,9)` in the total order (even though part of it executed concurrently with `write(X,9)` in real time — that's allowed, since real-time ordering only constrains *non-overlapping* operations).

**Valid total order**: `write(X,5) → read(X)→5 → write(X,9) → read(X)→9`. This satisfies both rules (real-time order for the one non-overlapping pair; each read sees its immediately preceding write). **This history is linearizable.**
