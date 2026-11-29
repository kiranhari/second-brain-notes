---
title: "Chapter 4 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 4 first-principles assignments — answers

Assignments: [[Chapter 4 - First-Principles Assignments]].

## Assignment 1: the memory-versus-accuracy tradeoff

1. **Restated claim:** Knowing exactly how many requests happened in a precise time window costs more memory the more precisely you want to know it.
2. **Assumption:** No algorithm can achieve both perfect accuracy and minimal memory simultaneously; these two goals are genuinely, structurally opposed, not just a current engineering limitation someone could eventually solve away.
3. **Ground truth:** Storing one aggregate counter per window takes a small, fixed amount of memory regardless of how many requests occur, but can't tell you precisely when, within that window, each request happened, which is exactly the information needed to avoid the edge-of-window problem; storing a full timestamp per request preserves that exact information but means memory grows linearly with request volume, with no way to compress it without discarding some of that precise timing information.
4. **Rebuilt argument:** To know something exactly, you generally have to remember more detail about it. To know something only approximately, you can get away with remembering less. Rate limiting is just one specific case of this general fact: the "something" here is request timing, and the tradeoff is the same shape as it would be for storing exact GPS coordinates (lots of data) versus just "which city" (much less data, less precise).
5. **Boundary where the tradeoff disappears:** At extremely low traffic volume (a handful of requests per minute, for example an internal admin tool used by five employees), the memory cost of even the most detailed algorithm (sliding window log, storing a timestamp per request) is trivially small, so there is no real memory cost to worry about, and the most accurate algorithm genuinely has no real downside left to weigh against its accuracy benefit; the tradeoff only becomes meaningful once request volume climbs high enough that memory cost actually starts to matter.

## Assignment 2: atomicity over locking

1. **Restated claim:** A single, uninterruptible operation that reads and updates the counter together is better than using a lock to protect a separate read-then-write sequence.
2. **Assumption:** A correct fix for the race condition needs to satisfy the rate limiter's other stated requirements (low latency) at the same time, not just solve the race condition in isolation.
3. **Ground truth:** While a lock is held, every other request trying to touch that same counter must wait, doing nothing, until the lock releases; under high concurrency (many requests per second hitting the same key), this creates a queue of waiting requests, directly adding latency exactly where the chapter's own requirements say latency cannot be added.
4. **Rebuilt argument:** A lock fixes the correctness problem by making everyone else wait in line. An atomic operation fixes the same correctness problem without making anyone wait, because the read-and-update happens as one indivisible step that can't be interrupted by another request in the middle. Since the system specifically cannot afford the "everyone waits in line" cost, the indivisible-step approach is the only fix that satisfies both the correctness requirement and the speed requirement at once.
5. **Boundary where a lock's latency cost is acceptable:** A low-traffic, internal batch job that runs once a day and briefly needs to update a shared counter (for example, a nightly reconciliation script incrementing a processed-record total) has no meaningful latency requirement at all, since nothing user-facing is waiting on it in real time; here, a simple lock is perfectly fine, since the cost this chapter is specifically worried about (added latency on a live, user-facing request path) simply does not apply.
