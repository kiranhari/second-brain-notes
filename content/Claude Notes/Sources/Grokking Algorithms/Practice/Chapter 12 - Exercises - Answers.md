---
title: "Chapter 12 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 12 — Exercises — Answers

Full worked answers for [[Chapter 12 - Exercises]].

### 1. Raw ticket length vs. exclamation-mark count — the scale mismatch
Ticket length ranges over roughly 0–5,000, while exclamation-mark count ranges over roughly 0–10 — a difference of nearly three orders of magnitude. Because Euclidean distance sums *squared* differences, a difference of even a few hundred characters in ticket length will numerically swamp a difference of several exclamation marks every time, no matter how predictive the exclamation-mark count actually is of urgency. In effect, the "urgent vs. not urgent" classification would end up being decided almost entirely by ticket length, with the exclamation-mark feature contributing almost nothing to the distance calculation — exactly the silent failure mode this chapter's Yogi/Pinky exercise (12.1) points at, just with raw magnitude instead of rating generosity as the cause. The fix: scale both features onto a comparable range before computing distance — e.g., min-max scale each feature into [0, 1], or standardize each to zero mean and unit variance — so neither feature dominates purely because of its native units.

### 2. Hand trace of `knn_classify` at k=1 vs. k=3
Training set: `[((1,1), "A"), ((1,2), "A"), ((8,8), "B"), ((8,9), "B")]`, query `(2,2)`.

| Training point | Label | Distance to (2,2) |
|---|---|---|
| (1,1) | A | √(1²+1²) = 1.414 |
| (1,2) | A | √(1²+0²) = 1.000 |
| (8,8) | B | √(6²+6²) = 8.485 |
| (8,9) | B | √(6²+7²) = 9.220 |

Sorted ascending by distance: (1,2)=1.000 "A", (1,1)=1.414 "A", (8,8)=8.485 "B", (8,9)=9.220 "B".

- **k=1**: the single nearest point is (1,2), label "A" → vote: **A**.
- **k=3**: the three nearest points are (1,2) "A", (1,1) "A", (8,8) "B" → votes: A=2, B=1 → majority: **A**.

The two answers agree in this case, and that makes sense: the query point (2,2) sits clearly inside the "A" cluster and far from the "B" cluster, so even pulling in one "B" point at k=3 isn't enough to overturn the 2-vs-1 majority. This illustrates that k's choice matters most near a decision boundary — a query point sitting unambiguously inside one cluster will classify the same way across a wide range of k values, while a query point near the boundary between clusters is exactly where small changes to k can flip the vote.

### 3. Why k=1 is risky for a recommender
With k=1, a prediction is determined entirely by a single other user — there's no averaging-out of noise or idiosyncrasy at all. If that one nearest neighbor happens to be an unusual user (an outlier with genuinely atypical taste) or a mislabeled/noisy one (the "rates movies randomly to skip the prompt" user the chapter itself names in the training-data-cleaning step), the recommendation inherits 100% of that noise with zero dilution. The expected symptom: wildly inconsistent recommendations for similar users whenever their single nearest neighbors differ even slightly — the recommendation system's output becomes unstable and overfit to individual records rather than reflecting genuine shared taste patterns. This is the direct real-world consequence of the "small k is noisy, high variance" principle: k=1 is the most extreme, most noise-sensitive setting KNN can take.

### 4. Fixing the Yogi/Pinky rating-generosity mismatch
One concrete fix: instead of comparing raw star ratings directly, normalize each user's ratings relative to their *own* rating scale before computing distance — e.g., subtract each user's mean rating from all of their individual ratings (mean-centering), or convert each rating to the user's own z-score (how many standard deviations above/below *their own* average a rating is). After this transform, Yogi's and Pinky's ratings for the same set of movies would land at comparable relative positions (both "above their own average" for liked movies) even though Pinky's raw numbers run lower overall. This works because the underlying problem isn't that Yogi and Pinky disagree about movies — it's that their rating *scales* are shifted/compressed relative to each other; normalizing per-user removes exactly that shift before the distance formula ever sees the numbers. (The book's own aside about cosine similarity is a related but different fix — it addresses a consistent multiplicative/angular skew across all of a user's ratings, whereas per-user mean-centering directly targets "reserves 5s for only the best" rating-strategy differences.)

### 5. Recomputing the bakery regression at k=2 and k=6
Distances from today's features `(4, 1, 0)` to the six past days (computed via Euclidean distance): A=1.000, B=1.414, C=3.000, D=1.414, E=1.000, F=2.236. Sorted ascending: A=1.000, E=1.000, B=1.414, D=1.414, F=2.236, C=3.000.

- **k=2**: nearest two are A (300 loaves) and E (150 loaves) → average = (300+150)/2 = **225 loaves**.
- **k=4** (the book's own choice): nearest four are A, E, B, D (300, 150, 225, 200) → average = **218.75 loaves** (matches the book exactly, and `Examples/k_nearest_neighbors.py`'s assertion).
- **k=6** (all six points): average of all six values (300+225+75+200+150+50)/6 = **≈166.67 loaves**.

The k=2 prediction (225) is noticeably more sensitive to a single unusual past day than the k=6 prediction (166.67), because at k=2 each of the two included points contributes 50% of the final average — if either A or E had been an unusually high or low outlier day, it would swing the prediction dramatically. At k=6, every point (including the three farthest and least-similar days, C/D/F) contributes only 1/6 of the average, so any single outlier's influence is heavily diluted — at the cost of also diluting genuinely relevant nearby days like A and E with less-relevant distant ones like C. This is the averaging mechanics underneath the chapter's general "small k = noisy/high variance, large k = smoothed/high bias" principle, made concrete: fewer neighbors in the average means each one has proportionally more leverage over the result.

### 6. Designing a KNN system for a new domain
Example answer, using fraud detection on financial transactions:
- (a) **Items being compared**: individual transactions.
- (b) **Features**: transaction amount (scaled/normalized, since raw dollar amounts vary hugely by merchant type), time since the account's previous transaction (in minutes), and distance between the transaction's location and the cardholder's most frequent location (in km).
- (c) **Framing**: classification — label each transaction "fraudulent" or "legitimate" by majority vote among its k nearest historical transactions.
- (d) **Feature-bias risk**: if the only features used are ones that correlate with *transaction size* specifically (e.g., only "amount" and "merchant category code," both of which skew naturally with purchase type), the system would essentially learn "big/unusual purchases look fraudulent," which would misclassify a lot of legitimate big-ticket purchases (furniture, electronics) while potentially missing small, repeated fraudulent charges — directly analogous to the book's "only asking users to rate comedy movies" bias, where the chosen features silently encode one narrow signal rather than the genuinely relevant one.
