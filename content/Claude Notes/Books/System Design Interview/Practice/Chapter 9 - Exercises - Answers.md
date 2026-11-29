---
title: "Chapter 9 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 9 exercises — answers

Questions: [[Chapter 9 - Exercises]].

## 1. Plain BFS against a heavily self-linking site

Since most links on any given Wikipedia page point back to other Wikipedia pages (the same host), a plain FIFO queue being drained by multiple parallel worker threads will, in short order, have most or all of those threads simultaneously requesting pages from Wikipedia's servers. This floods that one host with a burst of concurrent requests, exactly the impoliteness problem the chapter names, potentially indistinguishable from an attack from Wikipedia's own perspective, and risking the crawler getting rate-limited or blocked entirely. Meanwhile, plain BFS also gives no special treatment to Wikipedia's actually-important pages (like a topic's main article) versus low-value ones (an obscure talk page), since FIFO order is purely about discovery order, not importance.

## 2. Front-queue-to-back-queue handoff

The Prioritizer scores an incoming URL (using signals like PageRank, site traffic, or update frequency) and places it into one of several front queues (f1 through fn), where lower-numbered queues hold higher-priority URLs. A queue selector, biased toward the higher-priority front queues, pulls a URL out when it is that URL's turn. The pulled URL then passes to a queue router, which inspects its hostname and routes it into the one specific back queue dedicated to that exact host (creating a new back queue if none exists yet for that host). A separate queue selector on the back-queue side maps each available worker thread to exactly one back queue at a time, so a worker only ever drains URLs for one host, enforcing the delay between successive downloads from that same host.

## 3. The repeating `/page/2`, `/page/3` URL

This is a spider trap, specifically the kind the book illustrates with its own `/foo/bar/foo/bar/...` example, an endlessly repeating pattern designed (intentionally or not) to send a crawler into an infinite loop. The book's practical fix is not a fully automatic detection algorithm (it states plainly that no universal one exists); instead, the tell is an abnormally large number of discovered pages from one site, which a human notices and investigates, then manually excludes that site or applies a custom URL filter (for example, capping the maximum allowed URL length, which catches this specific pattern since the URL keeps growing or repeating a segment).

## 4. Why Content Seen? and URL Seen? are separate checks

They check for two genuinely different things. URL Seen? asks "have I already queued or visited this exact URL before," preventing the crawler from re-downloading or re-queuing identical addresses, including avoiding infinite loops from URLs pointing back to themselves. Content Seen? asks a different question entirely: "have I already stored this exact content before, even under a completely different URL," since the chapter notes 29% of web pages are duplicates, often reachable through multiple distinct addresses (mirrors, syndicated copies, tracking parameters appended to an otherwise identical page). Merging them into one check would miss duplicate content reached via new URLs (since a URL-only check would treat every new address as genuinely new content) and would conflate two different costs: checking a URL is cheap, checking content similarity is comparatively more expensive, so separating them lets the cheap check run first and filter out the common case before paying for the more expensive one.

## 5. A disallowed robots.txt path

The crawler should check the site's `robots.txt` before attempting to download any page from that site at all, per the chapter's explicit instruction to always check and respect it first. In pipeline terms, this check logically belongs before, or as part of, the HTML Downloader stage, specifically before step 3 ("the Downloader resolves IPs... and begins downloading"): if the matching `robots.txt` rule disallows `/private/*`, the crawler should never issue the download request for that URL in the first place, rather than downloading it and discarding the result afterward. This is distinct from the URL Filter (step 8), which runs on newly extracted links after a page has already been successfully crawled; robots.txt compliance needs to be checked earlier, before the fetch itself.

## 6. What would need to change for JavaScript-rendered links

The HTML Downloader and Content Parser stages would need to change together: instead of a lightweight downloader that fetches raw HTML directly, the system would need a full browser-rendering step (a headless browser executing the page's JavaScript) inserted before parsing, so that dynamically generated DOM content and links actually exist in what gets parsed. The Content Parser itself would then parse the rendered output rather than the raw server response. This is a structural change, not a tuning change, since the current design's Content Parser only ever sees what the raw HTTP response contains, and JavaScript-generated links simply do not exist in that raw response at all.
