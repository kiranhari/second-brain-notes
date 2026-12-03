---
title: "Chapter 6 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 6 exercises — answers

Questions: [[Claude Notes/Books/System Design Interview/Practice/Chapter 6 - Exercises]].

## 1. N=5, W=2, R=2

W + R = 4, and N = 5, so W + R <= N, meaning strong consistency is NOT guaranteed. There is no mathematical guarantee that every possible write quorum of 2 overlaps with every possible read quorum of 2 out of 5 replicas; a read could legitimately miss the replica holding the latest write. The smallest fix keeping N=5: raise either W or R by 1, to make W + R = 6 > 5. For example, W=3, R=2 (or W=2, R=3) would satisfy W + R > N and guarantee strong consistency, at the cost of one of the two operations (whichever side grew) now needing to wait for one additional replica to respond.

## 2. Two concurrent, non-causally-related writes

Assume the key currently has clock `[Sx, 2]` before either write. The first write (routed to server Sy) produces a new version with clock `[Sx, 2], [Sy, 1]`. The second write (routed to server Sz) produces clock `[Sx, 2], [Sz, 1]`, independently, since neither write saw the other's result. A third client reading both versions compares their clocks using the sibling rule: in `[Sx, 2], [Sy, 1]` versus `[Sx, 2], [Sz, 1]`, server Sy's counter (1) is present in one version and absent in the other, and server Sz's counter (1) is present in the other and absent in the first, so neither version's clock dominates the other across every participant. This is exactly the conflict signature, and the client must reconcile the two versions (for example, merging them, or picking one and writing a new version with an updated clock reflecting both prior writers).

## 3. A node unreachable for 10 minutes

During the 10 minutes: the gossip protocol eventually marks the node offline, once its heartbeat counter has not advanced past the defined threshold (detected via peer-to-peer gossip, not a single server's say-so). Once marked offline, sloppy quorum kicks in: writes and reads that would have gone to this node instead use the next healthy server on the ring, which temporarily absorbs the down node's share of traffic. This stand-in server accumulates the down node's writes under hinted handoff. In the minute after the node reconnects: the standing-in server detects (or is informed) that the original node is back, and hands off the accumulated writes back to it, restoring the original node to its rightful share of the data without the system ever having been unavailable for that key range.

## 4. Gossip protocol versus all-to-all multicasting

All-to-all multicasting means every node directly informs every other node of its status, which means the total number of messages grows roughly with the square of the node count: at 10 nodes this is a manageable ~45-90 messages per round, but at 10,000 nodes it balloons to roughly 50-100 million messages per round, which is completely impractical. Gossip protocol instead has each node periodically share its heartbeat state with only a small, random subset of peers, who then propagate it further; information still reaches the whole cluster eventually, but the per-node message cost stays small and roughly constant regardless of total cluster size, which is exactly why it scales to the 10,000-node case where multicasting would not.

## 5. Merkle tree root hash mismatch

A root hash mismatch means the two replicas are not identical somewhere, but the system does not yet know where. The next step is descending into the root's children (left and right, in the book's toy example, the buckets), comparing each child's hash in turn. Wherever a child's hash matches, that entire subtree (all the buckets and keys under it) is known to be identical and gets skipped entirely, no further comparison needed. Wherever a child's hash mismatches, the system recurses further into that subtree, repeating the same compare-and-skip-or-descend logic, until it isolates the exact bucket (or buckets) that actually differ. This is cheaper than comparing every key directly because the cost scales with how much of the tree actually diverges, not with the total number of keys; two nearly-identical replicas with one differing key resync just that one bucket, not the whole dataset.

## 6. Bank balance versus social media like count

For the bank balance-checking system: a CP choice, prioritizing strong consistency even at some availability cost, since showing a stale or wrong balance is unacceptable (this matches the book's own CP example directly). A plausible configuration: N=3, W=2, R=2, satisfying W + R > N (2+2=4 > 3), guaranteeing strong consistency, with the system returning an error rather than a possibly-stale balance during a partition. For the social media like count: an AP choice, prioritizing staying available and fast even if the count is briefly off by a little, since a like count being off by a few for a short window is a minor cosmetic issue, not a correctness failure. A plausible configuration: N=3, W=1, R=1, optimizing for low latency on both reads and writes, accepting that a read might occasionally return a slightly stale count until eventual consistency catches up. The underlying principle: the right N/W/R configuration is a direct reflection of how costly staleness actually is for that specific piece of data, not a fixed, one-size-fits-all setting.
