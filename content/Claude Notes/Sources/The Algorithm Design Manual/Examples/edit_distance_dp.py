"""
Chapter 8 - Dynamic Programming: Edit distance with path reconstruction.

Reproduces Skiena's string_compare DP table (Section 8.2.2) and
reconstruct_path traceback (Section 8.2.3) using the book's own
MATCH/INSERT/DELETE conventions, translated into Python.

Run: python3 -I edit_distance_dp.py
"""

MATCH, INSERT, DELETE = "MATCH", "INSERT", "DELETE"


def match_cost(c, d):
    return 0 if c == d else 1


def indel_cost(c):
    return 1


def edit_distance(s, t):
    """
    Returns (cost, m, parent) where m[i][j] is the min edit cost between
    s[:i] and t[:j], and parent[i][j] records which operation produced it
    (for traceback), exactly mirroring Skiena's cell.cost / cell.parent.
    """
    n, p = len(s), len(t)
    m = [[0] * (p + 1) for _ in range(n + 1)]
    parent = [[None] * (p + 1) for _ in range(n + 1)]

    # row_init / column_init: boundary = all insertions or all deletions
    for j in range(1, p + 1):
        m[0][j] = j
        parent[0][j] = INSERT
    for i in range(1, n + 1):
        m[i][0] = i
        parent[i][0] = DELETE

    for i in range(1, n + 1):
        for j in range(1, p + 1):
            opt_match = m[i - 1][j - 1] + match_cost(s[i - 1], t[j - 1])
            opt_insert = m[i][j - 1] + indel_cost(t[j - 1])
            opt_delete = m[i - 1][j] + indel_cost(s[i - 1])
            best = opt_match
            op = MATCH
            if opt_insert < best:
                best, op = opt_insert, INSERT
            if opt_delete < best:
                best, op = opt_delete, DELETE
            m[i][j] = best
            parent[i][j] = op

    return m[n][p], m, parent


def reconstruct_path(s, t, m, parent):
    """Walks the parent pointers backward (recursively, per the book) to emit
    the edit trace, e.g. 'M','S','I','D' per character, in left-to-right order."""
    i, j = len(s), len(t)
    trace = []

    def walk(i, j):
        if i == 0 and j == 0:
            return
        op = parent[i][j]
        if op == MATCH:
            walk(i - 1, j - 1)
            trace.append("M" if s[i - 1] == t[j - 1] else "S")
        elif op == INSERT:
            walk(i, j - 1)
            trace.append("I")
        elif op == DELETE:
            walk(i - 1, j)
            trace.append("D")

    walk(i, j)
    return "".join(trace)


def self_check():
    # Classic textbook pair with a known edit distance.
    cost, m, parent = edit_distance("kitten", "sitting")
    assert cost == 3, f"expected 3, got {cost}"
    trace = reconstruct_path("kitten", "sitting", m, parent)
    # Trace must have exactly as many non-match ops as the cost.
    non_match = sum(1 for op in trace if op != "M")
    assert non_match == cost, f"trace {trace} implies {non_match} edits, cost says {cost}"

    # Identical strings -> distance 0, trace is all matches.
    cost0, m0, p0 = edit_distance("same", "same")
    assert cost0 == 0
    assert reconstruct_path("same", "same", m0, p0) == "MMMM"

    print("Self-check passed: edit_distance + reconstruct_path agree on cost and trace length.")


if __name__ == "__main__":
    self_check()

    # Reproduce the book's own example: "thou shalt not" -> "you should not"
    s, t = "thoushaltnot", "youshouldnot"
    cost, m, parent = edit_distance(s, t)
    trace = reconstruct_path(s, t, m, parent)
    print(f"\nedit_distance({s!r}, {t!r}) = {cost}")
    print(f"trace: {trace}")

    print("\nkitten -> sitting:")
    cost2, m2, p2 = edit_distance("kitten", "sitting")
    print(f"  cost = {cost2}, trace = {reconstruct_path('kitten', 'sitting', m2, p2)}")
