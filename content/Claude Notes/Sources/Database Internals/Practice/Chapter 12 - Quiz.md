---
title: "Chapter 12 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 12 — Quiz

No answers here — see [[Chapter 12 - Quiz - Answers]].

## Medium

1. What is "entropy" in the context of this chapter?
   - A) The CPU cost of a query
   - B) The degree of state divergence between replicas
   - C) The number of nodes in a cluster
   - D) A measure of network latency

2. What distinguishes read repair from Merkle-tree-based anti-entropy?
   - A) Read repair fixes divergence only in actively queried data; Merkle trees detect divergence across the entire dataset
   - B) They are the same mechanism
   - C) Merkle trees only work on a single replica
   - D) Read repair requires a dedicated background process

3. What is a digest read?
   - A) A read that returns only a summary of query syntax
   - B) A read where most replicas return only a hash of their local data instead of the full response, falling back to full reads only on a mismatch
   - C) A read that bypasses all replicas except one
   - D) A write-side repair mechanism

4. What is a hint in hinted handoff?
   - A) A performance tuning parameter
   - B) A record temporarily stored by a coordinator or replica, earmarked for a target replica that was down, to be replayed once it recovers
   - C) A cryptographic signature
   - D) A type of consistency level

5. In gossip protocols, what does "fanout" refer to?
   - A) The total number of nodes in the cluster
   - B) The number of random peers a process contacts per gossip round
   - C) The number of replicas required for a write
   - D) The depth of a Merkle tree

## Hard

6. Why does blocking read repair restore read monotonicity, while asynchronous read repair does not?
   - A) Asynchronous repair is always faster and therefore more consistent
   - B) Blocking repair ensures contacted replicas are actually synced before the read returns, guaranteeing a subsequent read sees at least as recent a value; asynchronous repair returns before that guarantee holds
   - C) Monotonicity is unrelated to read repair
   - D) Both provide identical monotonicity guarantees

7. What specific cost does a sloppy quorum trade away to preserve availability?
   - A) Durability
   - B) Consistency — a read against replicas outside the sloppy-quorum write's actual target set may not observe the latest write
   - C) The need for a coordinator
   - D) The replication factor

8. Why does comparing Merkle tree root hashes let two replicas confirm they're in sync without comparing every record?
   - A) Root hashes are computed independently of the underlying data
   - B) A root hash is derived recursively from every underlying data range's hash, so identical root hashes imply (with overwhelming probability) identical underlying data across the whole tree
   - C) Merkle trees only compare the most recently written record
   - D) Root hashes are regenerated randomly each time

9. What specific problem do bitmap version vectors solve that a simple "last write wins" timestamp comparison does not?
   - A) They eliminate the need for any conflict resolution
   - B) They precisely track which individual writes (dots) are missing on a given node, capturing causal relationships, rather than just comparing overall recency
   - C) They require no storage overhead at all
   - D) They only work for single-node systems

10. What is the core idea behind hybrid gossip protocols like Plumtree?
    - A) Eliminating gossip entirely in favor of pure broadcast
    - B) Using an actively maintained spanning-tree overlay (eager push) for efficient full-message distribution to a small peer subset, with a lazy-push gossip layer for IDs and tree repair
    - C) Requiring every node to maintain a full membership list
    - D) Replacing hash-based comparison with timestamp-based comparison

## Very Hard

11. A spanning-tree overlay is more message-efficient than pure gossip but has a specific structural weakness. What is it, and how does Plumtree's hybrid design address it?
    - A) Spanning trees cannot be constructed at all; Plumtree uses only gossip
    - B) A single broken link in a spanning tree can disconnect an entire downstream subtree; Plumtree's lazy-push gossip layer provides a fallback path to detect and repair the tree when this happens
    - C) Spanning trees require a central coordinator, which Plumtree eliminates by using more messages
    - D) Plumtree solves this by increasing the fanout of the gossip layer to infinity

12. Why does the book emphasize that anti-entropy mechanisms generally optimize for one of three distinct parameters (scope reduction, recency tracking, efficient full-dataset comparison) rather than all three at once?
    - A) Because only one mechanism can be used per system
    - B) Because each mechanism's design makes a specific trade-off — e.g., read repair narrows scope but does nothing for cold data; Merkle trees compare everything efficiently but recompute expensively on change — reflecting the chapter's broader theme that optimizing one property typically costs another
    - C) Because the three parameters are actually identical
    - D) Because only Merkle trees are used in production systems

13. A node has been offline for an extended period in a system using bitmap version vectors. What specific operational consequence does this have for the rest of the cluster, according to the chapter?
    - A) No effect; other nodes are unaffected
    - B) Peer nodes cannot truncate their own version-vector logs up to the lagging node's last-seen index, since they must retain records the lagging node still needs once it recovers
    - C) The lagging node is permanently removed from the cluster
    - D) All other nodes must also go offline

14. Why does the chapter describe gossip's consistency character as "convergent consistency," noting nodes have higher agreement probability about older events than newer ones?
    - A) Because gossip protocols explicitly order events by age
    - B) Because older events have had more time (more gossip rounds) to propagate and reach a stable, agreed-upon state across the cluster, while recently introduced events are still actively spreading and may not yet be uniformly known
    - C) Because newer events are always rejected by gossip protocols
    - D) Because convergent consistency is identical to linearizability

15. Comparing HyParView's active/passive view mechanism to maintaining a full membership list at every node, what specific scalability problem does the partial-view approach solve?
    - A) It eliminates the need for any communication between nodes
    - B) It avoids the cost of keeping a complete, up-to-date membership list synchronized at every node under high churn, instead using a small active view for dissemination and a larger passive view as a recovery reserve
    - C) It requires more total messages than a full membership approach
    - D) It only works for clusters smaller than 10 nodes
