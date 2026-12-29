---
title: "Lecture 1 - First-Principles Assignments - Answers"
tags: [practice, first-principles, answers, mit-6824, lecture1]
---

# Lecture 1 — First-Principles Assignments — Answers

Model answers. See assignments in [[Lecture 1 - First-Principles Assignments]]. Each includes a note on which assumptions/boundaries the note's own first-principles breakdown surfaced, so you can check your independent derivation against it.

## Assignment 1 — Scalable speedup
1. **Plain restatement**: buying twice as much computing hardware should let you finish the same amount of work in half the time, or do twice as much work in the same time.
2. **Assumption**: that the work can be split into pieces that don't need to constantly coordinate with each other. If false — if every unit of work depends on results from every other unit — adding machines wouldn't help at all, because the machines would spend all their time waiting on each other rather than computing independently.
3. **Ground truths**: (a) the workload must be divisible into genuinely independent sub-problems; (b) whatever component must still coordinate all the pieces (a shared database, a single queue, a network switch) must itself be able to handle N times the load without becoming the new limiting factor; (c) the overhead of splitting/coordinating work must not grow faster than the work itself as you add machines.
4. **Rebuilt plainly**: more machines help exactly to the degree that the pieces of work are independent of each other. The instant some single thing has to be touched by every piece of work — a database, a lock, a network link — that single thing's capacity becomes the true ceiling on how much more throughput you can buy, no matter how many additional machines you add past that point.
5. **Boundary**: a system where every single request must update one shared counter (e.g., a strictly-ordered sequence number used by every transaction) won't scale by adding machines — every machine still has to serialize through that one counter, so the bottleneck moves to whatever protects that counter, not away from it.

*Matches the note's own breakdown*: the note names exactly this — "any claim of 'N× computers → N× performance' should immediately prompt the question 'what's the shared resource that isn't being multiplied by N?'" — using the lecture's web-server/database example as the concrete instance of ground truth (b).

## Assignment 2 — Strong consistency's cost
1. **Plain restatement**: whenever you ask a distributed store for a value, it should always give you back the very latest value anyone wrote, no matter which copy of the data answers you.
2. **Assumption**: that checking or confirming this "latest value" guarantee doesn't cost meaningful time. If false — if confirming requires contacting a far-away copy — every read or write pays that round-trip cost, which may be unacceptable for a latency-sensitive application.
3. **Ground truths**: information cannot travel faster than light/realistic network propagation speed; if two copies of data are physically far apart, any guarantee that depends on "checking with the other copy" inherits that physical travel time as a hard floor on how fast it can possibly respond.
4. **Rebuilt plainly**: insisting that a read always reflects the latest write, while also wanting your copies spread far apart for safety, means you've chosen to pay a speed-of-light-bounded delay on operations that need the guarantee — this isn't a bug to be optimized away, it's the physical price of combining those two goals (far-apart replicas + always-latest answers) at the same time.
5. **Boundary**: a "like" counter on a social media post, or a page-view counter, is a realistic case where briefly stale reads are completely harmless — forcing strong consistency (and its latency cost) on such counters wastes performance for no real benefit to the user.

*Matches the note's own breakdown*: the note explicitly derives that the real design question is "which operations can tolerate staleness, and which genuinely cannot" — using money/bank double-spend checks as the "cannot tolerate" example and a likes counter as the "can tolerate" example, which lines up with this assignment's boundary case.

## Assignment 3 — Fault tolerance via replication
1. **Plain restatement**: keeping two copies of your data means if one copy is lost or breaks, you still have the other.
2. **Assumption**: that the two copies fail independently of each other — i.e., whatever breaks one copy doesn't also break the other at the same time. If false, both copies can be destroyed by the same single event, and you never actually had the protection you thought you had.
3. **Ground truths**: failure independence requires physical/logical separation of whatever could take down a replica — separate power supplies, separate network paths, separate physical locations for the more extreme failure modes (fire, earthquake, regional outage).
4. **Rebuilt plainly**: "two copies" only protects you against failures that can only hit one copy at a time. If both copies share a single point of failure (same rack, same power cable, same data center), you've built the appearance of redundancy without the substance of it — the system is exactly as fragile as a single machine, just with twice the hardware cost.
5. **Boundary**: placing both replicas in the same rack (exactly the lecture's own example) is the realistic deployment choice that silently undermines this claim — someone tripping over the shared power cable takes out both "independent" copies simultaneously.

*Matches the note's own breakdown*: this is directly the lecture's own earthquake/power-cable example, which the note's first-principles section uses to derive that geographic separation is necessary for genuine failure independence — and that this same separation is precisely what then forces the latency cost discussed in Assignment 2.

## Assignment 4 — MapReduce's parallelism guarantee
1. **Plain restatement**: you can run your Map function as many times, on as many machines, in whatever order, and still always get the same correct final answer.
2. **Assumption**: that the Map function doesn't depend on or affect anything outside of the specific (key, value) pair it was given — no shared state read or written, no external side effects.
3. **Ground truth**: for this safety guarantee to hold, Map must be a pure function — its output depends only on its own input arguments, and calling it (or re-calling it, e.g., after a crash and retry) has no effect on anything other than the (key, value) pairs it emits.
4. **Rebuilt plainly**: the freedom to run Map anywhere, anytime, repeatedly, and in any order is only safe because Map is forbidden from caring about or changing anything other than the data it was directly handed. The moment Map reads or writes some shared piece of state (a global counter, a file it isn't supposed to touch, a network call with side effects), running it twice (e.g., because the framework retried a failed worker) or in a different order than expected can silently produce a different, wrong answer — the parallelism guarantee was never really about the *framework* being safe, it was about the *function* being restricted enough that any execution order is equivalent.
5. **Boundary**: a Map function that increments a shared global counter as a side effect (e.g., to track "total words processed so far") would violate this — if the framework retries that Map invocation after a worker crash (a routine, expected event in a system with constant partial failures, per the lecture's own fault-tolerance discussion), the counter gets incremented twice for the same logical input, corrupting a value that has nothing to do with the job's actual (key, value) output.

*Matches the note's own breakdown*: this is exactly quiz question V3's scenario, and the note's own text states this requirement directly — "every Map invocation must be a pure function of its own arguments only... this is what lets the framework run and re-run Map calls anywhere, in any order, concurrently."
