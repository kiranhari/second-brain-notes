---
title: "Chapter 9 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 9 quiz — answers

Quiz: [[Chapter 9 - Quiz]].

## Medium

1. **B.** The book states DFS is a poor choice specifically because its depth can run arbitrarily deep. (A), (C), (D) are not the book's stated reasoning.

2. **B.** Politeness in this chapter means not overwhelming a single host with too many requests in a short window. (A), (C), (D) misdescribe the term.

3. **B.** The URL Frontier splits crawl state into "to be downloaded" versus "already downloaded," holding the former. (A) describes Content Storage instead. (C) and (D) are other components' jobs.

4. **B.** The book cites research finding about 29% of web pages are duplicate content. (A), (C), (D) are not the cited figure.

5. **B.** Comparing hash values is the book's recommended efficient method, since full character-by-character comparison does not scale to billions of pages. (A) is the rejected, non-scalable approach. (C) and (D) are not proposed.

## Hard

6. **B.** Front queues manage priority, scoring and ranking URLs by usefulness (PageRank, traffic, update frequency). (A) describes back queues instead. (C) and (D) are unrelated components.

7. **B.** Back queues manage politeness, with each queue dedicated to exactly one host. (A) describes front queues. (C) and (D) are unrelated.

8. **B.** DNS lookups are synchronous and can take 10-200ms per the book's own cited range, blocking the requesting thread; caching avoids repeating this cost. (A), (C), (D) misstate the reasoning or are unrelated.

9. **B.** The book explicitly points back to Chapter 5's consistent hashing for distributing load across downloader servers. (A), (C), (D) are techniques from other chapters, not this one's reuse.

10. **A.** Keeping parsing in a dedicated component avoids slowing down the core crawl loop with potentially expensive or error-prone parsing of malformed pages. (B), (C), (D) are not reasons the book gives.

## Very Hard

11. **B.** Even with correct priority scoring, without per-host isolation (the back queues' actual job), a burst of several high-priority URLs that all happen to share the same host can still flood that host with concurrent requests, since nothing in a pure-priority design limits concurrent requests per individual host.

12. **A.** A page-count threshold alone cannot distinguish a spider trap from a legitimately enormous site (a large e-commerce catalog or a site with genuinely millions of real, distinct pages), which is exactly why the book frames the fix as requiring human judgment (manual verification) rather than a fully automatic rule.

13. **B.** At billions of documents, comparing full text character by character for every pair of documents is computationally infeasible, while a fixed-size hash value comparison stays cheap and fast regardless of how large the underlying document is, at the acceptable cost of a vanishingly small collision risk.

14. **A.** The chapter's extensibility principle is explicitly that new content types should be supported by plugging in new modules without redesigning the core pipeline; the URL Frontier, its politeness/priority logic, and the robustness techniques should all stay as they are. (B) and (C) are unrelated to extensibility specifically. (D) is false, since the new module itself obviously needs to be built.

15. **C.** This gap is a coverage/completeness problem, the crawler is architecturally blind to an entire category of content, which the book itself treats as a separate, explicitly flagged limitation rather than folding it into scalability, robustness, politeness, or extensibility; none of those four qualities, even if perfectly achieved, would make JavaScript-generated links visible to a raw-HTML-only design.
