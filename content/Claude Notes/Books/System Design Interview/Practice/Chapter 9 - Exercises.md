---
title: "Chapter 9 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 9 exercises

Applied, open-ended questions. No answers here, see [[Chapter 9 - Exercises - Answers]].

1. A naive crawler uses a single plain FIFO queue and BFS. Explain, step by step, what goes wrong the moment it starts crawling a site like Wikipedia, which links heavily to itself.

2. Design the URL Frontier's front-queue-to-back-queue handoff in your own words: once the Prioritizer has scored a URL and placed it in a front queue, trace exactly how it eventually reaches a specific back queue tied to one host.

3. A crawler discovers a URL that keeps appending `/page/2`, `/page/3`, and so on, seemingly forever. Identify which category of problematic content this is, and describe the practical (not purely automatic) fix the book recommends.

4. Explain why "Content Seen?" and "URL Seen?" are two separate checks in this chapter's pipeline rather than one combined check. What would be lost if they were merged into one?

5. A site's `robots.txt` disallows crawling `/private/*`. Trace what should happen, per this chapter, the first time the crawler encounters a link pointing into `/private/`, and explain at which pipeline stage this should be caught.

6. The book defers the JavaScript-rendering problem as a wrap-up talking point rather than solving it in the main design. Explain, using this chapter's own component list, exactly which component would need to change, and how, to handle JavaScript-generated links.
