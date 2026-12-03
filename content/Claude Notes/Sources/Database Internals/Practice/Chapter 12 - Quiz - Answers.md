---
title: "Chapter 12 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 12 — Quiz — Answers

Questions in [[Chapter 12 - Quiz]].

## Medium

1. **B.** Entropy is the degree of state divergence between replicas — the thing every anti-entropy mechanism exists to reduce.
2. **A.** Read repair only fixes divergence in the specific data currently being queried; Merkle trees detect divergence across the full dataset, including cold, rarely-accessed data.
3. **B.** A digest read requests a full response from one replica and only a hash (digest) from the rest, falling back to full reads solely when a digest mismatch is detected.
4. **B.** A hint is a record earmarked for a specific down replica, stored temporarily elsewhere and replayed once that replica recovers.
5. **B.** Fanout is the number of randomly selected peers a process contacts during each gossip round.

## Hard

6. **B.** Blocking repair guarantees the contacted replicas are actually synced before the client's read returns, so any subsequent read is guaranteed to see at least as recent a value; asynchronous repair offers no such guarantee at the time the read returns.
7. **B.** Sloppy quorums preserve availability (writes can succeed using non-target healthy nodes) at the cost of consistency — a read against the originally-intended but currently-unreachable replicas may not reflect the latest sloppy-quorum write.
8. **B.** Because the root hash is recursively derived from every underlying range's hash, two matching root hashes imply (with overwhelming probability, barring a hash collision) that the entire underlying dataset matches, without needing to inspect individual records.
9. **B.** Bitmap version vectors precisely track which individual writes (dots) are missing and capture causal relationships between them, rather than relying on coarse overall recency comparison the way last-write-wins timestamps do.
10. **B.** Plumtree maintains an actively-maintained spanning tree for efficient full-message distribution to a small subset of peers, while lazily forwarding message IDs (not full payloads) to the rest, using that lazy layer to detect and repair the tree on failure.

## Very Hard

11. **B.** A spanning tree's weakness is that a single broken link disconnects an entire downstream subtree with no redundant path; Plumtree's lazy-push gossip layer provides exactly that missing redundant path, letting nodes detect gaps and repair the broadcast tree.
12. **B.** Each mechanism reflects a specific, deliberate trade-off (read repair trades full-dataset coverage for narrow scope and low cost; Merkle trees trade full coverage efficiency for expensive recomputation on change), consistent with the chapter's broader theme that optimizing one property of anti-entropy generally costs another.
13. **B.** Other nodes must retain log entries the lagging node still needs, since truncating would discard data it hasn't yet received — so an extended outage directly prevents the rest of the cluster from shrinking their own version-vector logs until that node catches up.
14. **B.** Older events have had more gossip rounds to fully propagate and settle into agreement across the cluster, while very recent events are often still actively spreading and haven't yet reached that same settled state.
15. **B.** Partial views (a small active view plus a larger passive reserve view) avoid the cost of keeping a complete, synchronized membership list at every node under high churn, while still providing fast recovery via the passive view when active-view members fail.
