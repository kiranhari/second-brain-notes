---
title: "Chapter 2 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 2 - Exercises - Answers

Detailed answers to [[Chapter 2 - Exercises]]. Try each question yourself first.

## 1. 80 ms mean, 4 second p99

The mean of 80 ms tells you almost nothing about how many users are unhappy, it is pulled toward the fast majority of requests and can look fine even while a meaningful slice of users suffer badly. A p99 of 4 seconds means 1 in 100 requests takes 4 seconds or more, that is a real, repeatable, user-visible symptom: a steady trickle of users experiencing multi-second waits, probably concentrated among users whose requests happen to touch the slow path (large accounts, cold caches, a specific backend dependency), not random noise. If this service is called multiple times to build a single page (tail latency amplification), the fraction of *end users* who see at least one 4-second-plus wait could be considerably higher than 1%. "80 ms average, we're fine" is exactly the mean-vs-percentile mistake the chapter warns against.

## 2. Disk space running out: fault or failure?

By the chapter's definitions, this is a **fault** if the system as a whole keeps meeting its SLO despite it, for example if there is a replica or a failover database that takes over, or if the system degrades gracefully (rejecting new writes while still serving reads). It becomes a **failure** if the system as a whole stops providing its required service once this happens, for example if this is a single, unreplicated database and running out of disk means the application stops accepting writes entirely. The chapter's own point: fault and failure are the same underlying event, "the same thing, just at different levels," and whether a given event counts as one or the other depends entirely on what redundancy exists above it, not on the event itself.

## 3. Checkout service calling four parallel backends, each with p99 = 300 ms

Even though each backend individually is slow only 1% of the time, the checkout request depends on *all four* finishing, and only needs *one* of them to be in its slow 1% for the overall request to be slow. Roughly, the probability that none of the four backends is slow is about 0.99⁴ ≈ 0.96, so the probability at least one is slow is about 4%, meaning the checkout service's own effective p99 (or really, a request being slow at all) is closer to being 4-in-100 than 1-in-100. This is exactly the chapter's "tail latency amplification" effect: more parallel backend dependencies per request means a higher proportion of end-user requests land in a slow case, even with identical per-backend percentiles, purely because there are more chances for one call to be the unlucky one.

## 4. 200-user startup debating sharding "to be ready to scale"

Against sharding now, using the chapter's own reasoning directly. The chapter explicitly argues that for an early-stage product with few users, the overriding goal should be simplicity and flexibility, since you are still learning what your product needs to do, and that investing in scalability you do not yet need is, in the best case, wasted effort, and in the worst case, an inflexible design that makes the system *harder* to change later. Sharding specifically trades simplicity for the ability to handle far more load than 200 users could ever generate on a single modern database, that trade only pays off once the actual bottleneck (a real throughput or data-volume ceiling) shows up, which the chapter's own "understanding load" framing says you cannot meaningfully plan for before you can even measure it. The right move here is to stay on a single-node database and revisit scaling once real load data exists.

## 5. "Fat-fingered a config value, add a stricter checklist"

This is precisely the simplistic answer the chapter warns against. "Bob should have been more careful" (or its proceduralized cousin, "add a checklist so Bob can't do that again") treats the operator's action as the root cause rather than as a symptom of the sociotechnical system that made that action easy to take, by itself, with no safeguard, and likely under time pressure. A better investigation, in the chapter's own blameless-postmortem framing, asks why the system allowed a single config change to have that much blast radius in the first place: was there no staged rollout, no automated validation of the value before it took effect, no fast rollback mechanism, no second set of eyes required for this specific class of change? The chapter's own example question to ask instead: what did this incident reveal about the organization's priorities, tooling gaps, or incentives, not what the individual person should have done differently in the moment.

## 6. Your own single-server project's single points of failure

The disk, the single process, the single machine, and the single region are each an SPOF under the chapter's definition: the failure of any one of them, by itself, takes down the whole service, since nothing else can take over. Whether this is worth fixing right now depends honestly on your actual stakes and scale, the chapter is explicit that reliability can be consciously traded down for development speed on an unproven or low-stakes project, as long as that trade-off is made deliberately rather than by accident. For most personal projects, a regular off-machine backup (protecting against the worst-case: permanent data loss) is usually worth doing immediately and cheaply, while multi-region failover or process-level redundancy is very likely premature unless real users are depending on uptime right now.
