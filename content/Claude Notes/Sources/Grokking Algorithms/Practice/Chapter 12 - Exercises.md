---
title: "Chapter 12 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 12 — Exercises

Applied practice questions for [[Chapter 12 - K-Nearest Neighbors]]. No answers here — see [[Chapter 12 - Exercises - Answers]].

1. You're building a KNN-based system to classify incoming support tickets as "urgent" or "not urgent" using two features: ticket length in characters (ranging 10–5,000) and number of exclamation marks (ranging 0–10). Explain, step by step, what will go wrong if you compute Euclidean distance directly on these raw feature values, and what you'd do to fix it.

2. Trace `knn_classify` by hand on this tiny dataset — `[((1,1), "A"), ((1,2), "A"), ((8,8), "B"), ((8,9), "B")]` — for the query point `(2,2)` with `k=1` and then again with `k=3`. Show the computed distance to every training point, the sorted order, and the final vote for each value of k. Do the two answers differ, and does that make sense?

3. A colleague is building a Netflix-style recommender using k=1 (only the single nearest neighbor). Explain, using the chapter's own bias/noise framing, why this is a risky choice, and what symptom you'd expect to see in the recommendations if the single nearest neighbor happens to be an unusual or mislabeled user.

4. Revisit exercise 12.1 from the book (Yogi rates any liked movie a 5, while Pinky — equally enthusiastic about the same movies — reserves 5s only for her true favorites, so her ratings run lower overall even though her taste matches Yogi's). Propose one concrete fix to the feature vectors or the distance calculation that would make Yogi and Pinky compute as near neighbors, and explain in plain terms why your fix works.

5. Using the book's own bakery regression example (`Examples/k_nearest_neighbors.py` in this vault reproduces it), recompute the predicted loaves for today's features `(4, 1, 0)` using k=2 and k=6 instead of k=4. Will the k=2 prediction tend to be more or less sensitive to a single unusual past day than the k=6 prediction? Justify your answer from the mechanics of averaging, not just intuition.

6. Design (in plain English, no code required) a KNN-based system for a problem *not* covered in the chapter — pick your own domain (e.g., matching job candidates to open roles, or flagging potentially fraudulent transactions). Name: (a) what the "items" being compared are, (b) at least three numeric features you'd extract for each item, (c) whether your use case is better framed as classification or regression, and (d) one feature-bias risk specific to your chosen features (mirroring the book's "rating only cat pictures" or "rating only Toy Story 1–3" cautionary examples).
