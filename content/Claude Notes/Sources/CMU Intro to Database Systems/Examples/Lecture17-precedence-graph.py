"""
Lecture 17 - Concurrency Control Theory
Worked example: build a precedence (dependency) graph from a schedule of
transaction read/write operations, and test it for cycles to determine
conflict serializability.

Model (matches the lecture's abstract read/write-on-objects notation, Section 4
of the note): a schedule is an ordered list of (transaction_id, op, object)
tuples, where op is "R" (read) or "W" (write). Two operations CONFLICT if they
are in different transactions, touch the same object, and at least one is a
write. For every conflicting pair where the earlier operation's transaction is
Ti and the later operation's transaction is Tj (Ti != Tj), draw a directed
edge Ti -> Tj in the precedence graph.

If the resulting graph has no cycle, the schedule is conflict serializable,
and a topological sort recovers a valid equivalent serial order. If it has a
cycle, the schedule is NOT conflict serializable.
"""

from collections import defaultdict
from itertools import combinations


def conflicts(op1, op2):
    """Two (txn, op, obj) operations conflict iff different txns, same
    object, and at least one is a write."""
    t1, rw1, obj1 = op1
    t2, rw2, obj2 = op2
    if t1 == t2 or obj1 != obj2:
        return False
    return rw1 == "W" or rw2 == "W"


def build_precedence_graph(schedule):
    """schedule: list of (txn_id, op, obj) tuples in execution order.
    Returns (nodes, edges) where edges is a set of (Ti, Tj) directed pairs."""
    nodes = sorted({t for t, _, _ in schedule})
    edges = set()
    for i, op_i in enumerate(schedule):
        for op_j in schedule[i + 1:]:
            if conflicts(op_i, op_j):
                ti, tj = op_i[0], op_j[0]
                edges.add((ti, tj))
    return nodes, edges


def has_cycle(nodes, edges):
    """DFS-based cycle detection on the directed graph (nodes, edges)."""
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in nodes}

    def dfs(u):
        color[u] = GRAY
        for v in adj[u]:
            if color[v] == GRAY:
                return True
            if color[v] == WHITE and dfs(v):
                return True
        color[u] = BLACK
        return False

    return any(color[n] == WHITE and dfs(n) for n in nodes)


def topological_order(nodes, edges):
    """Returns a valid serial order consistent with edges, or None if cyclic."""
    if has_cycle(nodes, edges):
        return None
    adj = defaultdict(list)
    indeg = {n: 0 for n in nodes}
    for a, b in edges:
        adj[a].append(b)
        indeg[b] += 1
    queue = sorted([n for n in nodes if indeg[n] == 0])
    order = []
    while queue:
        n = queue.pop(0)
        order.append(n)
        for m in sorted(adj[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                queue.append(m)
    return order


def describe(schedule, label):
    nodes, edges = build_precedence_graph(schedule)
    cyclic = has_cycle(nodes, edges)
    print(f"--- {label} ---")
    print(f"Transactions: {nodes}")
    print(f"Precedence edges: {sorted(edges)}")
    if cyclic:
        print("Result: CYCLE DETECTED -> schedule is NOT conflict serializable.")
    else:
        order = topological_order(nodes, edges)
        print(f"Result: acyclic -> conflict serializable, equivalent to serial order {order}")
    print()
    return cyclic, (None if cyclic else topological_order(nodes, edges))


if __name__ == "__main__":
    # --- Example 1: the lecture's 3-transaction ACYCLIC case (Section 10) ---
    # T1: R(A), W(A), R(B), W(B)
    # T2: W(A)
    # T3: R(A), W(A), R(B), W(B)
    # Conflicts derived in the lecture: T1->T3 (R(A)/W(A) and W(A)/R(A)),
    # T1->T3 (W(A)/W(A)), T2->T3 (W(B)/R(B)), T2->T1 (W(B)/W(B))
    # Recovered equivalent serial order: T2 -> T1 -> T3
    schedule_1 = [
        ("T2", "W", "A"),
        ("T1", "R", "A"),
        ("T1", "W", "A"),
        ("T3", "R", "A"),
        ("T3", "W", "A"),
        ("T2", "W", "B"),
        ("T1", "R", "B"),
        ("T1", "W", "B"),
        ("T3", "R", "B"),
        ("T3", "W", "B"),
    ]
    cyclic_1, order_1 = describe(schedule_1, "Example 1: three-transaction schedule")
    assert cyclic_1 is False, "Example 1 should be acyclic per the lecture's own worked trace"
    assert order_1 == ["T2", "T1", "T3"], f"Expected serial order T2,T1,T3 but got {order_1}"

    # --- Example 2: the lecture's 2-transaction CYCLIC case (Section 10) ---
    # T1: R(A), W(A), R(B), W(B)
    # T2: R(A), W(A), R(B), W(B)
    # T1's W(A) precedes T2's R(A) -> edge T1->T2
    # T2's W(B) precedes T1's R(B) -> edge T2->T1
    # This is a 2-cycle: not conflict serializable.
    schedule_2 = [
        ("T1", "R", "A"),
        ("T1", "W", "A"),
        ("T2", "R", "A"),
        ("T2", "W", "A"),
        ("T2", "R", "B"),
        ("T2", "W", "B"),
        ("T1", "R", "B"),
        ("T1", "W", "B"),
    ]
    cyclic_2, order_2 = describe(schedule_2, "Example 2: two-transaction schedule")
    assert cyclic_2 is True, "Example 2 should contain a cycle (T1<->T2) per the lecture's trace"

    print("All self-checks passed: both examples match the lecture's own derivations.")
