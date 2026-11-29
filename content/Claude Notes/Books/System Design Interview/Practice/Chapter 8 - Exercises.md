---
title: "Chapter 8 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 8 exercises

Applied, open-ended questions. No answers here, see [[Chapter 8 - Exercises - Answers]].

1. A team implements the hash-plus-collision-resolution strategy using MD5, truncated to 7 characters. Explain why truncation alone makes collisions likely, and walk through what happens, step by step, when the system hits one.

2. A product manager asks for click analytics (how many times each link was clicked, and when) but the engineering team has already shipped 301 redirects everywhere. Explain, from the chapter's own reasoning, why this is now a real problem, and what the fix costs.

3. Design a sharding strategy for the `<shortURL, longURL>` mapping table at 36.5 billion rows, referencing a technique from an earlier chapter in this book. Justify your choice of sharding key.

4. A base62-based URL shortener uses a strictly incrementing global counter. Explain the security concern this creates, and propose a fix that still keeps the "zero collisions by construction" property base62 provides.

5. Trace what happens, end to end, the first time a brand-new long URL is submitted to the service described in this chapter, naming every component the request touches in order, through to the user successfully visiting the new short link for the first time.

6. The book assumes shortened URLs cannot be deleted or updated, "for simplicity." Identify one specific part of this chapter's design that would need to change if deletion were added, and explain why.
