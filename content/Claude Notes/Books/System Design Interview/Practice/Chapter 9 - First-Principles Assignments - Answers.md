---
title: "Chapter 9 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 9 first-principles assignments — answers

Assignments: [[Chapter 9 - First-Principles Assignments]].

## Assignment 1: the URL Frontier's two-queue split

1. **Restated claim:** Deciding what order to do things in, and making sure you never overwhelm any one target, are two different problems that need two different fixes.
2. **Assumption:** A single combined mechanism would have to make tradeoffs that sacrifice one concern to serve the other; specifically, that ranking everything by importance alone, with no awareness of hostname, would let several important URLs from the same host queue up back-to-back.
3. **Ground truth:** Ordering a list (priority) and rate-limiting access to a specific shared resource (politeness, where the resource is a given host's server capacity) are mathematically independent operations; sorting a collection of items by one property (importance) tells you nothing about how those items are distributed across another, unrelated property (which host they belong to).
4. **Rebuilt argument:** If you only sort by importance, several important items can still happen to share the same destination, and a system draining that sorted list in order can still send a burst of requests to that one destination. To prevent that specific outcome you need a second, independent rule that looks at destination, not importance, which is exactly a second mechanism layered on top of the first; one list, sorted one way, cannot enforce two unrelated constraints simultaneously.
5. **Boundary:** A toy crawler scoped to a single website, crawling only pages from one host (for example, scraping one specific blog), never needs the back-queue split at all, since there is only ever one host to be polite to; a combined mechanism works fine because the politeness dimension is trivial (there is nothing to distribute requests across).

## Assignment 2: hashing solves deduplication at scale

1. **Restated claim:** The fastest practical way to tell if two huge documents are the same is to compare short fingerprints of them, not the documents themselves.
2. **Assumption:** The specific hash function used produces different outputs for different inputs with overwhelmingly high probability (a well-designed hash function with a sufficiently large output space), so a matching hash is a trustworthy signal that the underlying content actually matches.
3. **Ground truth:** A hash function's output is a fixed, small size (for example a few dozen bytes) regardless of how large the input document is, while two full documents might each be megabytes; comparing fixed-size values is therefore a constant-time (or near-constant) operation, while comparing full documents scales with document length, and doing this across billions of document pairs makes the difference between feasible and utterly infeasible.
4. **Rebuilt argument:** Checking whether two long things are identical, letter for letter, gets more expensive the longer those things are. But checking whether two short fingerprints of those things match stays cheap no matter how long the originals were, as long as the fingerprinting process reliably produces different fingerprints for different originals. Trade a tiny, accepted risk of a fingerprint collision for a massive, guaranteed speedup, exactly the deal the chapter makes.
5. **Boundary:** Two documents that are nearly, but not exactly, identical (for example, the same article with one word changed, or with a different ad banner embedded) can produce completely different hash values despite being substantively "the same content" to a human; pure hash comparison would miss this near-duplicate case entirely, since even a single-byte difference typically changes a hash function's output completely. Catching near-duplicates, as opposed to byte-for-byte duplicates, needs a different technique (such as similarity hashing, not covered in this chapter).

## Assignment 3: extensibility through pluggable modules

1. **Restated claim:** Adding support for a new kind of content should mean plugging in a new piece, not rebuilding the whole machine.
2. **Assumption:** The core pipeline's existing stages (the URL Frontier, the downloader, the politeness and priority logic, the robustness techniques) are genuinely content-type-agnostic already, meaning none of them secretly assume "this is always HTML."
3. **Ground truth:** In well-designed systems, the parts of a system that are likely to vary (what kind of content you are fetching and parsing) should be isolated from the parts that are stable across every variation (how you schedule, rate-limit, and distribute the fetching itself); this is the general software-design principle of separating what changes from what stays the same.
4. **Rebuilt argument:** If scheduling, politeness, and distribution logic never actually cared whether the thing being fetched was an HTML page or a PNG image, then adding image support is purely a matter of adding a new fetch-and-process step, without touching any of that shared, content-agnostic machinery; the machinery was already generic enough to not need touching.
5. **Boundary:** A genuinely new requirement that violates the core pipeline's underlying assumptions, for example needing to crawl content that requires maintaining a persistent, stateful session across multiple requests (like content behind a multi-step login flow), would not fit as a simple pluggable module, because the existing design assumes each fetch is an independent, stateless request; supporting stateful sessions would require redesigning how the downloader and URL Frontier track and reuse connection state, a change to the core pipeline itself, not an addition alongside it.
