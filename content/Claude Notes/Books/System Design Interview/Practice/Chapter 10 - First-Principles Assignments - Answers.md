---
title: "Chapter 10 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 10 first-principles assignments — answers

Assignments: [[Chapter 10 - First-Principles Assignments]].

## Assignment 1: per-channel queues isolate failure

1. **Restated claim:** Giving each kind of message its own waiting line means a jam in one line never slows down the others.
2. **Assumption:** No other part of the system downstream or upstream of the queues (workers, database connections, the notification server itself) is shared across channels in a way that could still create a bottleneck even with separate queues.
3. **Ground truth:** If two processes genuinely share nothing (no common queue, no common worker pool, no common connection limit), then one process's slowdown or failure has no mechanism by which it can propagate to the other; shared state, and only shared state, is what allows a failure to spread between otherwise-independent things.
4. **Rebuilt argument:** A failure can only spread through something two things have in common. Remove everything in common between handling push notifications and handling email, and a push-notification failure simply has nowhere to travel to reach the email path; it stops at the boundary of what they no longer share.
5. **Boundary:** The notification servers themselves, and the cache and database they query for metadata, are still shared across all four channels in this chapter's design (only the queues and workers downstream are per-channel). If the shared database itself becomes slow or unavailable, every channel is affected simultaneously, despite having fully separate queues, since the failure is happening at a layer the queues sit downstream of, not within.

## Assignment 2: exactly-once delivery is unachievable

1. **Restated claim:** You cannot build a guarantee that a message gets delivered to someone exactly one time, no more and no less, across a system made of separate machines talking over a network.
2. **Assumption:** A worker can crash, or a network call can time out, at literally any point in its execution, including the specific moment right after a third-party has accepted a message but right before the worker can record that it succeeded.
3. **Ground truth:** In any system made of independent machines communicating over an unreliable network, there is no way to make "send the message" and "record that it was sent" happen as a single, indivisible action unless both operations exist inside one atomic transaction, and a transaction spanning your own system and a third-party provider you do not control is not something you can build.
4. **Rebuilt argument:** Two separate things have to both happen for exactly-once to hold: the action itself, and a durable record that it happened. If a failure can occur between those two steps, and it always can in a real distributed system, then you can end up with the action having happened with no record (so you retry and risk a duplicate) or a record with no action (so you believe it succeeded when it did not). There is no way to glue those two steps together perfectly across a real network boundary.
5. **Boundary:** A system entirely confined to a single machine, with a single process, using a single local database with ACID transactions wrapping both "perform the action" and "record it happened" in one atomic commit, genuinely can guarantee exactly-once, because there is no network boundary and no second independent party involved; the moment a second machine or an external, independently-operated service enters the picture (as a notification system's third-party providers always do), this guarantee becomes unachievable again.

## Assignment 3: check settings before sending, not after

1. **Restated claim:** Find out whether someone wants this message before you do any work to prepare and send it, not after.
2. **Assumption:** Meaningful resources (queue capacity, worker time, a network call to a paid third-party provider) are actually consumed between the point where settings could be checked and the point where the notification is truly sent.
3. **Ground truth:** Work that gets thrown away is pure waste; checking a cheap condition (a settings lookup) before paying for an expensive one (publishing to a queue, running a worker, calling a paid external API) avoids paying for work whose outcome you could have known in advance.
4. **Rebuilt argument:** If you already know, before doing any real work, that the answer is "this person does not want this," doing the real work anyway and discarding the result afterward is strictly worse than not doing it at all; the only reason to delay the check is if checking later were somehow cheaper or easier, which it is not here, since the opt-in setting is already available at the very first step.
5. **Boundary:** If checking settings had a real cost comparable to, or inseparable from, the act of sending itself (for example, if the only way to know a user's preference were to attempt delivery and read their response), then the order would not matter, since you could not know the answer any earlier anyway; this chapter's design does not have that property, since settings are stored data, cheaply queryable up front, which is exactly why checking early is strictly better here.
