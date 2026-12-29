# Examples/breadth_first_search.py
# Reproduces Grokking Algorithms, 2nd Ed., Chapter 6's mango-seller BFS
# almost verbatim: graph as a dict of adjacency lists, search_queue via
# collections.deque, and a searched set to avoid infinite loops/revisits.
# shortcut: demo only, not production-hardened (no cycle/type validation
# beyond the book's own searched-set guard).

from collections import deque


def person_is_seller(name):
    """Book's placeholder rule: a name ending in 'm' is a mango seller."""
    return name[-1] == 'm'


def search(graph, name, is_target=person_is_seller):
    """Question type 1: is there a path from `name` to a target node?

    Returns the first matching person found, or None if the whole
    reachable network was searched with no match (includes the case
    where `name` has no out-neighbors at all / is disconnected from
    everyone else).
    """
    search_queue = deque()
    search_queue += graph.get(name, [])
    searched = set()
    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if is_target(person):
                return person
            search_queue += graph.get(person, [])
            searched.add(person)
    return None


if __name__ == "__main__":
    # The book's own graph (p. 136-137).
    graph = {
        "you": ["alice", "bob", "claire"],
        "bob": ["anuj", "peggy"],
        "alice": ["peggy"],
        "claire": ["thom", "jonny"],
        "anuj": [],
        "peggy": [],
        "thom": [],
        "jonny": [],
    }
    # None of "you"'s network ends in 'm' except "thom" -> "thom" is found.
    assert search(graph, "you") == "thom"

    # Boundary case: a disconnected node with no out-neighbors and no
    # path to anyone — search() must terminate (not loop) and return None.
    graph["isolated"] = []
    assert search(graph, "isolated") is None

    # Boundary case: no path exists to any seller at all.
    no_seller_graph = {"you": ["alice"], "alice": ["bob"], "bob": []}
    assert search(no_seller_graph, "you") is None

    print("All breadth_first_search checks passed.")
