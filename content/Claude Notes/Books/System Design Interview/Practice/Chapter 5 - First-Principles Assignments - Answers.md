---
title: "Chapter 5 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 5 first-principles assignments — answers

Assignments: [[Claude Notes/Books/System Design Interview/Practice/Chapter 5 - First-Principles Assignments]].

## Assignment 1: locality of change

1. **Restated claim:** When you add or remove a server, only the data physically near that server on the ring needs to move; everything else stays put.
2. **Assumption:** The hash function used to place both servers and keys on the ring is the same function used for lookup, and it never changes; if the hash function itself changed, every key's position (and therefore owner) would shift regardless of server membership.
3. **Ground truth:** A key's owner is computed purely as a function of the key's own fixed position on the ring and the current set of server positions nearby it, never as a function of the total server count. Removing that dependency on total count is what makes the whole system's behavior "local."
4. **Rebuilt argument:** Under modulo hashing, every key's answer is `hash(key) mod N`, and N appears directly in every single key's calculation; change N and every answer can change. Under ring hashing, a key's answer is "the first server clockwise from here," a question whose answer only depends on which servers happen to sit near that key's specific position, not on how many servers exist in total. Removing a distant server literally cannot affect a key whose nearest server was never the removed one.
5. **Boundary:** If a system has very few servers (say 2 or 3) and no virtual nodes, each server's "territory" on the ring is so large that almost any single key has a reasonable chance of being near the removed server anyway; locality is still technically true (most keys genuinely are unaffected), but with so few servers, "most keys" might still be an uncomfortably large fraction in absolute terms, especially if that one removed server happened to own a disproportionately large arc.

## Assignment 2: virtual nodes and balance

1. **Restated claim:** More virtual nodes per server makes every server's share of the data more equal to every other server's share.
2. **Assumption:** "Balance" here means storage/key-count balance specifically, derived from how evenly virtual-node positions happen to scatter around the ring, not necessarily balance in actual read/write traffic (which the chapter's own first-principles breakdown notes is a separate property).
3. **Ground truth:** This is a sampling argument. A single random point on a circle can land anywhere, including in an unlucky cluster with other points. But the average position of many random points, scattered independently, converges toward being spread evenly, the same reason flipping a coin 1,000 times gives a more reliably-close-to-50/50 split than flipping it 3 times. More virtual nodes is just more independent samples per server.
4. **Rebuilt argument:** Each server's share of the ring is the sum of many small, independently-placed slices instead of one single slice. Having many small random slices averages out much more reliably than having one single random slice, the same statistical reason a bigger sample size gives a more predictable average in general.
5. **Boundary:** Past a certain point, adding more virtual nodes keeps shrinking the imbalance by smaller and smaller amounts (this is how averaging over more samples works, each additional sample helps less than the one before it), while memory cost for storing virtual-node metadata keeps growing linearly. The right stopping point is wherever the next incremental balance improvement stops being worth its added memory cost for your specific system, which is exactly why the book frames this as tunable rather than fixed.

## Assignment 3: choosing a partitioning algorithm

1. **Restated claim:** For most systems, mapping servers and keys onto a ring, with multiple points per server, is the best way to split data across machines.
2. **Hidden assumption:** "Best" here implicitly means best when you need both low lookup cost AND the ability to remove any server at any time (arbitrary removal), which is not every system's actual requirement.
3. **Ground-truth property optimized for:** The ring-with-virtual-nodes combination is the only one of the four algorithms this chapter's community research names that achieves both arbitrary removal and fast, cheap lookup simultaneously, at the cost of needing to store the ring itself as real state.
4. **Rebuilt decision rule:** Use the ring as your default. Switch to jump hash only if you genuinely never need to remove from the middle of your server list and want zero stored state. Switch to rendezvous hashing only if your server count is small enough (a few dozen) that its per-lookup cost of checking every server stays cheap. Switch to Maglev only if you need guaranteed O(1) lookups at extreme scale and can tolerate rebuilding a table on membership changes instead of incrementally patching it.
5. **Boundary where the ring would be the wrong choice:** A network load balancer operating at extremely high request volume, where lookup speed is the single most important factor and membership changes are comparatively rare, is a case where Maglev's O(1) precomputed-table lookup would outperform the ring's lookup-via-walk approach; this is exactly why Google built Maglev instead of just using a ring for this specific, lookup-latency-critical use case.
