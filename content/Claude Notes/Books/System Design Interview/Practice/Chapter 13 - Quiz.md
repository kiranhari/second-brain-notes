---
title: "Chapter 13 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 13 quiz

Multiple choice, no answers here — see [[Chapter 13 - Quiz - Answers]].

## Medium

1. What data structure does the book use to serve top-k prefix matches efficiently?
   - A. A relational table with a B-tree index
   - B. A trie (prefix tree)
   - C. A hash map keyed by full query string only
   - D. A linked list of all queries

2. What does capping the maximum prefix length achieve?
   - A. It prevents users from typing long queries entirely
   - B. It reduces the find-prefix step's cost from O(p) to O(1), since p is now a small constant
   - C. It removes the need for a trie altogether
   - D. It increases the number of trie nodes

3. Why is caching the top-k queries at every node considered a worthwhile tradeoff?
   - A. It uses less memory than the basic trie
   - B. It trades extra memory for significantly faster response time, which the book treats as more important here
   - C. It eliminates the need for a backend entirely
   - D. It has no actual tradeoff; it is a pure improvement

4. How often does the book's own working example rebuild the trie?
   - A. On every single search request
   - B. Weekly, as the book's stated working assumption
   - C. Once, at system launch, never again
   - D. Every millisecond

5. What is one of the two storage options the book names for the Trie DB?
   - A. A spreadsheet file
   - B. A key-value store, directly reusing Chapter 6's design
   - C. A paper filing system
   - D. Browser local storage only

## Hard

6. Why does the book recommend rebuilding the entire trie on a schedule rather than updating individual nodes directly?
   - A. Individual node updates are impossible in any data structure
   - B. Updating one node also requires updating every ancestor up to the root, since ancestors cache descendants' top queries, making it slow at scale
   - C. Scheduled rebuilds use less total compute than any other approach
   - D. The book does not actually recommend scheduled rebuilds

7. Why does naive first-letter sharding produce unbalanced shards?
   - A. Servers process different letters at different speeds
   - B. Letter frequency in real queries is highly uneven, so equal letter ranges do not mean equal data or traffic volume
   - C. The alphabet has an odd number of letters
   - D. This does not actually happen in practice

8. What is the role of the filter layer in front of the Trie Cache?
   - A. It compresses the trie to save memory
   - B. It blocks unwanted (hateful, violent, dangerous) suggestions immediately, while the underlying data is cleaned up asynchronously
   - C. It translates queries into other languages
   - D. It increases the cache's TTL automatically

9. Why does the book suggest browser caching for autocomplete suggestions?
   - A. Suggestions for a given prefix often do not change much over a short window, so caching avoids redundant requests
   - B. Browsers cannot make repeated requests to the same endpoint
   - C. It is required by the HTTP specification
   - D. It eliminates the need for a Trie Cache server-side

10. What does "data sampling" refer to in this chapter's query service optimizations?
    - A. Randomly deleting user accounts
    - B. Logging only 1 out of every N search requests, to control log volume and processing cost at scale
    - C. Sampling only the first letter of each query
    - D. A technique unrelated to logging

## Very Hard

11. A trie's node for prefix "se" caches `[search: 40, sea: 22, set: 15, see: 12, sell: 9]`. The underlying frequency for "search" increases to 55 due to new searches. For this change to be correctly reflected using the book's node-update approach, what must happen?
    - A. Only the "se" node needs updating
    - B. Every ancestor of the "se" node, up to the root, must also be updated, since they cache their descendants' top queries too
    - C. Nothing; the system automatically propagates changes instantly
    - D. The whole trie must be deleted and nothing rebuilt

12. A service handles both a Twitter-like real-time product and a Google-like stable-query product using the same underlying data-gathering pipeline shape. What does the book say actually differs between the two use cases?
    - A. Nothing differs; both must behave identically
    - B. The aggregation cadence (how often data is batched and the trie rebuilt), real-time for one, much less frequent for the other, while the pipeline's overall shape stays the same
    - C. Only the Twitter-like product can use a trie at all
    - D. The Google-like product cannot use analytics logs

13. Why does the book treat "building a real-time autocomplete system" as fundamentally different from just rebuilding the trie more frequently?
    - A. More frequent batch rebuilds are functionally identical to true real-time processing
    - B. True real-time data arrives as a continuous stream rather than a static batch, requiring a different class of tooling (stream processors) rather than simply running the existing batch pipeline more often
    - C. Real-time systems cannot use tries under any circumstances
    - D. The book claims real-time autocomplete is impossible in principle

14. A system caches the wrong, outdated top-5 list for a trie node because a scheduled rebuild has not yet run since a sudden spike in a different query's popularity. Per this chapter's own reasoning, what is the most accurate diagnosis?
    - A. A bug in the trie data structure itself
    - B. An inherent limitation of a scheduled, batch-rebuild architecture, not a bug, since the design trades real-time freshness for query-time simplicity
    - C. A failure of the cap-prefix-length optimization specifically
    - D. A failure that only affects document-store-backed Trie DBs, not key-value-backed ones

15. Why does the book's own first-principles framing describe the two trie optimizations as moving cost "from query time to a time you control"? What does "a time you control" refer to?
    - A. The exact millisecond a user presses a key
    - B. The scheduled rebuild window, which the system (not the user) decides when to run, unlike query time which is driven by unpredictable user behavior
    - C. The time zone the server is located in
    - D. A reference to real-time streaming systems specifically
