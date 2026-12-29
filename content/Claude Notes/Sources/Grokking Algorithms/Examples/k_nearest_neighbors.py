# Examples/k_nearest_neighbors.py
# shortcut: brute-force O(n) distance scan per query, no kd-tree/ball-tree; fine for the
# book's small hand-crafted datasets, upgrade to scipy.spatial.cKDTree or sklearn for large n.
"""
K-Nearest Neighbors (KNN) — classification and regression.

Mirrors Chapter 12 of "Grokking Algorithms, 2nd Edition":
- Classification: oranges vs. grapefruit, by (size, color) features, majority vote among
  the k nearest plotted neighbors.
- Regression: the bakery loaves-to-bake example, by averaging the k nearest neighbors'
  target values instead of voting.

Both use the plain Euclidean (Pythagorean) distance formula, exactly as the book does:
    distance(a, b) = sqrt(sum((a_i - b_i) ** 2 for each feature i))
"""

import math


def euclidean_distance(a, b):
    """Straight-line distance between two equal-length feature vectors."""
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def knn_classify(training_data, query_point, k):
    """
    training_data: list of (features_tuple, label) pairs.
    query_point: features_tuple to classify.
    k: number of nearest neighbors to consult (use an odd number for 2-class problems
       to avoid tie votes).
    Returns the majority-vote label among the k nearest neighbors.
    """
    if k > len(training_data):
        raise ValueError("k cannot exceed the number of training points")

    distances = [
        (euclidean_distance(features, query_point), label)
        for features, label in training_data
    ]
    distances.sort(key=lambda pair: pair[0])
    k_nearest_labels = [label for _, label in distances[:k]]

    votes = {}
    for label in k_nearest_labels:
        votes[label] = votes.get(label, 0) + 1
    # Majority vote; Python's max with a stable dict preserves first-seen order on ties,
    # which is the same "default to one side" tie-break the book's k=odd advice avoids.
    return max(votes, key=votes.get)


def knn_regress(training_data, query_point, k):
    """
    training_data: list of (features_tuple, numeric_value) pairs.
    query_point: features_tuple to predict a value for.
    k: number of nearest neighbors to average.
    Returns the average of the k nearest neighbors' numeric values (regression, not voting).
    """
    if k > len(training_data):
        raise ValueError("k cannot exceed the number of training points")

    distances = [
        (euclidean_distance(features, query_point), value)
        for features, value in training_data
    ]
    distances.sort(key=lambda pair: pair[0])
    k_nearest_values = [value for _, value in distances[:k]]
    return sum(k_nearest_values) / len(k_nearest_values)


if __name__ == "__main__":
    # --- Classification: oranges (0) vs. grapefruit (1) by (size, redness), 1-10 scale ---
    # Hand-crafted small cluster mirroring the book's scatter plot: oranges small/less-red,
    # grapefruit big/redder.
    fruit_training = [
        ((2, 2), "orange"),
        ((3, 2), "orange"),
        ((2, 3), "orange"),
        ((3, 4), "orange"),
        ((2, 4), "orange"),
        ((3, 3), "orange"),
        ((8, 8), "grapefruit"),
        ((9, 8), "grapefruit"),
        ((8, 9), "grapefruit"),
        ((9, 9), "grapefruit"),
        ((8, 7), "grapefruit"),
        ((9, 7), "grapefruit"),
    ]

    # Mystery fruit sits just left of the grapefruit cluster, matching the book's figure.
    mystery_fruit = (6, 7)

    # Hand-computed check: the 3 nearest neighbors to (6, 7) are grapefruit points
    # (8, 7) [dist=2.0], (8, 8) [dist=2.24], (8, 9) [dist=2.83] -- all 3 of the closest
    # points are grapefruit, so k=3 majority vote must be "grapefruit".
    assert knn_classify(fruit_training, mystery_fruit, k=3) == "grapefruit"

    # Boundary / sanity check: a point deep in orange territory must classify as orange.
    assert knn_classify(fruit_training, (2, 2.5), k=3) == "orange"

    print("Classification check passed: mystery fruit at (6, 7) -> grapefruit")

    # --- Regression: bakery loaves-to-bake, by (weather 1-5, is_weekend 0/1, game_on 0/1) ---
    # Reproduces the book's own worked table (p. 239): points A, B, C, D, E, F with known
    # past loaves-sold counts, querying (4, 1, 0) with k=4.
    bakery_training = [
        ((5, 1, 0), 300),  # A
        ((3, 1, 1), 225),  # B
        ((1, 1, 0), 75),   # C
        ((4, 0, 1), 200),  # D
        ((4, 0, 0), 150),  # E
        ((2, 0, 0), 50),   # F
    ]
    today = (4, 1, 0)

    # Hand-computed distances from (4,1,0): A=1.0, B=1.41, C=3.0, D=1.41, E=1.0, F=2.24
    # -> 4 nearest are A, B, D, E (ties at distance broken by original list order), whose
    # average is (300 + 225 + 200 + 150) / 4 = 218.75, matching the book's own answer exactly.
    predicted_loaves = knn_regress(bakery_training, today, k=4)
    assert math.isclose(predicted_loaves, 218.75), predicted_loaves

    print(f"Regression check passed: predicted loaves for today = {predicted_loaves}")

    # --- Boundary cases ---
    assert math.isclose(euclidean_distance((0, 0), (0, 0)), 0.0)  # identical points
    try:
        knn_classify(fruit_training, (5, 5), k=999)  # k larger than dataset
        raise AssertionError("expected ValueError for k > len(training_data)")
    except ValueError:
        pass

    print("All boundary checks passed.")
