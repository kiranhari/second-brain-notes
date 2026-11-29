---
title: "Chapter 13 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 13 exercises — answers

Questions: [[Chapter 13 - Exercises]].

## 1. Typing "ca" with the optimized trie

The query service receives the request, hits the load balancer, which routes to an API server. The API server checks the Trie Cache for the node corresponding to the prefix "ca." Finding the prefix node itself is O(1), since prefix length is capped at a small constant (50 in the book's example), so walking down to "c" then "ca" is effectively instant regardless of how long a pathological query might otherwise be. Once at the "ca" node, the server does not traverse any subtree or sort anything; it simply reads the top-5 list already cached directly at that node (for example, pre-computed entries like "car," "cat," "california," and so on, each with its stored frequency). That cached list is returned directly to the client as the 5 suggestions, with no subtree walk and no sort happening at request time at all.

## 2. Why O(p) + O(c) + O(c log c), and the worst case

Finding the prefix node costs O(p) because, in the naive design, you walk one trie level per character of the typed prefix, so a longer prefix means more levels to walk. Once at that node, collecting every valid completion requires visiting every node in that subtree, which costs O(c), proportional to how many children (and their descendants) exist below that point. Sorting those c candidates by frequency to find the top k costs O(c log c), the standard cost of comparison-based sorting. The scenario that makes `O(c)` and `O(c log c)` most painful is a short, extremely common prefix (for example, a single letter like "a" in a huge, general-purpose search engine), since that prefix's subtree can contain an enormous number of valid completions, making both the traversal and the sort expensive, exactly the worst-case scenario the book flags before introducing its two optimizations.

## 3. Why "earthquake today" would not appear immediately

The book's data-gathering pipeline rebuilds the trie on a schedule, weekly in its own stated working assumption, not continuously in real time. Analytics logs capture the raw search activity as it happens, but aggregation and the actual trie rebuild only run at that scheduled cadence. Even if the spike in searches for "earthquake today" is captured in the logs the moment it happens, the trie that users actually query is a cached snapshot from the last scheduled rebuild, and it will not reflect this new spike until the next rebuild runs and the new snapshot is swapped in. The book is explicit that this is a real, acknowledged limitation of the design, not an oversight, and that solving it properly requires a genuinely different, streaming-based architecture it declines to build out in this chapter.

## 4. Why naive first-letter sharding is unbalanced, and the fix

Letter frequency in real language and real search queries is wildly uneven; for example, far more English words and queries begin with "c" than with "x." If each letter is assigned to its own shard with no regard for this imbalance, the shard holding "c" ends up storing (and serving traffic for) vastly more data than the shard holding "x," even though both shards are nominally "one letter each." The fix is a shard map manager that looks at actual historical query-volume data per letter, rather than assuming uniformity, and groups letters into shards with genuinely comparable total volume, for example combining several low-volume letters together into one shard while giving a single high-volume letter (or even a sub-range of it) its own dedicated shard.

## 5. Why direct single-node updates are discouraged

Because every node caches the top-k queries of its own descendants (that is the whole point of the space-for-time optimization), updating one node's frequency correctly requires also updating every single ancestor of that node, all the way up to the root, since each of those ancestors' cached top-k lists might need to change to reflect the new frequency. This cascading update is slow precisely because it touches many nodes for what looks like a single small change. It becomes acceptable specifically when the trie itself is small, since a small trie means a shallow tree with few ancestors to update, making the cascading cost genuinely cheap rather than prohibitive.

## 6. Why both optimizations are the same idea twice

Both optimizations work by refusing to let query-time cost scale with the size of the underlying data. Capping prefix length stops the "find the right starting point" step from scaling with how long a user's query gets, treating prefix length as a small, bounded constant rather than a variable that could theoretically grow. Caching the top-k list at every node stops the "compute the actual answer" step from scaling with how many matching queries exist below that point, since the answer is already sitting there, pre-computed, rather than needing to be derived fresh from however many descendants happen to exist. In both cases, the trick is the same: push the cost of handling an unbounded, potentially large quantity (prefix length, subtree size) out of the request path entirely, either by capping it or by pre-computing past it, so the read path only ever does a small, fixed amount of work no matter how big the underlying trie actually grows.
