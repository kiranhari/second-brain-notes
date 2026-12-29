---
title: "Chapter 1 — Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 1 — Exercises

Applied, open-ended questions. Answers: [[Chapter 1 - Exercises - Answers]]

1. Explain why adding a B-tree index separately on `latitude` and on `longitude` does not make a "find businesses near me" query fast, even though both columns are indexed.
2. Trace through what a geohash-based "find nearby" query returns for a user standing a few meters north of the equator, if the implementation only queries the user's own geohash cell and not its neighbors. What goes wrong, and why?
3. Design a quadtree update strategy for a system where businesses are added/removed in real time (no next-day-effective agreement). What has to change from the chapter's nightly-rebuild approach, and what new problem does it introduce?
4. A startup has only 50,000 locations worldwide (e.g., charging stations), not 200 million businesses. Walk through whether geohash, quadtree, or a plain 2D index is the right choice here, and justify your answer using the chapter's own reasoning about working-set size.
5. The chapter picks geohash length 6 for a 500m radius. If a product manager asks for a new 100m radius option, what geohash length would you add, and what else in the design (the cache, Table 5's mapping) needs to change to support it?
6. Explain, without naming any specific algorithm, why "divide the map into regions and index by region" is the shared idea behind every geospatial indexing approach in this chapter — and what the approaches actually disagree about.
