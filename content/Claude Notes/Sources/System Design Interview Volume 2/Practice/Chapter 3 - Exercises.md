---
title: "Chapter 3 — Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 3 — Exercises

Applied, open-ended questions. Answers: [[Chapter 3 - Exercises - Answers]]

1. Explain why a single-resolution routing tile scheme (only one tile size) would perform poorly for a cross-country road trip, and how hierarchical routing tiles fix this.
2. Walk through why the design chooses to pre-generate and CDN-cache map tiles rather than render them on demand, using the chapter's own "infinite combinations" argument.
3. A product manager wants map tiles to show live traffic coloring overlaid on the road image, updated every 30 seconds. Explain why you cannot simply cache the final combined (roads + traffic color) image the same way the chapter caches base map tiles, and propose an alternative.
4. Trace through the "naive" traffic-affected-user-lookup approach (scan every user's full route list) versus the ancestor-chain approach (Figure 20), and explain concretely why the second is faster for a system with millions of active navigators.
5. Why does the chapter recommend Cassandra (an AP-leaning database under CAP) for user location data specifically, rather than a strongly consistent relational database?
6. The chapter chooses WebSocket over Server-Sent Events (SSE) for delivering live navigation updates. Construct the strongest argument for using SSE instead, and explain what feature the chapter is implicitly protecting by not choosing it.
