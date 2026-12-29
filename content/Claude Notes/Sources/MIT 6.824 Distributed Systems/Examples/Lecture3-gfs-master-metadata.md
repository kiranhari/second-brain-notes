---
title: "Lecture 3 — GFS master metadata (worked example)"
tags: [example, mit-6824, lecture3, gfs]
---

# GFS master metadata — a worked, concrete instance

Companion to [[Lecture 3 - GFS]], Section 3 ("Architecture: clients, one master, many chunkservers") and Section 5 ("The write path"). This is a small, fully filled-in instance of the master's two metadata tables for a toy 3-chunk file, `"log.txt"`, replicated 3x, followed by a trace of exactly which fields change across three scenarios the lecture only describes in prose: a normal record append, a master reboot, and a primary reassignment after a timeout.

## Starting state

**File table** (non-volatile — survives a crash):

| File name | Chunk handles (in order) |
|---|---|
| `log.txt` | `[H1, H2, H3]` |

**Chunk table** (mixed volatility — see the per-field notes):

| Chunk handle | Servers (volatile) | Version (NV) | Primary (volatile) | Lease expires (volatile) |
|---|---|---|---|---|
| `H1` | `[S1, S2, S3]` | 4 | `S2` | `t0 + 60s` |
| `H2` | `[S4, S5, S6]` | 2 | `S5` | `t0 + 60s` |
| `H3` | `[S1, S4, S7]` | 1 | *(none yet)* | *(none)* |

`H3` is the file's last (currently shortest/newest) chunk — this is the one a client appending to `log.txt` will actually touch.

## Scenario A — a normal, fully successful record append to H3

1. Client asks master: "append to `log.txt`." Master looks up `log.txt` → `[H1, H2, H3]`, sees `H3` has no primary yet.
2. Master finds replicas of `H3` reporting version 1 (all three: `S1`, `S4`, `S7` are up to date). It picks `S4` as primary, `S1`/`S7` as secondaries.
3. **Mutation 1**: chunk table row for `H3` — version stays 1 (no new primary was being *replaced*, this is the *first* primary assignment, so per the lecture's own rule the version only increments when an existing primary is being *replaced* after a prior assignment; a first-ever assignment is the edge case Morris doesn't fully pin down, so this worked example treats it as "assign without incrementing," flagged here as a judgment call, not a lecture-stated fact).
4. Master sets: `primary = S4`, `lease expires = t1 + 60s`. This part is a genuine mutation to the volatile in-memory table — nothing here needs to hit disk, since these two fields are volatile per the lecture's own reasoning.
5. Client pushes data to `S4`, `S1`, `S7` (temp location); all three ack.
6. Client tells `S4` (primary) "append it." `S4` picks offset 0 (chunk is currently empty), tells `S1`/`S7` to write at offset 0. Both ack.
7. `S4` replies "success" to client.

**Net change to the tables**: only the `H3` row's `primary` and `lease expires` fields changed (both volatile, in-memory only) — no write to the master's on-disk log was needed for this step, since nothing *non-volatile* changed. This matches the lecture's claim that assigning a primary to an *existing* chunk with a known-current version doesn't require touching disk.

## Scenario B — the master reboots right after Scenario A

1. Master process crashes and restarts. Everything volatile is gone: it no longer remembers *any* server list, *any* primary, or *any* lease expiration for any chunk.
2. Master reloads its on-disk state: the most recent checkpoint, then replays the log entries written since that checkpoint. This recovers the **file table** (`log.txt` → `[H1, H2, H3]`) and the **version numbers** (`H1`:4, `H2`:2, `H3`:1) — both non-volatile.
3. Master does **not** yet know which servers hold which chunks. It waits for chunkservers to report in (heartbeats): `S1` says "I hold `H1`@v4 and `H3`@v1"; `S2` says "I hold `H1`@v4"; etc. The master rebuilds the volatile server-list field entirely from these reports.
4. **Crucially**: if, say, `S7` is slow to reboot and hasn't reported in yet, the master's rebuilt server list for `H3` is temporarily just `[S1, S4]` instead of `[S1, S4, S7]` — this is exactly the scenario the lecture describes (44:54) where the master must be prepared to wait, potentially a long time, rather than treat an incomplete set of up-to-date reports as "no up-to-date replicas exist."
5. No chunk currently has a primary or lease (both volatile, both lost in the crash) — the next client that wants to write to any chunk will trigger a fresh primary-election sequence (like Scenario A), with a **fresh version-number comparison** gating which servers are even eligible to be considered.

**Net change to the tables**: the `primary` and `lease expires` columns for every chunk are reset to "none" after reboot; the `servers` column is rebuilt incrementally and may be temporarily incomplete; the file table and version-number column are unaffected (they were never lost, because they're non-volatile).

## Scenario C — primary reassignment after the master can't reach S4 (H3's primary)

Picking up after Scenario A, imagine the master's periodic ping to `S4` (primary for `H3`) starts failing.

1. **Wrong move** (what the lecture explicitly warns against): master immediately picks a new primary, say `S1`, for `H3` *without waiting*. If `S4` is actually still alive (just partitioned from the master, not from clients or from `S1`/`S7`), **both `S4` and `S1` now believe they're the primary for `H3`** — split brain, exactly as described in [[Lecture 3 - GFS]] Section 6.
2. **Correct move**: master waits until `t1 + 60s` (the lease `S4` was granted in Scenario A) has fully elapsed. By the lease's own contract, `S4` is now *guaranteed* to have stopped accepting write requests for `H3`, regardless of whether it's actually dead or just partitioned.
3. Only now does the master proceed: re-checks version numbers (`H3` is still version 1, since no new data changed it after Scenario A — `S4` never got to serve another successful append before going silent), finds `S1` and `S7` are up to date, picks (say) `S1` as the new primary.
4. **Mutation**: this *is* a primary replacement (not a first assignment), so per the lecture's stated rule, the master **increments the version number to 2** and writes this to disk *before* anything else — this is the non-volatile mutation that must survive a crash, because a stale `S4` coming back online later must never be mistaken for current (it's still stuck at version 1).
5. Master sets `primary = S1`, grants a fresh 60s lease, and tells `S1`/`S7` the new version number 2, which they persist to disk.

**Net change to the tables**: `H3`'s version number increments (1 → 2, non-volatile, disk write required); `primary` changes from `S4` to `S1` (volatile); `lease expires` resets to a new 60s window (volatile); the dropped `S4` is **not** immediately removed from the `servers` list — per the lecture, GFS has no immediate mechanism for this, so `S4` lingers in the server list until the master's own heartbeat bookkeeping eventually notices it's unresponsive, "but only later."

## What this worked example is deliberately not
This is a hand-traced, in-memory mental model, not runnable code — GFS's actual master involves real RPC, real disk I/O timing, and real concurrent request interleaving that this simplified trace glosses over. Its purpose is purely to make the volatile/non-volatile distinction and the version-number/lease mechanics from [[Lecture 3 - GFS]] concrete enough to predict correctly before you re-read the note's own explanation.
