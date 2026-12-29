---
title: "Chapter 6.1 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 6.1 — Quiz — Answers
Questions: [[Chapter 6.1 - Quiz]]

## Medium
**M1. B.** The book states the cost is `O(N²/dt)` for 1 second of simulation, and explicitly frames the dilemma: too-small `dt` wastes computation re-checking nothing happening, too-large `dt` risks missing fast collisions between checks. (A) is false — the model handles elastic collisions fine, just inefficiently at scale. (C) inverts the actual tradeoff (the PQ is what makes event-driven simulation *fast*). (D) is unrelated to the N-dependence described.

**M2. B.** Events are ordered in the priority queue strictly by their predicted `time` field, via `compareTo()`. (A), (C), (D) are not part of the ordering at all — mass and particle count matter only for the physics calculations, not for PQ ordering.

**M3. C.** The three `timeToHit*()` methods are documented to return `Double.POSITIVE_INFINITY` for the common case of no collision course, so that the event is simply never scheduled (a return value an initializer like `Math.min` can safely ignore). (A)/(B) would be misleading results that don't match the API; (D) is not how this case is handled.

## Hard
**H1. B.** The book explicitly concedes this is "not the finest object-oriented programming" but notes the nullness convention "enables straightforward client code" — it's a deliberate compactness tradeoff, not a Java language limitation (A, C, D are all invented technical claims not in the source).

**H2. C.** `isValid()` compares the `countA`/`countB` values stored at the Event's creation time against the particles' *current* `count()` — if either has changed (meaning the particle was involved in some other collision since), the event is stale. (A) is already guaranteed by PQ ordering, not what `isValid()` checks. (B)/(D) describe plausible-sounding but incorrect mechanisms not in the actual code.

**H3. C.** Proposition A states "at most N² priority queue operations for initialization" — every particle must be checked against every other particle (and the walls) once at the start. (A)/(B) understate this; (D) misunderstands that a priority queue has no special "bulk insert" shortcut described in this model.

## Very Hard
**V1. B.** Proposition A's bound is `O(N²)` PQ ops at init and `O(N)` per collision, which the book multiplies by the heap's guaranteed `O(log N)` per-operation cost to get linearithmic total cost per collision. A naive unsorted-array PQ would make `delMin()` (finding the minimum) cost `O(M)` where `M` is the queue size, turning each of those `N` per-collision operations into an `O(N)`-or-worse cost each — quadratic or worse overall per collision, which is exactly the "excessive computation" problem the event-driven approach was supposed to avoid in the first place. This demonstrates the book's broader point from Chapter 2.4: it's specifically the logarithmic-time heap implementation, not merely "having a priority queue" as an abstract idea, that makes this simulation practical at the particle counts scientists actually want to simulate. (A), (C), (D) all misstate how PQ implementation choice affects this specific algorithm.

**V2. B.** The entire event-driven approach depends on being able to predict, in exact closed form, when the next interesting event will occur, given the current state — true for straight-line motion under the hard-disc model's assumptions (no forces except instantaneous collisions). Under continuous gravity, every particle's trajectory is curved and constantly changing due to the pull of every other particle, so there is no simple formula for "when will particle A come close enough to particle B to matter" — you'd generally need numerical integration (stepping forward in small time increments, i.e., essentially falling back to something like the time-driven approach, albeit with adaptive step sizes in modern N-body codes) rather than analytic event prediction. (A), (C), (D) are all incorrect or irrelevant claims.
