---
title: "Chapter 5 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 5 exercises — answers

Questions: [[Claude Notes/Books/System Design Interview/Practice/Chapter 5 - Exercises]].

## 1. Removing a server from a 6-server ring, no virtual nodes

Only the keys that were assigned to the removed server move, and they all move to exactly one place: the next server clockwise from the removed server's position. Every other key, belonging to any of the other 5 servers, is completely unaffected, because its own nearest-clockwise-server computation never depended on the removed server's position in the first place. This is the chapter's core locality property: a membership change only disturbs the narrow arc of the ring between the changed node and its previous neighbor.

## 2. One server handling 40% of traffic

This is the "non-uniform key distribution" problem the chapter names explicitly: without virtual nodes, a single physical server occupies exactly one point on the ring, and if that point happens to sit in a hash-space region with no other servers nearby for a long stretch, it absorbs every key in that entire stretch. The fix the chapter gives is virtual nodes: giving every physical server many points scattered around the ring smooths out this kind of unlucky clustering, since each server's total territory becomes the sum of many small, independently-placed slices rather than one large contiguous one.

## 3. Consistent hashing and the celebrity problem

Consistent hashing helps because it spreads data more evenly across more servers overall (with virtual nodes), which reduces the odds that a group of coincidentally popular items (Katy Perry, Justin Bieber, Lady Gaga in the book's recurring example) land on the exact same physical shard purely by chance. What it does NOT solve: consistent hashing balances storage and placement, not access frequency. If three celebrity accounts do happen to land on the same shard (or even just one extremely popular account lands somewhere), that shard still receives disproportionate read traffic; consistent hashing reduces the odds of unlucky co-location, it does not guarantee access patterns stay even once placement is fixed.

## 4. Halving load imbalance from 10% to 5%

The book's cited research shows standard deviation around 10% of the mean at 100 virtual nodes per server, improving to around 5% at 200 virtual nodes per server. So the team should double their virtual node count, from 100 to 200. The cost: twice as much memory spent storing virtual-node metadata per server, since each additional virtual node is another ring entry that must be stored and looked up.

## 5. Finding affected keys when a new server joins a 5-server ring

Starting from the new server's position on the ring, walk anticlockwise (backward) until you reach the previous server already on the ring. Every key that falls within that arc, between the previous server and the new server's position, is affected, and all of them move to the new server, since it is now the first server encountered going clockwise from their position. Every key outside that arc is untouched, because the new server's insertion did not change their own nearest-clockwise-server answer.

## 6. Pushing back on "consistent hashing has no tradeoffs"

This overstates the chapter's own position. Consistent hashing adds real costs the naive modulo approach does not have: a more complex lookup structure (a sorted ring rather than a single division operation), and, if virtual nodes are used to fix uneven distribution, additional memory to store virtual-node metadata per server, tunable but never free. It is also solving a specific problem, minimizing data movement on membership changes, that genuinely does not matter for systems where the server pool essentially never changes; in that narrow case, modulo hashing's simplicity has a real edge with none of consistent hashing's added bookkeeping cost. The correct claim is that consistent hashing is the better default for systems expecting to scale the server pool up or down, not that it dominates in every scenario unconditionally.
