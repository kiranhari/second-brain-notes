---
title: "Chapter 5 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, first-principles, assignments, answers, ddia]
status: done
---

# Chapter 5 - First-Principles Assignments - Answers

Model answers to [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - First-Principles Assignments]]. Try each assignment yourself first.

## Assignment 1 - "Forward compatibility is harder to achieve than backward compatibility"

1. **Restated plainly**: it's easier to write code today that correctly handles data from the past than it is to write code today that correctly handles data from a future you haven't seen yet.
2. **One assumption**: this assumes the data format actually changes meaningfully over time, if the format genuinely never changes, neither direction is hard, there's nothing to be compatible across.
3. **Ground truth**: the author of today's code has already observed every past version of the format (it already exists and is known), but has no way to observe a future version that doesn't exist yet, so today's code can only follow a general defensive rule ("ignore what you don't recognize"), never a specific rule tailored to a not-yet-invented format.
4. **Rebuilt in plain words**: a historian writing about the past can read every surviving document and describe exactly what happened. A historian trying to write instructions for how future readers should interpret documents they haven't written yet can only offer vague, general advice ("skip anything confusing"), because the specifics of what's coming are fundamentally unknowable in advance.
5. **Situation where backward compatibility would be the harder direction**: if an organization suddenly discovers a huge number of very old, undocumented, inconsistent data formats it must now support reading (for example, after an acquisition merges in a legacy system with years of accumulated, poorly-documented historical data), writing new code that correctly interprets *all* of that varied past data can become a genuinely harder engineering problem than simply designing new data to degrade gracefully for old readers going forward.

## Assignment 2 - "RPC's attempt to make network calls look like local calls is fundamentally flawed"

1. **Restated plainly**: trying to make a network call feel exactly like calling an ordinary function in your own code hides real differences that actually matter, instead of helping.
2. **One assumption**: this assumes the programmer actually needs to reason correctly about failure modes and timing, if the call's outcome genuinely never mattered (fire-and-forget, no one checks results, timing is irrelevant), hiding the distinction would cost nothing.
3. **Ground truth**: a local call's only real outcomes are succeed, throw, or (rarely) never return because the whole process is dead; a network call adds a distinct fourth outcome (an unanswered timeout, where the caller genuinely cannot tell if the action happened), plus wildly variable latency that a local call simply doesn't have, these are not stylistic differences, they are different possible states a correct caller must actually plan for.
4. **Rebuilt in plain words**: calling a coworker sitting next to you and asking them to hand you a file is reliable and near-instant, you'll know immediately if they couldn't find it. Mailing the same request to a stranger in another country might get a reply in a day, a week, or never, and if you never hear back, you genuinely don't know whether they ever received your letter at all, pretending the mailed request is "basically the same" as asking the person next to you leads you to plan badly for the ways it can go wrong.
5. **Situation where disguising a remote call causes less harm than usual**: a remote call to a service on the exact same physical machine or the same rack, with near-zero network distance and a well-understood, stable failure mode (e.g., a local sidecar process), narrows the gap between "local" and "remote" enough that the usual risks (wild latency variance, routine network partition) are much less likely to bite in practice, though the fundamental unknown-outcome-on-timeout risk never fully disappears, even then.

## Assignment 3 - "Data outlives code"

1. **Restated plainly**: an application's code gets fully replaced within minutes of each deploy, but the data already sitting in its database does not automatically get rewritten just because the code changed, so old and new data shapes coexist for a long time, often indefinitely.
2. **One assumption**: this assumes the database in question is not trivially small or short-lived, a database wiped and rebuilt from scratch on every deploy would not exhibit this property at all.
3. **Ground truth**: deploying new code is a cheap, fast, all-or-nothing replacement operation (swap the running binary), but rewriting every existing row in a large dataset into a new format is comparatively expensive, proportional to data volume, not a fixed, small cost the way a code deploy is, so organizations rationally defer or avoid full rewrites rather than eating that cost immediately on every schema change.
4. **Rebuilt in plain words**: you can repaint your entire house in a weekend, but you cannot instantly replace every item of furniture you've accumulated inside it over decades just because you repainted, the old furniture (the data) keeps existing in its old form long after the walls (the code) have been updated, and you only replace individual pieces of furniture gradually, as it becomes worth the effort.
5. **Situation where this principle would NOT hold**: an ephemeral, fully-recomputed system, for instance, a cache that is always rebuilt from scratch from an authoritative upstream source on every restart, or a system using true event sourcing where the materialized views are always disposable and fully regenerable from the event log, effectively has no "old data" that outlives its code in the way a conventional mutable database does, since the derived state is always freshly computed from current logic rather than persisting indefinitely in a stale historical shape.
