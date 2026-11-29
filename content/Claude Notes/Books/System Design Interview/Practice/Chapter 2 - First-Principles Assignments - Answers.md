---
title: "Chapter 2 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 2 first-principles assignments — answers

Assignments: [[Chapter 2 - First-Principles Assignments]].

## Assignment 1: precision is not the goal

1. **Restated claim:** A rough, fast guess serves this exercise's real purpose better than a slow, exact calculation.
2. **Assumption:** The decision the estimate is feeding into has wide enough tolerance that being off by a small factor would not change what you actually build.
3. **Ground truths needed:** Design decisions in system design tend to be binary or discrete choices (one server versus a cluster, a single database versus sharding) rather than continuously tunable, and these discrete thresholds sit far apart from each other (a factor of 10 or more), so small arithmetic imprecision almost never crosses a threshold that would change the decision.
4. **Rebuilt argument:** If the choices available to you are spaced far apart (do I need one database or a sharded cluster of a hundred), then getting the answer roughly right, within a factor of 2 or 3, almost always points you to the same choice as getting it exactly right would. Spending extra time chasing exactness beyond that point buys you nothing, since it cannot change which choice you make.
5. **Boundary where imprecision is unacceptable:** Billing and financial calculations within a system (for example, computing a customer's actual invoice amount) absolutely need precision, since being off by even a small percentage directly costs money or creates legal exposure; this is a fundamentally different kind of calculation than capacity estimation, because its "decision" is the literal number itself, not a discrete design choice that tolerates a wide range of inputs.

## Assignment 2: why nines are nonlinear

1. **Restated claim:** Going from 99% to 99.9% availability is not the same size of engineering effort as going from 99.9% to 99.99%, even though both look like "add one more 9."
2. **Assumption:** The downtime values form a sequence where each step is a roughly 10x reduction, not a fixed, equal-sized reduction.
3. **Ground truth:** Each additional nine represents roughly a 10x reduction in allowed downtime (99% to 99.9% cuts annual downtime from about 3.65 days to about 8.76 hours, itself roughly a 10x cut), and a 10x reduction in failure rate typically requires a fundamentally different class of engineering solution (more redundancy, faster automated failover, more sophisticated monitoring) rather than simply doing the previous approach a little better.
4. **Rebuilt argument:** Think of it like running speed: going from a 10-minute mile to a 9-minute mile just takes more training. Going from a 10-minute mile to a 4-minute mile requires completely different training, equipment, maybe genetics, an entirely different order of effort, even though "6 minutes faster" sounds like one number either way. Nines work the same way: each one is a 10x jump in difficulty, not an equal-sized step.
5. **Boundary where more nines stop being worth it:** Once the cost of achieving the next nine (in engineering time, infrastructure redundancy, operational complexity) exceeds the actual business cost of the downtime it would prevent, pushing further is not worth it. This threshold is specific to each business: a payment processor might need five nines because even a few minutes of downtime costs enormous sums and trust; an internal admin tool might be perfectly fine at three nines, since nobody is meaningfully harmed by a rare outage.
