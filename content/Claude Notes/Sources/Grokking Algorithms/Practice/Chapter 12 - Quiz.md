---
title: "Chapter 12 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 12 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 12 - K-Nearest Neighbors]]. No answers here — see [[Chapter 12 - Quiz - Answers]].

## Medium

**M1.** In the orange-vs-grapefruit example, how does KNN classify a new, unlabeled fruit?
A. By computing the average size and color of every known fruit
B. By majority vote among its k closest already-labeled neighbors on the feature graph
C. By checking whether its size exceeds a fixed threshold
D. By sorting all fruit alphabetically and picking the middle one

**M2.** Why is the algorithm called "k-nearest neighbors" rather than "five-nearest neighbors"?
A. Because five neighbors is mathematically proven to be optimal
B. Because k can be any positive integer the user chooses — 5 is just the number used in one particular example
C. Because "k" stands for a hidden constant that is always 5 in practice
D. Because the algorithm only works when k is a prime number

**M3.** What is the distance formula KNN uses to measure how close two feature vectors are?
A. The sum of the absolute differences between each feature
B. The Euclidean/Pythagorean distance: the square root of the sum of squared differences across features
C. The number of features the two vectors have in common
D. The product of all feature values

**M4.** According to the chapter, what is the key difference between classification and regression when using KNN?
A. Classification uses Euclidean distance; regression uses a different distance formula entirely
B. Classification takes a majority vote among the k neighbors' labels; regression averages the k neighbors' numeric values
C. Classification only works with 2 features; regression works with any number of features
D. Classification requires training data; regression does not

**M5.** In the bakery regression example, what does the book do with the k nearest neighbors' past loaves-sold counts to produce today's prediction?
A. Takes the single closest day's count
B. Takes the average of the k nearest days' counts
C. Takes the highest of the k nearest days' counts
D. Multiplies all k nearest days' counts together

## Hard

**H1.** The book's exercise 12.1 describes two users, Yogi and Pinky, who have genuinely identical taste but different rating generosity (Yogi rates any liked movie a 5; Pinky reserves 5s only for her favorites). Why does plain Euclidean distance compute them as far apart despite their similar taste?
A. Euclidean distance cannot be computed on rating data at all
B. The distance formula directly measures the raw numeric gap between their ratings, which is large here even though their *relative* preferences across movies match
C. Euclidean distance only works for exactly two features
D. Yogi and Pinky must have rated completely different movies

**H2.** What specific problem does cosine similarity address better than plain Euclidean distance, according to the chapter?
A. It eliminates the need for feature extraction entirely
B. It makes KNN run in less time for very large datasets
C. It compares the angle between two vectors rather than their straight-line distance, making it more robust to one user consistently rating everything somewhat higher or lower than another
D. It only works for classification, never for regression

**H3.** Why does the chapter say that asking users to rate only pictures of cats (instead of movie categories) would produce a "worse recommendations engine," even though the distance formula still computes without error?
A. Cat pictures cannot be converted into numeric feature vectors
B. The features would be numerically valid but substantively unrelated to the thing being predicted (movie taste), so "nearest neighbors" by cat-picture-rating similarity wouldn't reflect genuine taste similarity
C. KNN cannot process image-based features of any kind
D. Cat pictures would require a different value of k than movie ratings

**H4.** In the five-step ML training overview (gather, clean, extract features, train, evaluate), what is the purpose of the "clean the data" step, per the book's own example?
A. To convert all features into vectors
B. To remove bad or unreliable data, such as users who rate movies randomly just to skip past a ratings prompt
C. To pick the right value of k
D. To split the data into a 90/10 train/test split

**H5.** A KNN model is trained with k=5 and evaluated, then retrained and re-evaluated with k=7 to see if results improve. What does the book call this process?
A. Feature extraction
B. Regression
C. Parameter tuning
D. Cross-validation

## Very Hard

**V1.** The chapter states that KNN's distance formula "could have a set of a million numbers and still use the same old distance formula." A community source (Wikipedia) on the curse of dimensionality adds an important caveat this chapter doesn't state explicitly. What is that caveat?
A. The distance formula becomes mathematically undefined above 100 dimensions
B. In high-dimensional feature spaces, Euclidean distances between points tend to become nearly equal to each other, making "nearest neighbor" comparisons far less meaningful even though the formula still computes a valid number
C. KNN cannot be implemented in any programming language above 10 dimensions
D. The formula requires exponentially more memory per dimension, making it computationally impossible past a few dimensions

**V2.** Based on the chapter's own bias-variance framing (small k = noisy/overfits, large k = oversmoothed/underfits) combined with general KNN practice, which statement best describes k=1 vs. k=n (n = total training points) as two extremes?
A. k=1 has the lowest possible variance; k=n has the highest possible variance
B. k=1 fits individual training points almost perfectly (high variance, low bias); k=n always predicts the same global average/majority regardless of the query point (low variance, high bias)
C. k=1 and k=n always produce identical predictions for any dataset
D. k=1 is only valid for regression; k=n is only valid for classification

**V3.** A support-ticket urgency classifier uses two raw features: ticket length in characters (range ~10–5,000) and exclamation-mark count (range 0–10), with no scaling applied. What is the most likely practical consequence, and why?
A. No consequence — Euclidean distance automatically adjusts for differing feature ranges
B. The classifier will effectively ignore the exclamation-mark feature, because its small numeric range contributes negligibly to squared-distance sums dominated by the much larger ticket-length values
C. The classifier will throw a runtime error, since KNN requires all features to share the same numeric range
D. The classifier will weight exclamation marks more heavily, since they are integers rather than continuous values

**V4.** The book's bakery example uses k=4 and gets a prediction of 218.75 loaves by averaging the four nearest days (300, 150, 225, 200 loaves). If instead k=2 had been used (averaging only the two nearest days, 300 and 150), which statement correctly describes the relationship between the two predictions and their sensitivity to outliers?
A. Both predictions are identical because k does not affect a regression average
B. The k=2 prediction (225) is more sensitive to either of its two inputs being an outlier than the k=4 prediction (218.75), since each included point carries proportionally more weight in a smaller average
C. The k=4 prediction is always closer to the true value than any other k, regardless of the data
D. Increasing k always increases the predicted value in a regression context

**V5.** Why does the chapter frame Naive Bayes (used for spam filtering) as solving "the same problem" as the oranges-vs-grapefruit classification, despite being a different algorithm from KNN?
A. Naive Bayes and KNN are mathematically identical algorithms with different names
B. Both are classification problems — categorizing a new, unlabeled item (an email, a fruit) into a group based on patterns learned from labeled training data — even though the two algorithms compute their answers in entirely different ways (word-probability statistics vs. nearest-neighbor voting)
C. Naive Bayes is simply KNN with k fixed at 1
D. Both algorithms require exactly the same features to function
