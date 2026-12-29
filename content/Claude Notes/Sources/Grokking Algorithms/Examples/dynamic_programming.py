# Examples/dynamic_programming.py
# Reproduces the book's own chapter 11 dynamic-programming grids:
#   1) 0/1 knapsack grid-fill (guitar/stereo/laptop, 4 lb capacity)
#   2) longest common substring / longest common subsequence grid-fill
# shortcut: demo only, no input validation on malformed weights/values lists.


def knapsack(weights, values, capacity):
    """Book's exact 0/1 knapsack DP grid (chapter 11, "The knapsack problem
    (revisited)"). Rows = items, columns = capacities 0..capacity.

    grid[i][c] = max value achievable using only the first i items,
    with knapsack capacity c.

    Formula for each cell (book's own, revealed after the walkthrough):
        without_item = grid[i-1][c]
        with_item    = values[i-1] + grid[i-1][c - weights[i-1]]  (if it fits)
        grid[i][c]   = max(without_item, with_item)

    Returns (best_value, grid, chosen_items).
    """
    n = len(weights)
    grid = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            without_item = grid[i - 1][c]
            if w <= c:
                with_item = v + grid[i - 1][c - w]
                grid[i][c] = max(without_item, with_item)
            else:
                grid[i][c] = without_item

    # Walk the grid backward to recover which items were actually taken
    # (the book doesn't do this step explicitly, but it falls directly out
    # of the same grid: a cell differs from the one above it iff this row's
    # item was taken).
    chosen = []
    c = capacity
    for i in range(n, 0, -1):
        if grid[i][c] != grid[i - 1][c]:
            chosen.append(i - 1)
            c -= weights[i - 1]
    chosen.reverse()

    return grid[n][capacity], grid, chosen


def longest_common_grid(word_a, word_b, allow_gaps):
    """Book's longest-common-substring (allow_gaps=False) and
    longest-common-subsequence (allow_gaps=True) DP grids (chapter 11,
    "Longest common substring" / "Longest common subsequence").

    cell[i][j] compares word_a[:i] against word_b[:j].
      - letters match:    cell[i][j] = cell[i-1][j-1] + 1          (both variants)
      - letters mismatch, substring:   cell[i][j] = 0               (hard reset)
      - letters mismatch, subsequence: cell[i][j] = max(cell[i-1][j], cell[i][j-1])

    Returns (best_length, grid). For substring, best_length is the max
    value anywhere in the grid (the book is explicit the answer isn't
    necessarily in the last cell); for subsequence, it's the last cell.
    """
    m, n = len(word_a), len(word_b)
    grid = [[0] * (n + 1) for _ in range(m + 1)]
    best = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word_a[i - 1] == word_b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
            elif allow_gaps:
                grid[i][j] = max(grid[i - 1][j], grid[i][j - 1])
            else:
                grid[i][j] = 0
            best = max(best, grid[i][j])

    return (grid[m][n] if allow_gaps else best), grid


if __name__ == "__main__":
    # --- Knapsack: book's own guitar/stereo/laptop/4lb example ---
    # guitar $1500/1lb, stereo $3000/4lb, laptop $2000/3lb
    best_value, grid, chosen = knapsack(
        weights=[1, 4, 3], values=[1500, 3000, 2000], capacity=4
    )
    assert best_value == 3500, f"expected $3500, got {best_value}"
    assert chosen == [0, 2], f"expected guitar(0)+laptop(2), got {chosen}"  # guitar + laptop
    # book's own intermediate checkpoint: after guitar+stereo rows only, 4lb max is $3000
    assert grid[2][4] == 3000

    # Exercise 11.1 sanity check: adding a $2000/1lb iPhone should raise the
    # 4lb max to $4000 (book's own FAQ answer).
    best_with_iphone, _, _ = knapsack(
        weights=[1, 4, 3, 1], values=[1500, 3000, 2000, 2000], capacity=4
    )
    assert best_with_iphone == 4000, f"expected $4000, got {best_with_iphone}"

    # --- Longest common substring: book's own hish vs. fish / vista ---
    hish_fish_len, _ = longest_common_grid("hish", "fish", allow_gaps=False)
    assert hish_fish_len == 3, f"expected 3 ('ish'), got {hish_fish_len}"
    hish_vista_len, _ = longest_common_grid("hish", "vista", allow_gaps=False)
    assert hish_vista_len == 2, f"expected 2 ('is'), got {hish_vista_len}"

    # --- Longest common subsequence: book's own fish vs. fosh / fort ---
    fish_fosh_len, _ = longest_common_grid("fish", "fosh", allow_gaps=True)
    assert fish_fosh_len == 3, f"expected 3 ('fsh'), got {fish_fosh_len}"

    print("All dynamic_programming.py checks passed.")
