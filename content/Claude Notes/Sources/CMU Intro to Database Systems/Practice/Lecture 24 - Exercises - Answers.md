---
tags: [book-notes, course-notes, cmu-db, practice, answers]
---

# Lecture 24 - Exercises - Answers

Questions: [[Lecture 24 - Exercises]]

### 1. Trace a 2PC abort
As soon as the coordinator receives P2's `ABORT` vote, it immediately switches to Phase 2 and broadcasts `ABORT` to every participant — including P3, even though P3 never got to cast a vote — and simultaneously (or just before) tells the application the transaction aborted. The coordinator does **not** wait for P3's vote because unanimity is only needed to *proceed toward commit*; a single `ABORT` is sufficient to determine the outcome, since the rule requires every participant to agree to commit, so one dissent already settles the matter. Waiting for P3 would only delay the abort notification with no benefit — the transaction cannot commit no matter what P3 says.

### 2. Degenerate case
Paxos requires only a **majority** of acceptors/participants to agree before a value (or commit decision) is considered chosen; 2PC is the specific point on that same design space where the required quorum size is set to **all** participants rather than a majority. Changing the single parameter "how many participants must agree" from "majority" down to "100%" turns Paxos into 2PC — it isn't a structurally different protocol, it's the same agreement mechanism with its fault-tolerance knob turned all the way down (zero tolerance for any participant being unreachable).

### 3. Design under constraints
Choose quorum size 3 of 5 (majority), not all 5. The lecture's own trade-off: requiring all 5 to respond means the one-node-down scenario the team already knows is common (routine maintenance) would block every write, every time — a self-inflicted outage on a known-frequent event. A majority of 3 tolerates up to 2 simultaneous failures, which comfortably covers "1 node down for maintenance" with room to spare, and only blocks in the "2 nodes down at once" scenario that's never happened in three years. The cost (slightly weaker guarantee than unanimous agreement) is paid only in a scenario this team has empirically never seen, while the benefit (not blocking on routine single-node maintenance) is paid off constantly.

### 4. CAP, worked by hand
1. Partition occurs: the primary and replica can no longer reach each other.
2. The primary assumes nothing is wrong on its end ("I was primary before, I'm still primary") and keeps accepting writes from its own application server.
3. The replica, unable to reach the primary, assumes the primary has crashed (it can't distinguish "partitioned" from "dead") and runs leader election, promoting itself to primary.
4. Now both sides believe they are the sole authoritative primary; each accepts writes from its own application server and reports each write as successfully committed to its own side's outside world.
5. When the partition heals, both sides hold divergent histories that were each independently declared "committed" — reconciliation requires either picking a winner per conflicting record (e.g., last-write-wins by timestamp) or a more sophisticated merge (vector clocks, pushed back to the client), and in all cases some committed-sounding write from one side may need to be silently discarded or manually resolved.

### 5. Pick the right join strategy
Use a **broadcast join**: `Countries` (195 rows) is small enough to copy in full to every node holding a partition of `Orders`, so each node can do a fully local join against its complete local copy of `Countries`. This is specifically *not* a shuffle join because a shuffle join is reserved for the case where **both** tables are too large to broadcast and neither is partitioned on the join key — here, one table (`Countries`) is trivially small, so there's no need to pay the cost of repartitioning the 500M-row `Orders` table at all; only the tiny table needs to move.

### 6. Find the real bottleneck
Per the lecture's own correction, the actual bottleneck in most distributed joins is the **shuffle/repartitioning phase** that feeds the join, not the local join algorithm itself — a hash join running purely on data a node already has locally is fast; the expensive part is getting every node the data it needs in the first place. To confirm this, look at the query's execution plan for an explicit shuffle/exchange/repartition stage preceding the join operator and check how much time and data volume that stage reports — if the shuffle stage dominates total query time while the local hash-join stages are comparatively fast, the fix is to reduce or avoid the shuffle (e.g., by pre-partitioning the hot tables on the common join key, or checking for data skew that's leaving some nodes idle while one node processes a disproportionate share), not to swap out the join algorithm.
