---
title: "Chapter 2 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, first-principles, assignments, answers, ddia]
status: done
---

# Chapter 2 - First-Principles Assignments - Answers

Model answers to [[Chapter 2 - First-Principles Assignments]]. Try each assignment yourself first.

## Assignment 1 - "Percentiles are a better metric than the average"

1. **Restated plainly**: a single summary number for "how fast is our service" hides the question of how many people had a bad experience, and a sorted-position number answers that question directly.
2. **One assumption**: this assumes user-perceived reliability comes from individual requests, not from a population-wide blended average, each user only ever experiences their own requests, never the summary statistic.
3. **Ground truth**: an average is a lossy compression of a whole distribution into one number by construction, it necessarily throws away information about shape and outliers, information a percentile is specifically designed to keep.
4. **Rebuilt in plain words**: if you line up every response time from fastest to slowest and point at the one 95 steps in, you know exactly how bad the worst 5% were. If you instead just add every number up and divide, you get a blended number that one very slow response can drag upward, or that many ordinary responses can hide a handful of bad ones underneath.
5. **Situation where the mean is actually more useful**: when estimating total resource/cost needs, for example total CPU-seconds consumed, or total throughput capacity planning, the mean is the right tool, since cost scales with the sum of all response times, not with any one percentile (this is the chapter's own stated use for the mean).

## Assignment 2 - "Blaming human error is counterproductive"

1. **Restated plainly**: punishing the person who triggered an incident does not fix whatever let that single action cause so much damage, so the same kind of incident keeps happening with different people.
2. **One assumption**: this assumes the "error" was an honest operational mistake under normal system pressure, not a deliberate, informed bad act.
3. **Ground truth**: a system's design (not any one person) determines whether a given human action is survivable or catastrophic, two systems can have an identical human mistake happen, and only the one with worse safeguards turns it into an outage.
4. **Rebuilt in plain words**: if a single typo can take down a service, the problem is that nothing caught or limited the blast radius of a typo, not that someone typed it. Fire the person, hire someone else, the exact same typo will eventually happen again and cause the exact same outage, because nothing about the system changed.
5. **Boundary case**: the chapter itself carves out security incidents as a different category, where prevention, not tolerance, is the only sound strategy, because once an attacker has exfiltrated sensitive data, there is no "cure" after the fact the way there is for an operational mistake, so the blameless-postmortem logic (built for honest mistakes within a flawed system) weakens once the "error" is a deliberate attack rather than good-faith work gone wrong.

## Assignment 3 - "For a small, early-stage product, worrying about scalability is usually a mistake"

1. **Restated plainly**: spending engineering effort on handling load you don't have yet usually costs you more, in wasted work and reduced flexibility, than it would cost to simply deal with scale once it actually arrives.
2. **One assumption**: this assumes the product's real requirements are still being discovered, and a system built for speculative future scale is harder to change than a simple one, which the chapter states directly.
3. **Ground truth**: any architecture decision made before you know your actual access patterns is, at best, a guess, and guessed-at scaling infrastructure (sharding, caching layers, queues) adds real complexity cost today in exchange for a benefit (handling load) that may never materialize in the specific shape you guessed.
4. **Rebuilt in plain words**: building a ten-lane highway to a town of 200 people doesn't help those 200 people get around faster, it just costs more up front and makes it harder to redesign the road layout later once you actually learn where people want to drive.
5. **Situation where early scalability investment is actually justified**: when there is a known, near-certain, large, specific load event already on the calendar, for example a product launch backed by a confirmed major marketing push or a migration of an already-large existing user base, in that case the load is not speculative, it is a known, bounded, near-term number, which is exactly the kind of concrete, named reason the chapter's own "Understanding Load" section says justifies scaling work, rather than guessing at hypothetical future growth.
