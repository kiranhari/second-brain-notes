---
title: "Chapter 12 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 12 — Quiz — Answers

Answer key and explanations for [[Chapter 12 - Quiz]].

## Medium

**M1. B — By majority vote among its k closest already-labeled neighbors on the feature graph.**
This is the chapter's founding example, stated directly: plot the new fruit, look at its k closest neighbors, and classify by which label is more common among them. A describes a different (centroid-based) approach the book doesn't use. C and D don't match anything in the chapter.

**M2. B — Because k can be any positive integer the user chooses — 5 is just the number used in one particular example.**
The book states this explicitly: "There's nothing special about the number 5: you could do the closest 2, or 10, or 10,000. That's why the algorithm is called k-nearest neighbors." A, C, and D all invent constraints the book never states.

**M3. B — The Euclidean/Pythagorean distance: the square root of the sum of squared differences across features.**
The chapter explicitly reaches for "the Pythagorean formula" to measure distance between feature vectors, and shows it generalizing to any number of dimensions. A describes Manhattan distance, a different (valid but not the book's chosen) metric. C and D don't describe any real distance formula used in the chapter.

**M4. B — Classification takes a majority vote among the k neighbors' labels; regression averages the k neighbors' numeric values.**
Stated directly: "Classification = categorization into a group. Regression = predicting a response (like a number)," with voting used for the former and averaging for the latter. A is false — both use the same distance formula. C is false — the dimension count is unrelated to classification vs. regression. D is false — both require labeled/valued training data.

**M5. B — Takes the average of the k nearest days' counts.**
The book's own worked example averages the four nearest days' loaves-sold counts to get 218.75 — this averaging step is explicitly named "regression." A, C, and D don't match the book's described mechanism.

## Hard

**H1. B.**
Euclidean distance operates directly on the raw numeric gap between ratings; Yogi's consistently-5 ratings vs. Pinky's more conservative ratings for the same movies produce a numerically large gap even though their *relative* taste pattern (which movies they rank higher vs. lower) matches. A is false — distance absolutely can be computed on rating data; that's the whole premise of the exercise. C is false — the distance formula is dimension-agnostic. D is an unsupported assumption not stated in the exercise.

**H2. C.**
The chapter states cosine similarity "compares the angles of the two vectors" instead of measuring straight-line distance, and that this handles exactly the case where two users have similar taste but one rates more conservatively (the Paul/Rowan example, rating the same movie 5 vs. 4 stars). A and B are not claims the book makes about cosine similarity. D is false — cosine similarity is a similarity measure usable in both classification and regression contexts, not restricted to one.

**H3. B.**
The chapter's cat-picture example is explicit: the distance formula computes a valid number either way, but cat-picture-rating similarity has "a lot [less] to do with taste in movies," so the resulting "nearest neighbors" wouldn't actually share movie taste — numerically valid, substantively useless. A is false — any numeric rating can be turned into a vector, cat pictures included. C is false and overly broad — KNN can use image-derived features (as in OCR, later in the same chapter). D is an invented, unsupported claim.

**H4. B.**
The book's own example: remove users who rate movies randomly just to skip past the ratings prompt, since this bad data would otherwise corrupt the model. A describes the separate "extract features" step. C describes parameter tuning, a later step. D describes part of the "train/evaluate" step, not data cleaning.

**H5. C — Parameter tuning.**
The book names this process directly: "After evaluating the model, we may want to go back and adjust it... try it with K = seven to see if it gives better results. This is called parameter tuning." A and B describe unrelated steps (turning raw data into vectors, and averaging neighbor values). D names a related but distinct practical method (sweeping multiple k values and measuring validation performance) that the book itself doesn't name explicitly in this chapter, even though it's the standard real-world way parameter tuning is actually done (see this note's community-perspective section).

## Very Hard

**V1. B.**
Wikipedia's KNN article states that in high dimensions, Euclidean distances between nearly all pairs of points become nearly equal, undermining the meaningfulness of "nearest" even though the arithmetic still produces a number — this is the "curse of dimensionality" caveat this chapter's own "a million numbers, same formula" claim doesn't address. A, C, and D invent false hard limits (undefined math, language restrictions, impossible memory requirements) that aren't real constraints on the distance formula itself.

**V2. B.**
k=1 bases every prediction on a single nearest point, so it fits (and perfectly reproduces) the training data's local quirks — high variance, essentially zero bias relative to the training set. k=n averages/votes across the *entire* training set for every query, producing the same global answer regardless of where the query point actually sits — zero variance, but maximum bias, since local structure is completely ignored. A reverses which extreme has which property. C is false — the two extremes behave very differently except in degenerate datasets. D is an invented, false restriction.

**V3. B.**
Because Euclidean distance sums *squared* differences, a feature whose range is several orders of magnitude larger than another (here, ticket length vs. exclamation-mark count) will dominate the sum almost completely, making the smaller-range feature's actual contribution to "closeness" negligible in practice — even though it's included in the calculation. A is false — Euclidean distance performs no automatic rescaling. C is false — KNN doesn't require matching ranges to run, only to run *well*; it will compute without error, just poorly. D is false and reverses the actual mechanism (integer-valued features aren't inherently weighted more; it's the numeric *range*, not the data type, that matters).

**V4. B.**
With only two points averaged (k=2), each one determines exactly 50% of the result, so an outlier among those two swings the prediction sharply; with four points averaged (k=4), each one contributes only 25%, diluting any single outlier's influence. A is false — the worked numbers (225 vs. 218.75) show k clearly does affect the regression average here. C is an overgeneralization — no single k value is universally best across all datasets; the right k is found empirically. D is false — averaging a different subset of values can move the result up or down depending on what's included, not always upward.

**V5. B.**
Both Naive Bayes and KNN are solving a classification problem — sort a new, unlabeled item into a category based on patterns learned from labeled training data — which is why the chapter can meaningfully say Naive Bayes "has applications similar to KNN" and could even be used on the same fruit example. The two algorithms reach their answers via completely different mechanisms (per-word spam probabilities vs. geometric nearest-neighbor voting), which is exactly the point being tested: the same *problem* can have multiple valid *algorithmic* solutions. A and C falsely claim the two algorithms are the same or trivially related. D is false — the two algorithms don't require matching feature representations at all.
