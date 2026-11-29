---
title: "Chapter 11 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 11 first-principles assignments — answers

Assignments: [[Chapter 11 - First-Principles Assignments]].

## Assignment 1: fanout on write speeds up reads

1. **Restated claim:** Doing the work of assembling a feed ahead of time means that reading it later requires no assembly work at all, just a lookup.
2. **Assumption:** The feed entry you pre-computed actually gets read at least once by the recipient before it becomes irrelevant (buried by newer content, or the recipient never checks).
3. **Ground truths needed:** Writes (one post) are far less frequent than reads (many feed loads) for a typical account; storage is cheap enough that keeping a pre-computed copy per recipient is affordable; the pre-computed copy stays valid long enough to be read before it is replaced by anything.
4. **Rebuilt argument:** If something gets looked at far more often than it gets created, it is cheaper overall to do the creation work once and let every future look-up be instant, rather than redoing the work from scratch every single time someone looks. This is true regardless of whether "it" is a feed entry, a cached web page, or a pre-baked pie.
5. **Boundary:** For an account whose followers rarely, if ever, actually open their feed before it refreshes with newer content (true for an enormous, mostly-inactive follower base), pre-computing a feed entry for every one of those followers is pure waste: the entry gets created but essentially never read, so the "read many times" assumption behind the whole optimization fails.

## Assignment 2: storage balance is not load balance, for fanout

1. **Restated claim:** If fanout work is spread evenly across worker servers, the system is in good shape.
2. **Hidden assumption:** Every account triggers roughly the same amount of fanout work per post, so spreading "accounts" or "posts" evenly across workers also spreads "total work" evenly.
3. **Ground truth that breaks it:** Follower counts in any real social network follow a highly skewed distribution; a small number of accounts have orders of magnitude more followers than the typical account.
4. **Rebuilt argument:** Evenly distributing the number of tasks (posts to fan out) across workers is not the same as evenly distributing the actual cost of those tasks, since one single task (a celebrity's post) can require orders of magnitude more downstream writes than another (a typical user's post). Balancing by count, while ignoring cost-per-item, reproduces exactly the storage-balance-versus-load-balance gap Chapter 1 already named for sharding, just applied to fanout work instead of stored rows.
5. **Boundary where the naive approach would be fine:** A closed, internal company directory app where every employee follows roughly the same small number of colleagues, and nobody has a dramatically larger following than anyone else; in that setting, follower-count distribution really is close to uniform, so evenly distributing fanout tasks by count would also evenly distribute the real workload.

## Assignment 3: ID-only caching versus full-object caching

1. **Restated claim:** Store a pointer to the data in the feed cache, not a copy of the data itself.
2. **Assumption:** Fetching the full object at read time (hydration) is cheap and fast enough that doing it on every read does not meaningfully hurt feed-load latency.
3. **Ground truth:** Posts and user profiles are mutable after creation (text edits, profile photo changes, deleted posts), and users expect to see the current version, not whatever version existed at the moment it was fanned out.
4. **Rebuilt argument:** If the thing being referenced can change after the reference was created, storing a copy means you now have many independent copies that can all silently drift out of sync with reality, each needing its own update whenever the original changes. Storing a reference instead means there is exactly one place the real data lives, and every reader simply looks there fresh, so there is nothing that can go stale in the first place.
5. **Boundary where caching the full object directly makes more sense:** Content that is immutable once created and small enough that duplicating it is cheap, for example a timestamp or a fixed numeric ID that will never itself change after being recorded, is a case where the "it might change" risk this chapter worries about simply does not apply, so a direct copy carries no staleness risk and saves a hydration step.
