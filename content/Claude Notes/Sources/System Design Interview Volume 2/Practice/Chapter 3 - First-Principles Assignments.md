---
title: "Chapter 3 — First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 3 — First-Principles Assignments

Derive and defend, don't just recall. Answers: [[Chapter 3 - First-Principles Assignments - Answers]]

**A1. Claim to interrogate:** "Pre-generating and caching static map tiles scales better than generating them on demand, because tiles are a finite, highly reusable resource despite the dataset being enormous."
1. Restate the claim in one jargon-free sentence.
2. Name the assumption about user request patterns this claim depends on, and argue what happens if it's false.
3. What ground truth about discretization (turning continuous inputs into a fixed grid) makes caching possible here at all?
4. Rebuild the argument in your own words, without using the words "tile," "CDN," or "geohash."
5. Find a realistic case (hinted at in the chapter notes) where this caching strategy would need to be modified or supplemented.

**A2. Claim to interrogate:** "Hierarchical routing tiles (fine/medium/coarse, cross-referenced) let pathfinding scale to arbitrary trip lengths without the search graph growing unboundedly."
1. Restate the claim plainly.
2. What assumption about road networks (their actual physical structure) does this depend on?
3. What's the ground truth about graph search algorithms that makes "graph size" the real constraint being managed here?
4. Rebuild the argument in your own words.
5. Find a boundary condition — a type of trip or road network structure where this hierarchical approach would provide less benefit than usual.
