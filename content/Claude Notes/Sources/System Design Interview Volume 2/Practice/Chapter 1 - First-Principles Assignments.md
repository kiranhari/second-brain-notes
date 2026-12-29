---
title: "Chapter 1 — First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 1 — First-Principles Assignments

Derive and defend, don't just recall. Answers: [[Chapter 1 - First-Principles Assignments - Answers]]

**A1. Claim to interrogate:** "Geospatial indexing works by converting 2D location data into a structure that supports fast lookups, at the cost of some boundary edge cases."
1. Restate this claim in one jargon-free sentence.
2. Name one assumption it depends on, and argue what breaks if that assumption is false.
3. What are the more basic, "ground truth" facts (about data structures, not about geohash specifically) that have to hold for this claim to be true?
4. Rebuild the argument in your own words, without using the words "geohash," "quadtree," or "S2."
5. Find one realistic situation where this general approach would stop working or backfire.

**A2. Claim to interrogate:** "Don't shard the geospatial index table — use read replicas instead, because the data fits on one server."
1. Restate the claim in one sentence.
2. Name the specific numeric assumption this claim depends on.
3. What ground truth about server hardware (RAM capacity, disk I/O, network bandwidth) makes "fits on one server" a meaningful, checkable criterion rather than a vague feeling?
4. Rebuild the decision rule in your own words as a general principle applicable beyond this chapter.
5. Find the boundary: at what point (in terms of data size, query rate, or update rate) would this advice flip to "you should shard"?

**A3. Claim to interrogate:** "A geohash's shared prefix implies closeness, but closeness doesn't imply a shared prefix."
1. Restate the claim plainly.
2. What assumption about the encoding's structure makes this asymmetry necessary rather than an accident?
3. What's the ground truth here — is this empirically observed behavior, or something you can prove must be true given how geohash is constructed?
4. Rebuild the explanation from the ground truth you identified, without appealing to the book's own wording.
5. Is there a boundary condition where the asymmetry disappears (e.g., a scenario where shared prefix and closeness would actually always coincide)?
