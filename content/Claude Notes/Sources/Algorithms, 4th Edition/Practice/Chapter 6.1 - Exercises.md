---
title: "Chapter 6.1 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 6.1 — Exercises
Unit note: [[Chapter 6.1 - Event-Driven Simulation]]

1. **Temperature.** (Book Exercise 6.7, adapted) Explain, in terms of the simulation's data structures, how you would add a `temperature()` method to `Particle` returning `mass * |velocity|² / (d·k_B)`, and a corresponding `CollisionSystem.temperature()` that averages this over all particles. Why would plotting this periodically be a good sanity check on your simulation's correctness?

2. **Rewind.** (Book Exercise 6.10) After running a simulation, if you negate every particle's velocity and run the system forward again, physically it should retrace its steps exactly and return to the original state. Explain why floating-point arithmetic means this won't be *exactly* true in practice, and how you'd measure the discrepancy.

3. **Index priority queue.** (Book Exercise 6.12) The book's basic design predicts `O(N)` new events per collision and never removes the now-stale ones from the priority queue (lazy invalidation), so the PQ can grow much larger than `N`. Describe how an **index priority queue** (as introduced in Section 2.4 for Dijkstra's algorithm) could instead guarantee the PQ never holds more than `O(N)` entries. What operation would it need beyond a basic `MinPQ`?

4. **Multi-particle collisions.** (Book Exercise 6.2) Why is a *simultaneous* three-particle collision (as in breaking a rack of billiard balls) a genuinely harder case for this event-driven model than the book's two-particle collisions? What assumption made throughout the chapter does it violate?

5. **Eager vs. lazy, concretely.** Suppose particle `a` is involved in 1,000 collisions over the course of a simulation, and on average each collision it's in generates 50 new predicted events (for `a` and the other particle combined). Roughly how many total stale/invalid events end up sitting in the lazy-invalidation priority queue by the end, and why doesn't this hurt the overall `O(log N)`-per-operation guarantee from Proposition A?
