---
title: "Chapter 13 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 13 quiz — answers

Quiz: [[Chapter 13 - Quiz]].

## Medium

1. **B.** A trie is the book's standard fix for efficiently fetching top-k prefix matches. (A) is explicitly called the wrong tool at scale. (C) and (D) are not the data structure used.

2. **B.** Capping prefix length collapses the find-prefix step from O(p) to O(1) since p is now bounded. (A) and (C) are false; (D) is unrelated to this specific optimization.

3. **B.** The book explicitly frames this as trading memory for speed, worth it given how much response latency matters. (A) is false, it uses more memory. (C) and (D) misstate the actual tradeoff.

4. **B.** The book's own working assumption is a weekly rebuild. (A), (C), and (D) do not match the stated cadence.

5. **B.** A key-value store, explicitly pointing back to Chapter 6, is one of the two named options (the other being a document store like MongoDB). (A), (C), and (D) are not proposed.

## Hard

6. **B.** Updating a node correctly requires cascading the change up through every ancestor, since ancestors cache descendants' top queries; this makes direct updates slow, especially at scale. (A) is false, the book describes this exact operation, just discourages it generally. (C) and (D) misstate the book's position.

7. **B.** Real language has highly uneven letter frequency, so equal alphabet ranges do not produce equal data or traffic. (A), (C), and (D) are fabricated or irrelevant.

8. **B.** The filter layer blocks unwanted suggestions immediately at the cache level, while the underlying data is cleaned up asynchronously for the next rebuild. (A), (C), and (D) are not its stated role.

9. **A.** Since suggestions often barely change over short windows, browser caching avoids redundant round trips for the same prefix. (B), (C), and (D) are false or irrelevant.

10. **B.** Data sampling means logging only a fraction (1 in N) of search requests, controlling processing and storage cost at scale. (A), (C), and (D) misstate the concept.

## Very Hard

11. **B.** Because ancestors cache their descendants' top-k lists, correctly reflecting a change at the "se" node requires propagating the update up through every ancestor to the root, not just the one node where the raw frequency changed.

12. **B.** The book states the aggregation cadence differs (real-time for Twitter-like relevance, much less frequent, weekly in the working example, for more stable query patterns), while the underlying pipeline shape (logs, aggregation, scheduled rebuild) stays the same regardless of use case.

13. **B.** True real-time data arrives continuously as a stream, which the book says requires a fundamentally different class of tooling (naming Kafka, Spark Streaming, and similar systems), not simply running the same batch rebuild pipeline on a shorter schedule.

14. **B.** This is explicitly an inherent property of the architecture's own tradeoff (batch rebuilds for query-time simplicity, at the cost of real-time freshness), not a defect in the trie data structure or either specific optimization.

15. **B.** "A time you control" refers to the scheduled rebuild window, something the system itself decides when to run, in contrast to query time, which is driven by unpredictable, real-time user keystrokes the system cannot schedule around.
