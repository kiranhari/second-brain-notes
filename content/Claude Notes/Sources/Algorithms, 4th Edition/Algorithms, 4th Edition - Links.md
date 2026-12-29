---
title: "Algorithms, 4th Edition - Links"
tags: [book-notes, links, reference]
---

# Algorithms, 4th Edition — Links

Every external link actually cited across this book's notes, grouped by section. Most sections' "community perspective" research is general, widely known background knowledge rather than drawn from a single specific source — those sections say so explicitly in their own "Sources" block rather than being listed here with an invented citation. Only sections with a genuine external link are listed below.

## 1.1 — Basic Programming Model
- [Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken (Joshua Bloch, 2006)](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) — the integer-overflow bug in the naive `mid` calculation, and why the book's `lo + (hi - lo) / 2` form matters.

## 1.2 — Data Abstraction
- [JEP 395: Records](https://openjdk.org/jeps/395) — the modern Java feature that automates much of this section's hand-written immutable-ADT pattern.

## 1.3 — Bags, Queues, and Stacks
- [java.util.ArrayDeque (Java SE documentation)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayDeque.html) — the modern standard-library recommendation over `java.util.Stack`, confirming this section's own warning about `Stack`'s wide interface.

## 1.4 — Analysis of Algorithms
- [3SUM problem — Wikipedia](https://en.wikipedia.org/wiki/3SUM) — background on the 3SUM conjecture referenced in this section's deeper commentary.
- [HotSpot Compressed Oops — OpenJDK Wiki](https://wiki.openjdk.org/display/HotSpot/CompressedOops) — background on modern JVM memory layout referenced in this section's community perspective.

## 3.4 — Hash Tables
- [Efficient Denial of Service Attacks on Web Application Platforms (2011, Alexander Klink & Julian Wälde)](https://events.ccc.de/congress/2011/Fahrplan/attachments/2007_28C3_Effective_DoS_on_web_application_platforms.pdf) — the real-world hash-flooding vulnerability stemming from predictable hash functions.

## 3.5 — Applications (Symbol Tables)
- [Java Collections Framework — Java 8 changes (Oracle)](https://docs.oracle.com/javase/8/docs/technotes/guides/collections/changes8.html) — HashMap treeification, the shipped answer to Section 3.4's hash-flooding DoS concern.
- [Introduction to Information Retrieval (Manning, Raghavan & Schütze)](https://nlp.stanford.edu/IR-book/) — the classic reference on production inverted-index systems (TF-IDF, BM25, positional indexing).

## 4.1 — Undirected Graphs
- [ArrayDeque (Java SE 17 documentation)](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/ArrayDeque.html) — noting ArrayDeque is likely faster than LinkedList as a queue/stack.
- [Three and a half degrees of separation (Facebook Research, 2016)](https://research.facebook.com/blog/2016/2/three-and-a-half-degrees-of-separation/) — modern large-scale successor to the "degrees of separation" phenomenon this section's Kevin Bacon example illustrates.

## 4.2 — Directed Graphs
- [Tarjan's strongly connected components algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Tarjan%27s_strongly_connected_components_algorithm) — the single-pass alternative to Kosaraju's algorithm, widely taught alongside it.

## 4.3 — Minimum Spanning Trees
- [Borůvka's algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Bor%C5%AFvka%27s_algorithm) — the 1926 approach the book mentions only historically, now the basis for most parallel MST implementations.

## 4.4 — Shortest Paths
- [A* search algorithm (Wikipedia)](https://en.wikipedia.org/wiki/A*_search_algorithm) — the most widely used practical extension of Dijkstra's algorithm, not covered in this book but directly built on its machinery.

## Sections with no specific external citation
Sections 1.5, 2.1–2.5, 3.1–3.3, 5.1–5.5, and 6.1–6.6 draw their "community perspective" content from general, widely known background knowledge (e.g., modern SAT-solver performance, LSM-tree tradeoffs, the 2022 near-linear-time maxflow result) rather than a specific individual source — consistent with what each of those sections' own "Sources" block says. No links are listed here for them to avoid fabricating citations that weren't actually used.
