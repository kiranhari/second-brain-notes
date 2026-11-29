---
title: "Chapter 9 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 9 quiz

Multiple choice, no answers here — see [[Chapter 9 - Quiz - Answers]].

## Medium

1. Why does the book reject DFS as the crawler's traversal strategy?
   - A. DFS cannot be implemented with a queue
   - B. DFS's depth can run arbitrarily deep
   - C. DFS always revisits the same page twice
   - D. DFS requires more memory than any other algorithm

2. What does "politeness" mean in this chapter's specific context?
   - A. Using formal language in HTTP headers
   - B. Not sending too many requests to the same host within a short window
   - C. Only crawling sites that allow all crawlers
   - D. Avoiding crawling at night

3. What is the URL Frontier's basic conceptual role?
   - A. It stores already-downloaded content permanently
   - B. It holds URLs that are to be downloaded, as opposed to already downloaded
   - C. It resolves domain names into IP addresses
   - D. It renders JavaScript before parsing

4. What percentage of web pages does cited research say are duplicate content?
   - A. About 5%
   - B. About 29%
   - C. About 50%
   - D. About 75%

5. What does the book recommend using to detect duplicate content efficiently at scale?
   - A. Character-by-character comparison
   - B. Comparing hash values of content, not raw text
   - C. Manual human review of every page
   - D. File size comparison only

## Hard

6. In the URL Frontier's two-queue design, what specifically do front queues manage?
   - A. Politeness, by grouping URLs per host
   - B. Priority, by scoring and ranking URLs by usefulness
   - C. DNS resolution
   - D. Content deduplication

7. What specifically do back queues manage?
   - A. Priority ranking
   - B. Politeness, ensuring each queue holds URLs from only one host
   - C. JavaScript rendering
   - D. Database sharding

8. Why does the book recommend caching DNS lookups?
   - A. DNS lookups are free but slow to type
   - B. DNS lookups are synchronous and can take 10-200ms, blocking a thread per lookup
   - C. DNS caching is required by robots.txt
   - D. DNS caching eliminates the need for an HTML Downloader

9. What technique does the book point back to from Chapter 5 for distributing load across downloader servers?
   - A. Vector clocks
   - B. Consistent hashing
   - C. Base62 encoding
   - D. Quorum consensus

10. Why is the Content Parser kept as a separate, dedicated component rather than built directly into the crawl server?
    - A. Parsing malformed pages inline would slow down the core crawl loop
    - B. It is legally required to be separate
    - C. Only external vendors are allowed to parse HTML
    - D. Separate components cannot share a codebase

## Very Hard

11. A crawler's URL Frontier uses a single shared queue selector with no per-host separation at all (just pure priority ordering across all URLs regardless of host). What specific failure mode does this design reintroduce, even though priority is handled correctly?
    - A. Spider traps become undetectable
    - B. A burst of high-priority URLs from the same host can still flood that host, since nothing isolates per-host request rates
    - C. DNS lookups would fail entirely
    - D. Content Seen? would stop working

12. The chapter states no universal automatic method exists to detect spider traps. Given the stated practical tell (abnormally large discovered page count from one site), what is the most likely reason a purely automatic threshold-based detector would be hard to tune correctly?
    - A. Legitimate large sites (e.g. e-commerce catalogs) can also have enormous numbers of genuine, distinct pages, making a simple page-count threshold prone to false positives
    - B. Spider traps never produce more than 10 pages
    - C. Automatic detectors cannot read URLs at all
    - D. This problem does not actually exist in practice

13. Why does the book treat "Content Seen?" as needing a hash-based comparison specifically, rather than comparing full document text directly?
    - A. Hashing is required by law for web crawling
    - B. Comparing full text character by character does not scale to billions of documents, while comparing fixed-size hash values is cheap regardless of document length
    - C. Full text comparison is more accurate and should always be preferred
    - D. Hashing is only used for security purposes, unrelated to deduplication

14. A team adds a new PNG Downloader module to extend the crawler to images, following the chapter's extensibility principle. What does the chapter imply should NOT need to change as a result?
    - A. The core pipeline architecture (URL Frontier, politeness/priority handling, robustness techniques)
    - B. The total number of servers in use
    - C. The crawl's seed URLs
    - D. Nothing needs to change anywhere, including the new module itself

15. Given the book's own admission that raw-HTML-only crawling misses JavaScript-generated links entirely, which of this chapter's four crawler qualities (scalability, robustness, politeness, extensibility) does this gap most directly violate?
    - A. Scalability, since JavaScript rendering is slower
    - B. Robustness, since the crawler could crash on JavaScript-heavy pages
    - C. None directly; it is a coverage/completeness gap outside these four named qualities, which the book itself treats as a separate, unresolved talking point
    - D. Politeness, since rendering requires more requests per page
