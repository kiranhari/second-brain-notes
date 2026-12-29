---
title: "Chapter 6.1 — Event-Driven Simulation"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 6.1
tags: [book-notes, algorithms, context, simulation]
status: done
---

# Chapter 6.1 — Event-Driven Simulation

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 6 "Context," opening pages and "Event-driven simulation," pp. 853–865. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Simulating colliding particles doesn't need to check every pair at every fixed time step (time-driven simulation, `O(N²/dt)` and prone to missing fast collisions) — a heap-based priority queue of *predicted future collision times* lets the simulation jump directly from one actual event to the next, turning an infeasible calculation into a feasible one.

## Why this matters
This is the book's first "Context" example: a direct, concrete demonstration that a data structure studied purely abstractly (the binary-heap priority queue of Section 2.4) is the thing that makes a real scientific computation (molecular dynamics, astrophysics, statistical mechanics) practical rather than merely theoretical.

## Direct quotes from the source
> [!quote] On the book's framing of why algorithms matter
> "The 20th century was the century of the equation, but the 21st century is the century of the algorithm." (B. Chazelle, as quoted by the authors)

> [!quote] On the fundamental challenge of time-driven simulation
> "If dt is measured in seconds... it takes time proportional to N²/dt to simulate an N-particle system for 1 second. This cost is prohibitive... The challenge is that if we make dt too small, the computational cost is high, and if we make dt too large, we may miss collisions."

> [!quote] On the event-driven alternative
> "We pursue an alternative approach that focuses only on those times at which collisions occur... we maintain a priority queue of events, where an event is a potential collision sometime in the future... The priority associated with each event is its time, so when we remove the minimum from the priority queue, we get the next potential collision."

> [!quote] On the lazy approach to invalidated events
> "When a particle is involved in a collision, we leave the now-invalid events associated with it on the priority queue and essentially ignore them when they come off."

## The chapter in full (so you never need to go back to the source)

### 1. Why this chapter exists
This closing chapter of the book is explicitly a "context" chapter: rather than introducing new core algorithms, it shows the book's existing toolkit (priority queues, balanced trees, string sorts, graph search) solving real, previously-infeasible problems in commercial computing, scientific computing, engineering, and operations research (OR). The authors note that B-trees (6.2) power modern databases, suffix arrays (6.3) power text indexing/genomics, and network-flow (6.4) connects OR's shortest-paths problem to a much broader class of problems via reduction (6.5), closing with the open question of which problems have *no* efficient algorithm at all (6.6, intractability).

### 2. The hard-disc model
The example problem: simulate N particles (idealized as discs) moving and colliding elastically inside a container, used to study statistical mechanics (relating microscopic particle motion to macroscopic properties like temperature and pressure — used historically by Maxwell, Boltzmann, and Einstein, e.g. to explain Brownian motion). Model assumptions: particles have known position, velocity, mass, and radius; they interact only via elastic collisions with each other and with walls; no other forces act, so between collisions particles travel in straight lines at constant speed.

### 3. Time-driven vs. event-driven simulation
**Time-driven simulation** advances the clock by a fixed `dt`, and at each step checks *all pairs* of particles for collisions, backing up to the exact collision moment if one is found. This costs `O(N²/dt)` to simulate 1 second — doubly punishing, since real applications want both large `N` and small `dt` (to avoid missing fast collisions), and the two requirements fight each other.

**Event-driven simulation** instead maintains a **priority queue of predicted future events** (a particle hitting a wall, two particles colliding, or a periodic "redraw" event), each prioritized by its predicted time. Repeatedly removing the minimum gives the next actual event to process — no time is wasted simulating intervals where nothing happens, and no collision is ever missed regardless of how fast it occurs, because collisions are predicted analytically rather than discovered by sampling at fixed intervals.

### 4. Collision prediction and resolution
Given a particle at position `(rx, ry)` with velocity `(vx, vy)` and radius `s`, hitting a vertical wall at `x=1`: if `vx` is positive, the time to collision is `dt = (1 - s - rx) / vx`; if `vx ≤ 0`, no collision with that wall is coming. The symmetric calculation applies to horizontal walls and (more intricately) to particle-particle collisions. A `limit` parameter bounds how far into the future predictions are tracked, so irrelevant far-future events are simply never enqueued.

Resolution: on hitting a vertical wall, the velocity flips its x-component, `(vx, vy) → (-vx, vy)`; particle-particle collisions update both particles' velocities according to conservation of momentum and kinetic energy (full physics deferred to Exercise 6.1).

### 5. Invalidated events — the lazy approach
Many predicted collisions never actually happen, because some *other* collision changes one of the two particles' trajectories first. Rather than searching the priority queue to remove now-stale events (the **eager** approach, which needs a priority queue supporting arbitrary removal), the book uses the **lazy** approach: each particle tracks a `count()` of how many collisions it's been in. Each `Event` records the `countA`/`countB` values of its particles *at creation time*. When an event comes off the queue, `isValid()` checks whether either particle's current count has changed since — if so, the event is silently discarded (ignored, not processed) rather than simulated. This is a direct echo of the lazy-deletion pattern already seen for Prim's MST algorithm in Section 4.3.

### 6. Software architecture: Particle, Event, CollisionSystem
- **`Particle`**: encapsulates position/velocity/mass/radius and all collision physics — `move(dt)`, `timeToHit(Particle b)`, `timeToHitHorizontalWall()`/`timeToHitVerticalWall()` (returning `Double.POSITIVE_INFINITY` when no collision course exists), `bounceOff(Particle b)`, `bounceOffHorizontalWall()`/`bounceOffVerticalWall()`, and `count()`.
- **`Event`** (private inner class of `CollisionSystem`, implements `Comparable<Event>` by `time`): holds `time`, particles `a`/`b`, and their counts at creation. A clever encoding distinguishes event types by which of `a`/`b` is `null`: both non-null = particle-particle collision; only `a` non-null = `a` hits a vertical wall; only `b` non-null = `b` hits a horizontal wall; both null = a periodic redraw event. The book candidly calls this "not the finest object-oriented programming," but notes it enables simple, uniform client code.
- **`CollisionSystem`**: the client. `predictCollisions(a, limit)` computes every potential future collision involving particle `a` (with every other particle, and with each wall) and enqueues an `Event` for each one that falls within `limit`. `simulate(limit, Hz)` runs the main loop: initialize the queue with every particle's predicted collisions, then repeatedly `delMin()` an event, skip it if invalid, else advance every particle's position to the event's time, resolve the collision (updating velocities), and re-run `predictCollisions()` for the particle(s) just involved (since their trajectories just changed, their old predictions are now obsolete and new ones must be computed).

### 7. Performance
**Proposition A**: an event-based simulation of N colliding particles requires at most `N²` priority-queue operations for initialization (every pair of particles must be checked once) and at most `N` priority-queue operations per actual collision (one re-prediction per particle involved, times the number of other particles/walls), plus one extra operation per invalidated collision. Using the book's `O(log N)`-per-operation heap-based priority queue (Section 2.4), each collision therefore costs linearithmic time — made feasible specifically *because* of the heap, not despite the `N²`/`N` factors, which would otherwise dominate with a naive (unsorted) priority queue implementation.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Time-driven simulation | Fixed `dt`, checks all pairs every step; `O(N²/dt)` — too small `dt` is slow, too large `dt` misses collisions |
| Event-driven simulation | Priority queue of predicted collision times; jump directly to the next real event |
| Hard-disc model | Particles are discs with position/velocity/mass/radius; elastic collisions only, no other forces |
| Collision prediction | `dt = (1 - s - rx) / vx` style calculation per wall/particle pair; `+∞` if no collision course |
| Lazy invalidation | Each particle has a `count()`; events record counts at creation; stale events are discarded, not removed, when dequeued |
| Eager alternative | Actively remove stale events from the PQ — needs a PQ supporting arbitrary removal, more complex |
| Event encoding | `a`/`b` nullness encodes 4 event types: particle-particle, particle-vertical-wall, particle-horizontal-wall, redraw |
| Performance | `O(N²)` PQ ops to initialize, `O(N)` PQ ops per real collision, each `O(log N)` — feasible only via the heap |

## Explain it simply (the Feynman test)
Imagine bouncing balls on a pool table and you want to know exactly when and where they'll hit each other. One way is to check the whole table every tiny fraction of a second, for every pair of balls — exhausting, and if you check too rarely you might miss a fast collision entirely. The smarter way: for each ball, calculate exactly when it *would* hit something if nothing else changed, write that time on a sticky note, and put all the sticky notes in a pile sorted by time (that's the priority queue). Pull the earliest note, handle that collision, and since the two balls involved now have new directions, throw away their *other* old sticky notes (they're based on stale information) and write fresh ones. You never do unnecessary work checking "did anything happen yet?" — you always jump straight to the next real event.

The "lazy" trick: instead of literally hunting through the pile to physically remove old sticky notes (slow), each ball gets a tally counter ("I've been hit 3 times so far"). Each sticky note remembers what the tally was when it was written. When you pull a note off the pile, you just glance at the tally — if it's changed since the note was written, you know the note is stale, so you toss it without acting on it. Cheaper than searching the whole pile for notes to remove.

## First-principles breakdown
**Claim: event-driven simulation is strictly better than time-driven simulation for this problem.**
1. *Plain statement*: computing only the moments something actually happens is cheaper and more accurate than repeatedly checking "did anything happen" at arbitrary fixed intervals.
2. *Fundamentals it depends on*: the collision times must be **analytically predictable** in closed form from the current state (position, velocity) — this is true for the idealized elastic-collision model (straight-line motion between collisions, exact physics formulas for exactly when two moving discs touch), but would NOT be true for a system where forces are continuously acting and trajectories are curved and not solvable in closed form (e.g. gravity between many bodies — an N-body simulation) — there, you genuinely cannot know "when will X happen" without actually stepping forward in small increments, so time-driven simulation (or numerical integration) becomes unavoidable.
3. *Empirical vs. structural*: this isn't an empirical tuning choice, it's structural — the entire efficiency gain comes from replacing "guess-and-check at fixed intervals" with "compute the exact answer directly," which is only possible because the underlying physics (straight-line motion, exact collision formulas) admits a closed-form answer.
4. *Rebuild*: whenever a system's future state between discrete "interesting moments" is exactly computable without approximation, and those interesting moments can be predicted in closed form, event-driven simulation beats time-driven simulation outright — the priority queue is just the bookkeeping tool that always jumps to the soonest interesting moment.
5. *Boundary*: this breaks down the moment forces act continuously and nonlinearly on particles (not just at discrete collision instants) — then there's no "next event" to jump to, because something is always changing, and you're back to a time-driven (or adaptive-step numerical integration) approach.

## Visual representation

```mermaid
flowchart TD
    Init["Initialize: predictCollisions() for every particle"] --> PQ[("Priority queue of Events,\nordered by predicted time")]
    PQ --> Pop["delMin(): pop earliest predicted event"]
    Pop --> Valid{"isValid()?\n(counts unchanged since creation)"}
    Valid -- No --> PQ
    Valid -- Yes --> Advance["Advance all particles to event time\n(straight-line motion)"]
    Advance --> Resolve["Resolve collision: update velocities\nof the involved particle(s)"]
    Resolve --> Repredict["predictCollisions() again\nfor the just-updated particle(s)"]
    Repredict --> PQ
```

```mermaid
flowchart LR
    TD["Time-driven: fixed dt\ncheck ALL pairs every step\nO(N^2/dt) total"] -. "dt too small" .-> Slow["excessive computation"]
    TD -. "dt too large" .-> Miss["may miss fast collisions"]
    ED["Event-driven: priority queue\nof predicted collision times"] --> Fast["jump directly to next real event\nO(log N) per PQ op, never misses a collision"]
```

## Worked example — built directly in your vault
A full, runnable `CollisionSystem`/`Particle`/`Event` implementation (with real physics for wall and particle-particle elastic collisions, graphics, and animation timing) is substantial scaffolding beyond this note's scope and beyond what the book itself includes inline (it defers the physics to Exercise 6.1 and provides only partial code). Rather than build an incomplete or physics-inaccurate stand-in, this unit's runnable-code effort is concentrated on 6.2–6.4, which have complete, self-contained algorithms in the book's text. If you want to actually build this simulation, the real path is: implement `Particle.bounceOff()`/`bounceOffHorizontalWall()`/`bounceOffVerticalWall()` using the elastic-collision formulas from Exercise 6.1, then wire up `CollisionSystem` exactly as outlined in "The chapter in full" above — the priority-queue logic itself is a direct, simple application of `MaxPQ`/`MinPQ` from [Chapter 2.4 - Priority Queues](<Chapter 2.4 - Priority Queues.md>), already built and verified in this vault's `Examples/Heap.java`/`MaxPQ.java`.

## Real-world implementation guide
The core pattern here — "replace polling/fixed-interval checking with a priority queue of predicted future events" — recurs constantly outside physics simulation:
1. Identify whether your system's "next interesting moment" can be predicted in closed form from current state (as with elastic collisions), or only discovered by stepping forward (as with complex continuous dynamics).
2. If predictable: build an event type holding (predicted time, relevant entities), and a priority queue ordered by that time.
3. Decide eager vs. lazy invalidation: lazy (a generation/version counter checked on dequeue) is simpler to implement correctly and is usually preferred unless the volume of stale events becomes a genuine memory/performance problem.
4. After processing an event, only re-predict events for the entities that event actually changed — don't recompute everything from scratch.

Checklist:
- [ ] Find a polling loop in your own code/systems that checks "has X happened yet?" on a fixed timer.
- [ ] Ask whether the next occurrence of X is analytically predictable from current state.
- [ ] If yes, consider replacing the poll loop with an event priority queue and a lazy-invalidation counter, following this section's pattern.

## What the source doesn't tell you — community perspective (2024–2025)
- **This exact algorithm (event-driven hard-disc molecular dynamics) remains the standard approach in computational physics today** — modern implementations (e.g., in molecular dynamics packages like LAMMPS's event-driven modes, or dedicated research codes) still use a priority queue of predicted collision times with lazy invalidation, essentially unchanged in structure from this 1960s-era technique, though modern versions often use more sophisticated spatial partitioning (cell lists, as hinted at in Exercise 6.4) to avoid the `O(N²)` all-pairs prediction cost at initialization.
- **The "eager vs. lazy" priority-queue invalidation tradeoff discussed here generalizes directly to discrete-event simulation (DES) frameworks** used in operations research, network simulation (e.g., ns-3), and game engines — the same lazy-counter trick (sometimes called a "generation" or "epoch" counter) is a standard pattern for invalidating stale callbacks/timers in event loops and game physics engines.
- **A known practical gotcha not mentioned in the book**: floating-point roundoff in the collision-time calculations can, over a long simulation, cause particles to very slightly overlap or drift, which can cascade into numerically "impossible" negative predicted times; production implementations typically add small epsilon-tolerances when comparing times or detecting collisions, a standard numerical-methods concern this introductory treatment doesn't dwell on.

## Deeper commentary — how this applies to your setup specifically
Even outside physics, this section's real lesson is a general systems-design one: whenever you catch yourself writing a polling loop ("check every N milliseconds whether something happened"), ask first whether the "something" is actually predictable in closed form — if it is, a priority-queue-of-predicted-events design is very likely to be both simpler and asymptotically better than any fixed-interval polling scheme, regardless of the specific domain.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Recognize the time-driven vs. event-driven simulation tradeoff as a general pattern, not specific to physics.
- [ ] Use a priority queue ordered by predicted event time whenever "the next thing that happens" can be computed in closed form from current state.
- [ ] Prefer lazy invalidation (a per-entity version/count checked on dequeue) over eager removal from the priority queue, unless stale-event volume becomes a real problem.
- [ ] Remember Proposition A's `O(N²)` init / `O(N)` per-collision PQ-operation counts as the reason a heap-based (logarithmic) priority queue, not a naive one, is essential here.

## Questions / things to decide for your own vault
- Do you want to eventually build the full `CollisionSystem` with real elastic-collision physics (Exercise 6.1) as a vault project, given it was intentionally not built as a runnable example in this note?

## Practice
- Exercises: [[Chapter 6.1 - Exercises]] · Answers: [[Chapter 6.1 - Exercises - Answers]]
- Quiz: [[Chapter 6.1 - Quiz]] · Answers: [[Chapter 6.1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6.1 - First-Principles Assignments]] · Answers: [[Chapter 6.1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch6-1` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external web sources were needed beyond the book's own text for this conceptual overview section; the community-perspective points above draw on general, widely known facts about computational physics and discrete-event simulation rather than a specific citable claim.

## Footnotes
No numbered endnotes in the book's own back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- The lazy-invalidation pattern (version/count counter checked at dequeue time) is the single most broadly reusable idea in this section — it shows up again and again in systems programming far beyond physics simulation.
- Proposition A's performance analysis is the concrete proof that this isn't just an elegant idea but a genuinely necessary one: without a logarithmic-time priority queue, this simulation would not be practical at scale.

## Related
- Previous: [[Chapter 5.5 - Data Compression]]
- Next: [[Chapter 6.2 - B-Trees]]
- MOC: [[Algorithms, 4th Edition - MOC]]
