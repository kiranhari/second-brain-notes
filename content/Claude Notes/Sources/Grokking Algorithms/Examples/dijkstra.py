# Examples/dijkstra.py
# Reproduces the book's Dijkstra implementation (costs/parents/processed tables)
# on the book's own Start -> A/B -> Finish graph, plus a self-check and a
# boundary case (an unreachable node).
# shortcut: naive O(V^2) array-scan lowest-cost lookup, exactly as the book
# teaches it (no heap) -- upgrade to heapq if you need this on a large graph.

import math


def find_lowest_cost_node(costs, processed):
    lowest_cost = math.inf
    lowest_cost_node = None
    for node in costs:
        cost = costs[node]
        if cost < lowest_cost and node not in processed:
            lowest_cost = cost
            lowest_cost_node = node
    return lowest_cost_node


def dijkstra(graph, start):
    """Returns (costs, parents) for every node reachable from `start`.

    graph: dict of dicts, e.g. graph["start"]["a"] = 6
    Unreachable nodes keep cost math.inf and parent None.
    """
    costs = {start: 0}
    parents = {}
    for node in graph:
        if node != start:
            costs[node] = math.inf
            parents[node] = None

    processed = set()
    node = find_lowest_cost_node(costs, processed)
    while node is not None:
        cost = costs[node]
        neighbors = graph[node]
        for n in neighbors.keys():
            new_cost = cost + neighbors[n]
            if costs[n] > new_cost:
                costs[n] = new_cost
                parents[n] = node
        processed.add(node)
        node = find_lowest_cost_node(costs, processed)
    return costs, parents


def shortest_path(parents, start, target):
    """Walks the parents table backward from target to start."""
    path = [target]
    node = target
    while node != start:
        node = parents[node]
        if node is None:
            return None  # unreachable
        path.append(node)
    path.reverse()
    return path


if __name__ == "__main__":
    # The book's own Start/A/B/Finish graph (chapter 9, "Implementation").
    graph = {}
    graph["start"] = {"a": 6, "b": 2}
    graph["a"] = {"fin": 1}
    graph["b"] = {"a": 3, "fin": 5}
    graph["fin"] = {}

    costs, parents = dijkstra(graph, "start")

    # Hand-computed expected answer, matching the book's own walkthrough:
    # start->b = 2, start->b->a = 5 (beats start->a = 6), start->b->a->fin = 6.
    assert costs["b"] == 2
    assert costs["a"] == 5
    assert costs["fin"] == 6
    assert shortest_path(parents, "start", "fin") == ["start", "b", "a", "fin"]

    # Boundary case: an unreachable node has no path in, cost stays infinity.
    graph["island"] = {}  # no edges point to or from it
    costs2, parents2 = dijkstra(graph, "start")
    assert costs2["island"] == math.inf
    assert parents2["island"] is None
    assert shortest_path(parents2, "start", "island") is None

    print("All dijkstra() checks passed.")
    print("costs:", costs)
    print("shortest start->fin path:", shortest_path(parents, "start", "fin"))
