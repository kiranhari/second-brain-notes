---
title: "Chapter 6.1 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 6.1 — Quiz
Unit note: [[Chapter 6.1 - Event-Driven Simulation]] · Answers: [[Chapter 6.1 - Quiz - Answers]]

## Medium

**M1.** What is the main computational drawback of time-driven simulation with a fixed `dt`?
A. It cannot represent elastic collisions at all
B. It costs `O(N²/dt)` to simulate 1 second, forcing a tradeoff between missing fast collisions (dt too large) and excessive computation (dt too small)
C. It requires a priority queue, which is slower than a simple array
D. It only works for exactly 2 particles

**M2.** In the event-driven model, what determines an `Event`'s priority in the priority queue?
A. The number of particles it involves
B. Its predicted time of occurrence
C. The particles' masses
D. The order in which it was created

**M3.** What does `Particle.timeToHitHorizontalWall()` return when the particle is moving away from, or parallel to, the horizontal walls?
A. Zero
B. A negative number
C. `Double.POSITIVE_INFINITY`
D. It throws an exception

## Hard

**H1.** Why does the book's `Event` class encode four different event types (particle-particle, particle-vertical-wall, particle-horizontal-wall, redraw) using the nullness of fields `a` and `b`, rather than, say, a separate `type` enum field?
A. Because Java does not support enums
B. It is a compact (if the book admits, not the "finest OOP") encoding that lets the same `Event` class and comparison logic handle all four cases uniformly
C. Because null checks are faster than enum comparisons in the JVM
D. Because priority queues cannot store enum fields

**H2.** Under the lazy invalidation scheme, what does `Event.isValid()` actually check?
A. Whether the predicted collision time is in the future
B. Whether the two particles are still within collision range
C. Whether the collision counts stored on the Event still match the particles' current counts
D. Whether the event has already been drawn to the screen

**H3.** Per Proposition A, what is the asymptotic cost of initializing the priority queue for an N-particle system, before accounting for the per-operation `O(log N)` heap cost?
A. `O(N)` priority-queue operations
B. `O(N log N)` priority-queue operations
C. `O(N²)` priority-queue operations
D. `O(1)`, since initialization is a single bulk insert

## Very Hard

**V1.** Suppose a naive (unsorted-array-based) priority queue were used instead of the book's binary heap for this simulation. Given Proposition A's operation counts, what would the overall asymptotic simulation cost become, and why does this matter for the book's broader argument about why Chapter 2.4 (priority queues) matters?
A. It would stay `O(N log N)` per collision regardless of the PQ implementation, since the physics dominates
B. It would become `O(N)` or worse per priority-queue operation, making the total cost quadratic or worse per collision rather than linearithmic — demonstrating that the heap specifically, not merely "a priority queue," is what makes large-scale simulation feasible
C. It would have no effect, since `delMin()` is always `O(1)` regardless of implementation
D. The simulation would become incorrect, not just slower

**V2.** Why can't the event-driven approach from this section be applied unmodified to a system of particles under continuous mutual gravitational attraction (an N-body gravity simulation)?
A. Gravity is too weak a force to matter in such simulations
B. Because trajectories under continuous gravitational acceleration are not straight lines between discrete, closed-form-predictable collision instants, so there is no "next event" that can be computed analytically in advance
C. Because priority queues cannot hold floating-point priorities
D. Because gravitational simulations never have collisions, only near-misses
