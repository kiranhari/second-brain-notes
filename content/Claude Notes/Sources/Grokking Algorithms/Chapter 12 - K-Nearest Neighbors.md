---
title: "Chapter 12 — K-Nearest Neighbors"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 12
tags: [book-notes, algorithms, python, machine-learning, k-nearest-neighbors, regression]
status: done
---

# Chapter 12 — K-Nearest Neighbors

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 12, "k-nearest neighbors" (pp. 229–246 of the book / pypdf 0-indexed pages 254–271), covering "Classifying oranges vs. grapefruit," "Building a recommendations system," "Regression," "Introduction to machine learning," and "A high-level overview of training an ML model." Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> K-nearest neighbors classifies or predicts a new data point by looking at its k closest neighbors in feature space — majority vote for a category (classification), average of their values for a number (regression) — and it's also the book's on-ramp into the broader idea of machine learning: turning raw things into comparable numbers (features), then training and evaluating a model on them.

## Why this matters
Every algorithm earlier in the book (search, sort, graphs, dynamic programming) is deterministic and exact — give it the same input, get the same answer, provably correct. KNN is the book's first deliberately *statistical* algorithm: it doesn't prove anything about a new fruit or a new user, it just says "this looks like a bunch of other things I've already seen." That shift — from exact algorithms to pattern-matching against data — is the conceptual bridge into everything the book gestures at next (Naive Bayes, SVMs, neural networks) and into real production systems like recommendation engines, OCR, and spam filters that the chapter name-drops directly.

## Direct quotes from the source
> [!quote] On the simplest possible description of KNN
> "More neighbors are oranges than grapefruit. So this fruit is probably an orange. Congratulations! You just used the k-nearest neighbors (KNN) algorithm for classification! The whole algorithm is pretty simple."

> [!quote] On why it's called "k"-nearest, not "five"-nearest
> "I keep talking about the closest five people. There's nothing special about the number 5: you could do the closest 2, or 10, or 10,000. That's why the algorithm is called k-nearest neighbors and not five-nearest neighbors!"

> [!quote] On the two things you do with KNN
> "That's called regression. These are the two basic things you'll do with KNN—classification and regression: Classification = categorization into a group. Regression = predicting a response (like a number)."

> [!quote] On vectors as terminology
> "By the way, here's a bit of terminology you'll see often. Those arrays of numbers like (2, 2) for the grapefruit or (3, 4, 4, 1, 4) for Priyanka's taste in movies are called vectors. So if you're reading a paper on machine learning, and you see the authors talking about vectors, they mean an array of numbers like that."

> [!quote] On picking good features
> "When you're working with KNN, it's really important to pick the right features to compare against. Picking the right features means: Features that directly correlate to the movies you're trying to recommend. Features that don't have a bias."

> [!quote] On predicting the unpredictable
> "There's no guaranteed way to use past numbers to predict future performance. Predicting the future is hard, and it's almost impossible when there are so many variables involved."

## The chapter in full (so you never need to go back to the source)

### 1. Classifying oranges vs. grapefruit — KNN's founding example
The chapter opens with the simplest possible classification problem: given a fruit's size and color (redness), is it an orange or a grapefruit? The author's own mental shortcut — "bigger, redder fruit are generally grapefruits" — works fine until a fruit lands in ambiguous territory, big-ish and red-ish but not clearly either. The book's answer: plot every known fruit on a 2D graph (x = size, y = redness/color), plot the new "mysterious fruit" at its own coordinates, and then look at that point's **three closest neighbors** on the graph. If two or three of those three nearest neighbors are grapefruit, call the mystery fruit a grapefruit too. That's the entire algorithm: classify a new point by majority vote among its k nearest already-labeled neighbors. The book is explicit that this simplicity is a feature, not a shortcoming: "If you're trying to classify something, you might want to try KNN first."

### 2. How "nearest" is actually measured — the distance formula
Classifying by "closest neighbors" requires a precise, computable notion of closeness. The book reaches for the **Pythagorean / Euclidean distance formula** — the same formula from geometry class — applied to each fruit's (size, color) coordinates: distance = the straight-line distance between two points in feature space. For two 2D points it's `sqrt((x1-x2)^2 + (y1-y2)^2)`; the book works a concrete example where two fruits plotted close together come out to a distance of exactly 1, confirming visually-similar points really are numerically close.

Critically, the book shows this formula **generalizes beyond two dimensions** without changing shape: if each Netflix user is represented not by 2 numbers but by 5 numbers (one rating per movie category), you're "calculating the distance in five dimensions," but it's the exact same sum-of-squared-differences-then-square-root formula — "the distance formula is flexible: you could have a set of a million numbers and still use the same old distance formula." This is the chapter's single most important mechanical insight: **a feature vector of any length reduces to one number (a distance) using one formula**, which is what makes KNN trivially extend from 2-feature fruit to 5-feature movie tastes to million-feature anything.

### 3. Vectors — the terminology that ties it together
The book pauses to name the thing being compared: an ordered list of numbers like `(2, 2)` for a fruit or `(3, 4, 4, 1, 4)` for a user's movie-category ratings is called a **vector**. This is flagged explicitly as common machine-learning vocabulary the reader will keep encountering. Every "feature extraction" step in this chapter — fruit, Netflix user, bakery day, handwritten digit — ends with the same shape of output: a fixed-length vector of numbers, ready to feed into the distance formula.

### 4. Building a recommendation system with KNN
The chapter reframes Netflix's recommendation problem as the *exact same problem* as oranges vs. grapefruit, just with more features and more neighbors. Every user is plotted on a graph by similarity (users with similar taste land close together). To recommend movies to a target user (the book's running example is "Priyanka"), find her **five** nearest neighbors on that graph (the book's named example neighbors are Justin, JC, Joey, Lance, and Chris). Because those five people have demonstrably similar taste, whatever movies *they* like get recommended to Priyanka — "if Justin likes a movie, recommend it to Priyanka."

**Feature extraction for users**: the missing piece is how a user becomes a point on a graph in the first place. The book's concrete mechanism: when users sign up, have them rate several movie *categories* (not individual movies) on some numeric scale. Each user's set of category ratings becomes their feature vector — e.g., Priyanka and Justin might both rate high on Romance and low on Horror, while Morpheus rates high on Action and low on Romance. The book computes the actual distance between Priyanka and Justin (small — they're similar) versus Priyanka and Morpheus (large — they're dissimilar), confirming numerically what the ratings suggested intuitively. This is also the book's explanation for why streaming services keep nagging users to "rate more movies": more ratings per user means a more precise feature vector, which means more accurate nearest-neighbor matches, which means better recommendations.

The chapter's own embedded exercises probe real weaknesses in this simple approach: (12.1) two users with genuinely identical taste but different *rating generosity* (one rates liked movies a 5, the other reserves 5s only for the very best) will compute as numerically far apart under plain Euclidean distance, even though they should be neighbors — a scale/calibration mismatch, not a taste mismatch. (12.2) if certain users ("influencers" — the book's examples are Quentin Tarantino and Wes Anderson) should count for more than an average user, the plain unweighted distance/vote has no built-in way to express that; it would need some kind of weighting scheme layered on top. (12.3) asks the reader to reason about whether k=5 is the right number of neighbors to use across millions of Netflix users (too low? too high?) — seeding the chapter's next topic, how to pick k.

### 5. Cosine similarity — a brief, deliberately out-of-scope mention
The book flags that Euclidean distance isn't the only, or even the most common, similarity measure used in practice. It gives a motivating failure case directly connected to exercise 12.1: two users both love the same movie, but one rates it 5 stars and the other rates it 4 stars (slightly more conservative scoring) — straight distance can push them apart even though their *relative* taste is identical. **Cosine similarity** fixes this by comparing the *angle* between two vectors rather than the straight-line distance between their endpoints, which is much more forgiving of one user simply scoring everything a bit lower or higher across the board. The book explicitly puts the actual mechanics of cosine similarity out of scope ("Cosine similarity is out of the scope of this book, but look it up if you use KNN!") — it's flagged as the real-world tool to reach for, not derived here.

### 6. Regression — predicting a number instead of a category
The book extends the Priyanka/Netflix example one step further: instead of just recommending a movie (yes/no), predict exactly how many stars Priyanka will give it. Take the same five nearest neighbors (Justin, JC, Joey, Lance, Chris), look at how each of them rated the specific movie in question ("Pitch Perfect" in the book's example), and **average their ratings** — the book's worked example lands on 4.2 stars. This averaging-instead-of-voting step is named **regression**, and the book is explicit that classification and regression are "the two basic things you'll do with KNN":
- **Classification** = categorization into a group (a label)
- **Regression** = predicting a response (a continuous number)

**The bakery worked example**: to make regression concrete with more than one feature, the book poses a small-bakery owner trying to predict how many loaves of bread to bake today, given three features: weather quality (1–5 scale), whether it's a weekend/holiday (0 or 1), and whether there's a sports game on (0 or 1). Past days' feature vectors and their actual loaves-sold counts are given as six labeled points (A through F, shown in the figure below). For today's features `(4, 1, 0)` (good-but-not-perfect weather, a weekend, no game) with **k = 4**, the book finds the four nearest of the six past days by that same Euclidean distance formula, and averages their loaves-sold counts to get **218.75 loaves** — the regression prediction. This example is fully reproduced and verified in `Examples/k_nearest_neighbors.py` in this vault.

### 7. Picking good features — the single biggest lever in KNN's accuracy
The book makes a deliberately absurd substitution to drive home a point: what if, instead of rating movie categories, Netflix had users rate pictures of cats? You could still compute distances and find "nearest neighbors" — the algorithm runs fine — but the *recommendations* would be garbage, because cat-picture ratings have nothing to do with movie taste. Likewise, asking users to rate only three near-identical movies (Toy Story, Toy Story 2, Toy Story 3) technically produces a feature vector, but one that captures almost nothing about a user's broader taste. The lesson: **KNN's quality is entirely bottlenecked by feature quality**, not by the algorithm itself. The book names two concrete criteria for picking good features:
- Features that **directly correlate** to the thing you're trying to predict or recommend.
- Features that **don't have a bias** — e.g., only asking users to rate comedy movies tells you nothing about whether they like action movies, silently skewing every "nearest neighbor" result toward comedy-only similarity.

The book poses this as an open design problem rather than a solved one, extending it to both the Netflix case (is a star rating even the right signal, versus, say, actual watch time?) and the bakery case (what's a *good* feature to add — advertising spend? day of week specifically, not just weekend/weekday?) — concluding plainly: "There's no one right answer when it comes to picking good features."

### 8. Introduction to machine learning — KNN as the gateway example
The book pivots from "here's an algorithm" to "here's the field this algorithm belongs to": **machine learning**, framed simply as "making your computer more intelligent." The recommendation system just built is explicitly named as the reader's first working example of machine learning. The chapter then walks through three more machine-learning examples to show KNN's ideas generalizing:

- **OCR (optical character recognition)** — turning a photo of text into machine-readable text (the book cites Google's book-digitization use case). The mechanism given is explicitly KNN-shaped: (1) go through many labeled images of numbers/characters and extract their features (the book mentions lines, points, and curves as the kinds of features OCR systems typically measure); (2) for a new, unlabeled image, extract the same kinds of features and find its nearest neighbors among the labeled set. The book is explicit that this is "the same problem as oranges versus grapefruit" just with more complex feature extraction, and that the same underlying idea extends to speech recognition and face recognition (the book's own example: Facebook automatically tagging people in uploaded photos).
- **Naive Bayes / spam filtering** — introduced as a *different* simple algorithm with a similar flavor (it also starts from "train on labeled data," like a KNN classifier). An email's subject is broken into words, and the probability of each word appearing in spam vs. non-spam email (learned from training data) is used to estimate whether the whole email is spam. The book explicitly connects this back to KNN's own fruit example — Naive Bayes could equally be used to ask "given a fruit that's big and red, what's the probability it's a grapefruit?" — to show the same classification *problem* can be solved by genuinely different algorithms.
- **Predicting the stock market** — given as a cautionary example of where machine learning (and feature selection specifically) gets genuinely hard. The book poses two naive candidate features — "if the stock went up yesterday, it'll go up today" and "stocks always go down in May" — and rejects both as unreliable, concluding bluntly that "there's no guaranteed way to use past numbers to predict future performance," because of how many variables genuinely drive markets. This is the chapter's explicit acknowledgment that picking good features is sometimes a fundamentally hard, unsolved problem, not just a matter of trying harder.

Along the way the book introduces two pieces of standing ML vocabulary that recur across all of these: **feature extraction** (the step of turning a raw thing — an image, an email, a user — into a numeric vector a machine-learning algorithm can actually operate on) and **training** (the step, present in most ML algorithms, where the algorithm is first "taught" using labeled data before it can make predictions on new data).

### 9. A high-level overview of training an ML model
The book closes with a five-step, algorithm-agnostic recipe for building any ML model, illustrated by going back to the Netflix example:

1. **Gather the data.** For Netflix, this was movie ratings submitted by users.
2. **Clean the data.** Remove bad data — the book's own example is users who, annoyed at being prompted to rate movies, rate several movies randomly just to get past the prompt. That noise has to be identified and removed before it corrupts the model.
3. **Extract features from the data.** Turn the cleaned raw data into numeric feature vectors (exactly the recommendations-system feature extraction described above).
4. **Train the model.** Pick a model — the book names KNN, SVMs ("support vector machines"), and neural networks as examples — and train it on roughly **90%** of the available data, holding back the remaining **10%**.
5. **Validate / evaluate the model.** Use the held-back 10% to test the trained model's actual predictions against known, real outcomes. The book's worked illustration: ask the trained model how Priyanka would rate several movies, compare the model's predicted ratings against Priyanka's *actual* ratings (which were deliberately withheld from training), and judge whether the predictions are "pretty close" to reality. This train/held-back-test split, and the comparison step itself, is what the book calls **validating** or **evaluating** the model.

After evaluation, the book introduces **parameter tuning**: if a trained KNN model with k = 5 doesn't perform well enough, you might retrain and re-evaluate with k = 7 (or another value) to see if performance improves — adjusting a model's own internal settings based on evaluation results, then re-evaluating again. Only once training and evaluation are both satisfactory is "a model ready to go."

### 10. Recap
The book's own closing bullets: KNN is used for both classification and regression and works by looking at an item's k-nearest neighbors; classification means categorizing into a group, regression means predicting a numeric response; feature extraction means converting an item (a fruit, a user, an image) into a list of comparable numbers; and picking good features is a critical, non-automatic part of making KNN actually work well.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| K-nearest neighbors (KNN) | Classify or predict a new point by looking at its k closest already-labeled neighbors in feature space |
| Classification | Majority vote among the k nearest neighbors' labels → a category |
| Regression | Average of the k nearest neighbors' values → a number |
| k | The number of neighbors consulted; any positive integer, not fixed at 5 — hence "k", not "five"-nearest neighbors |
| Distance formula (Euclidean) | `sqrt(sum((a_i - b_i)^2))` across all features — the same geometry-class Pythagorean formula, in any number of dimensions |
| Feature | A numeric measurement used to represent and compare items (e.g., size, redness, a movie-category rating) |
| Feature extraction | Turning a raw item (fruit, user, image, email) into a fixed-length numeric vector |
| Vector | ML jargon for an ordered list/array of numbers, e.g. `(2, 2)` or `(3, 4, 4, 1, 4)` |
| Cosine similarity | Compares the *angle* between two vectors instead of straight-line distance; more robust to one user rating everything systematically higher/lower (out of scope in this book) |
| Picking good features | Must correlate directly with the target and avoid hidden bias; the single biggest lever on KNN accuracy |
| Machine learning (book's framing) | "Making your computer more intelligent" via data, features, training, and evaluation — KNN is the chapter's on-ramp example |
| Training | Teaching a model using labeled data before it can predict on new data |
| Validating / evaluating | Testing a trained model's predictions against held-back, known-correct data (book uses a 90/10 split) |
| Parameter tuning | Adjusting a model's settings (e.g., k) and re-evaluating to improve results |
| Limitations the book names | Needs well-chosen, unbiased features; picking k is trial-and-error; can be slow on huge datasets without optimization |

## Explain it simply (the Feynman test)
Imagine it's a kid's first day at a new school, and a teacher has to guess which friend group they'll fit into. The teacher doesn't have a rulebook for this — instead, they look around and ask: "Who are the 3 kids already at this school who are *most similar* to the new kid — same taste in games, similar hobbies, same energy level?" If 2 of those 3 most-similar kids are into skateboarding, the teacher's best guess is the new kid will fit in with the skateboard group too. That's the entire KNN algorithm: don't reason from rules, just look at who's already nearby (most similar) and copy the majority.

Now stretch it to *predicting a number* instead of a group: instead of "which friend group," ask "how many hours a week will this new kid spend on homework?" Look at the 3 most similar existing kids' homework hours — say 4, 5, and 6 hours — and just average them: 5 hours. That's regression — same "find the most similar kids" step, but averaging their numbers instead of voting on their category.

The one thing this whole analogy depends on is **picking the right things to compare on**. If "similarity" were measured by shoe size instead of hobbies and energy level, the teacher's guess would be worthless — the kids with the same shoe size tell you nothing about which friend group fits. That's exactly the book's "picking good features" lesson: the algorithm is trivially simple; getting good results is entirely about measuring the right things.

## First-principles breakdown

**Claim: KNN's accuracy is bottlenecked by feature quality, not by the algorithm's logic — the vote/average step itself can never be "wrong" in isolation, only the space it's voting within.**

1. **Plain statement**: KNN always does exactly what it's told — find the k closest points by a given distance formula, then vote or average. If results are bad, the problem is never "the algorithm miscounted," it's "the feature space put the wrong points close together."
2. **Decomposition into fundamentals**: for KNN to produce a *useful* answer, three independent things must all hold — (a) the chosen **features** must actually correlate with the thing being predicted (the cat-picture-ratings example shows features can be numerically valid and still useless); (b) the **distance metric** must reflect genuine similarity in the context at hand (the Yogi/Pinky rating-scale example in the chapter's own exercise 12.1 shows Euclidean distance can misjudge similarity when raw scales differ, which is exactly why cosine similarity or feature scaling exist as fixes); and (c) **k must be chosen appropriately** for the data's noise level and size (too small k reacts to individual noisy neighbors; too large k dilutes genuine local structure — explored further below).
3. **Empirically grounded vs. merely asserted**: the book doesn't just assert "pick good features matters" — it demonstrates the mechanism with a concrete counterexample (cat pictures as a movie-taste proxy) that's numerically valid (distances compute fine) yet substantively useless, proving the breakdown is about *information content*, not computation.
4. **Rebuild in plain language, independent of the book's framing**: any system that measures "similarity" to make decisions is only as good as the measurement itself. This generalizes past KNN entirely — a hiring process that scores candidates by an irrelevant proxy (say, interview punctuality as a stand-in for job competence) has exactly the same failure mode as rating movies by cat pictures: the *comparison logic* can be flawless while the *inputs* to that comparison are silently disconnected from the real target.
5. **Hidden assumption / boundary this reveals**: the whole approach assumes "things that are numerically close in feature space are actually similar in the way that matters." That assumption quietly breaks down in two of the chapter's own named situations — high-dimensional feature spaces (not explicitly named in this chapter, but implied by "a set of a million numbers," and explored below under curse of dimensionality) and differently-scaled/differently-calibrated raw features (the Yogi/Pinky exercise), both of which distort distance without the algorithm itself ever "failing."

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![Orange vs. grapefruit scatter plot with a mystery fruit and its three nearest neighbors highlighted.](../Grokking%20Algorithms/Images/Ch12-Fig-orange-grapefruit-knn-scatter.png)
*Figure (book, p. 230) — the mystery fruit plotted by (size, color), with an arrow pointing at its spot relative to the orange and grapefruit clusters; its nearest neighbors are grapefruit.*

![Netflix users plotted on a 2D graph by taste similarity, represented as animal-face icons.](../Grokking%20Algorithms/Images/Ch12-Fig-netflix-users-plotted-by-similarity.png)
*Figure (book, p. 232) — every Netflix user plotted so that similar-taste users land close together; this is the same scatter-plot idea as the fruit example, generalized to people.*

![The bakery regression example's six labeled past days (A-F) with their feature vectors and loaves-sold counts.](../Grokking%20Algorithms/Images/Ch12-Fig-bakery-regression-features-table.png)
*Figure (book, p. 239) — six past days' (weather, weekend?, game-on?) feature vectors and actual loaves sold, used to predict today's loaves via k=4 regression.*

```mermaid
flowchart TD
    Start(["New point with features (x1, x2, ..., xn)"]) --> Dist["Compute distance to every labeled training point<br/>dist = sqrt(sum((a_i - b_i)^2))"]
    Dist --> Sort["Sort all training points by distance, ascending"]
    Sort --> PickK["Take the k closest points"]
    PickK --> Branch{"Classification or regression?"}
    Branch -- Classification --> Vote["Majority vote among the k neighbors' labels"]
    Branch -- Regression --> Avg["Average the k neighbors' numeric values"]
    Vote --> Out1(["Predicted category"])
    Avg --> Out2(["Predicted number"])
```

```mermaid
flowchart LR
    subgraph Features["Feature space (size, color)"]
    direction LR
    O1(("O")) --- O2(("O")) --- O3(("O"))
    M(("? mystery<br/>fruit"))
    G1(("G")) --- G2(("G")) --- G3(("G"))
    end
    M -. "k=3 nearest" .-> G1
    M -. "k=3 nearest" .-> G2
    M -. "k=3 nearest" .-> G3
    style M fill:#f5e6b8
    style G1 fill:#f3cda0
    style G2 fill:#f3cda0
    style G3 fill:#f3cda0
    style O1 fill:#cdeccd
    style O2 fill:#cdeccd
    style O3 fill:#cdeccd
```

## Worked example — built directly in your vault
Built a runnable Python demo at `Examples/k_nearest_neighbors.py` implementing both the classification path (oranges vs. grapefruit, Euclidean distance + majority vote) and the regression path (the bakery loaves example, Euclidean distance + averaging), each with hand-computed correctness `assert`s:

```python
# Examples/k_nearest_neighbors.py (excerpt)
import math

def euclidean_distance(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))

def knn_classify(training_data, query_point, k):
    distances = [(euclidean_distance(f, query_point), label) for f, label in training_data]
    distances.sort(key=lambda pair: pair[0])
    k_nearest_labels = [label for _, label in distances[:k]]
    votes = {}
    for label in k_nearest_labels:
        votes[label] = votes.get(label, 0) + 1
    return max(votes, key=votes.get)

def knn_regress(training_data, query_point, k):
    distances = [(euclidean_distance(f, query_point), value) for f, value in training_data]
    distances.sort(key=lambda pair: pair[0])
    k_nearest_values = [value for _, value in distances[:k]]
    return sum(k_nearest_values) / len(k_nearest_values)
```

Running `python3 Examples/k_nearest_neighbors.py` prints:
```
Classification check passed: mystery fruit at (6, 7) -> grapefruit
Regression check passed: predicted loaves for today = 218.75
All boundary checks passed.
```
The regression result (**218.75 loaves**) reproduces the book's own worked bakery answer exactly, confirming the hand implementation matches the text's arithmetic. The classification check confirms a mystery fruit placed just outside the grapefruit cluster is correctly voted "grapefruit" by its 3 nearest neighbors, mirroring the book's own figure.

## Real-world implementation guide
Concrete steps for applying KNN (or deciding not to) in real code:
1. **Before reaching for KNN, define your features explicitly and justify each one.** Per the chapter's own cat-picture-ratings cautionary example, a feature that's numerically valid but substantively irrelevant will quietly produce confident-looking garbage. Write down, for each feature, *why* it should correlate with what you're predicting.
2. **Always scale/normalize features before computing distances**, unless every feature is already on a comparable, meaningful scale. A feature measured in thousands (e.g., income) will silently dominate a Euclidean distance calculation over a feature measured in single digits (e.g., a 1–5 rating), even if the smaller-scale feature is more predictive. (See "Deeper commentary" below for a worked numeric example of this exact failure.)
3. **Pick k deliberately, not arbitrarily.** Use an odd number for binary classification specifically to avoid tie votes. Start near `k ≈ sqrt(n)` as a rough heuristic, then tune via cross-validation — try a range of k values and measure actual validation accuracy/error rather than guessing once.
4. **For true one-off lookups or tiny datasets**, the book's own brute-force "compute distance to everyone, sort, take top k" approach is fine. For large, repeatedly-queried datasets, plan to reach for an actual nearest-neighbor data structure (`scipy.spatial.cKDTree`, `sklearn.neighbors.KNeighborsClassifier`/`KNeighborsRegressor`, or approximate-NN libraries like FAISS/Annoy) rather than hand-rolling an O(n)-per-query scan in production.
5. **Budget for the train/validate split explicitly.** Hold back a genuine test set (the book's 90/10 split is a reasonable default) and resist the temptation to evaluate a model only on the data it was trained on — that measures memorization, not generalization.
6. **Revisit feature choices whenever accuracy plateaus**, rather than only tuning k. The chapter's own framing — "there's no one right answer when it comes to picking good features" — means feature engineering, not just hyperparameter tuning, is usually the highest-leverage place to improve a KNN model.

Checklist for this week:
- [ ] Run `Examples/k_nearest_neighbors.py` in this vault and modify the mystery-fruit coordinates to a point genuinely ambiguous between the two clusters — observe how the k=3 vote changes as you nudge it.
- [ ] Pick any small, real dataset you have lying around (even a spreadsheet) and name, in writing, which of its columns would make good KNN features and which would be "cat pictures" (numerically fine, substantively useless).
- [ ] Try re-running the bakery regression example with k=2 and k=6 instead of k=4, and note how the predicted loaves count shifts — a hands-on feel for the "too small k is noisy, too large k smooths away local structure" tradeoff.

## What the source doesn't tell you — community perspective (2025–2026)
- **The curse of dimensionality is the single biggest practical limitation the chapter doesn't name explicitly.** Wikipedia's own KNN article states it plainly: "the curse of dimensionality in the k-NN context basically means that Euclidean distance is unhelpful in high dimensions because all vectors are almost equidistant to the search query vector," and recommends dimension reduction (PCA, LDA) before running KNN once there are more than roughly 10 features. The book's own "a set of a million numbers" aside (about the distance formula generalizing to any dimension) is mathematically true but glosses over the fact that *the formula still working* doesn't mean *the results stay meaningful* at high dimensionality. ([en.wikipedia.org/wiki/K-nearest_neighbors_algorithm](https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm))
- **"Pick k via trial and error" is true but underspecified — the standard practical method is cross-validation, not guessing.** A 2026 GeeksforGeeks guide lays out the concrete recipe the book skips: sweep a range of k values (commonly 1–30), measure validation error/accuracy for each, and pick the k where error stabilizes near its minimum before beginning to climb again from oversmoothing. The same source reiterates the book's "odd k avoids ties" advice but frames it as one small piece of a broader, measured tuning process rather than a rule of thumb applied in isolation. ([geeksforgeeks.org/machine-learning/how-to-find-the-optimal-value-of-k-in-knn](https://www.geeksforgeeks.org/machine-learning/how-to-find-the-optimal-value-of-k-in-knn/))
- **Feature scaling isn't a nice-to-have for KNN — unscaled features can silently flip a prediction.** A 2026 write-up on feature-scaling failures gives a concrete, numeric illustration directly relevant to this chapter's Netflix/bakery-style examples: comparing customers by (account balance ~9,000) and (login count ~17) in *raw* units, one customer is computed as "closest" to a churned customer and predicted to churn; after min-max scaling both features into comparable ranges, the *same three customers* compute as closest to a retained customer instead, and the prediction flips entirely. The takeaway directly extends the chapter's own Yogi/Pinky exercise (different rating scales distorting distance): the fix for "same taste, different scale" that exercise gestures at (12.1) is exactly feature scaling. ([mathisimple.com — feature-scaling-standardization-failures](https://www.mathisimple.com/machine-learning/articles/feature-scaling-standardization-failures))

## Deeper commentary — how this applies to your setup specifically
The chapter's bakery and Netflix examples both use small, hand-friendly feature vectors where every number sits in a similar range (1–5 ratings, 0/1 flags), which quietly hides one of KNN's most common real-world failure modes: **features on wildly different numeric scales dominating the distance calculation**. Concretely, if you added a fourth bakery feature — say, "dollars spent on advertising that week," which might range into the hundreds — a straight Euclidean distance would be almost entirely determined by that one large-scale feature, with weather/weekend/game-on becoming numerically irrelevant even if they're actually more predictive of loaves sold. This is precisely why real KNN implementations (scikit-learn's `KNeighborsClassifier`/`KNeighborsRegressor` included) are almost always paired with a `StandardScaler` or `MinMaxScaler` step beforehand — something this chapter's clean, same-scale toy examples never force you to confront, but that you will hit on literally the first real dataset you touch.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before building any KNN system, write down explicitly which features you're comparing on and why each one should correlate with the target — don't let "numerically valid" stand in for "actually useful."
- [ ] Scale/normalize features before computing distances unless you've explicitly verified every feature is already on a comparable, meaningful scale.
- [ ] Choose k via a measured sweep (try several values, check validation accuracy/error) rather than guessing once — and default to an odd k for binary classification to avoid tie votes.
- [ ] Remember KNN gives you two outputs depending on what you need: classification (vote → a category) or regression (average → a number) — same neighbor-finding step underneath both.
- [ ] For anything beyond a small, one-off dataset, reach for an existing library implementation (`scikit-learn`, `scipy.spatial`) rather than hand-rolling the O(n)-per-query brute-force scan in production.

## Questions / things to decide for your own vault
- Do you want a forward-looking stub note on the curse of dimensionality and feature-scaling pitfalls (surfaced above only in the community-perspective section) built out as its own standalone note now, or deferred until a later ML-adjacent chapter/source gives it fuller treatment?
- The book explicitly puts cosine similarity "out of scope" — do you want a short supplementary note deriving/explaining cosine similarity now (since it's directly relevant to the Yogi/Pinky exercise this chapter poses), or is flagging it here in the quotes/community-perspective sections sufficient for now?

## Practice
- Exercises: [[Chapter 12 - Exercises]] · Answers: [[Chapter 12 - Exercises - Answers]]
- Quiz: [[Chapter 12 - Quiz]] · Answers: [[Chapter 12 - Quiz - Answers]]
- First-principles assignments: [[Chapter 12 - First-Principles Assignments]] · Answers: [[Chapter 12 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch12` — see [[Grokking Algorithms - Flashcards]]

## Sources (external, beyond the original material)
- [K-nearest neighbors algorithm — Dimension reduction (Wikipedia)](https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm) — explains why Euclidean distance becomes unhelpful in high dimensions and recommends PCA/LDA dimension reduction before running KNN on more than ~10 features.
- [How to Find The Optimal Value of K in KNN (GeeksforGeeks, 2026)](https://www.geeksforgeeks.org/machine-learning/how-to-find-the-optimal-value-of-k-in-knn/) — lays out the cross-validation sweep used in practice to pick k, beyond the book's "trial and error" framing.
- [Three Cases Where the Same Data Gives Opposite Results — feature scaling failures (MathIsimple, 2026)](https://www.mathisimple.com/machine-learning/articles/feature-scaling-standardization-failures) — concrete numeric example of unscaled vs. scaled features flipping a KNN-style nearest-neighbor prediction entirely.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises") holds this chapter's three embedded exercise answers (12.1–12.3) rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book the way some more academic texts have. No numbered footnote markers appear in this chapter's own text.

## Claude's pick — what I'd flag as most important
- **"The algorithm is simple; the features are everything"** is the single most transferable idea in this chapter — it applies to virtually every distance-based or similarity-based system you'll ever build, well beyond KNN specifically.
- **The Yogi/Pinky exercise (12.1) is a sharper lesson than it looks** — it's quietly teaching feature scaling and normalization before the book ever uses those words, by exposing exactly the failure mode those techniques exist to fix.
- **The five-step "gather → clean → extract features → train → evaluate" recipe** at the chapter's end is worth remembering as a checklist independent of KNN — it's the same shape every supervised ML project takes, regardless of which model (KNN, SVM, neural network) sits in the "train" step.

## Related
- Previous: [[Chapter 11 - Dynamic Programming]]
- Next: [[Chapter 13 - Where to Go Next]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
