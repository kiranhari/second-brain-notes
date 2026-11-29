---
title: "Chapter 13 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 13 exercises

Applied, open-ended questions. No answers here, see [[Chapter 13 - Exercises - Answers]].

1. A user types "ca" into a search box. Using the optimized trie design (prefix length capped, top-k cached per node), trace exactly what happens, step by step, to produce the 5 suggestions shown.

2. Explain, in your own words, why the basic (unoptimized) trie algorithm's complexity is O(p) + O(c) + O(c log c), and identify which real-world scenario would make the `O(c)` and `O(c log c)` terms the most painful.

3. A news event causes the query "earthquake today" to suddenly spike in popularity. Using this chapter's own data-gathering design, explain exactly why the autocomplete system will NOT show this as a top suggestion for several days, even though it is clearly the most relevant query right now.

4. A team naively shards their trie by first letter across 26 servers, one per letter. Explain, using the book's own reasoning, why this produces badly unbalanced servers, and describe the fix.

5. An engineer proposes updating a single trie node's frequency directly every time a query is searched, rather than doing scheduled full rebuilds. Using the book's own reasoning about trie updates, explain why this is discouraged, and under what specific condition it becomes acceptable.

6. Design, in your own words, a one-paragraph explanation for why "capping prefix length" and "caching top-k per node" are really the same underlying idea applied to two different parts of the lookup algorithm.
