---
title: "Chapter 6 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 6 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 6 - Breadth-First Search]]. No answers here — see [[Chapter 6 - Quiz - Answers]].

## Medium

**M1.** What are the two fundamental components every graph is built from?
A. Rows and columns
B. Nodes and edges
C. Keys and values
D. Vertices and weights only

**M2.** In a directed graph where Alex points to Rama (Alex → Rama), which statement is correct?
A. Alex is Rama's out-neighbor
B. Rama is Alex's out-neighbor
C. Alex and Rama are both in-neighbors of each other
D. Direction doesn't matter in a directed graph

**M3.** What data structure does the book use to implement a graph in Python?
A. A list of lists
B. A hash table (dict) mapping each node to a list of its out-neighbors
C. A set of tuples
D. A binary search tree

**M4.** Which data structure does breadth-first search use to track which nodes to check next?
A. A stack (LIFO)
B. A queue (FIFO)
C. A priority queue sorted by distance
D. A plain unordered set

**M5.** What is the purpose of the `searched` set in the book's final `search()` implementation?
A. To store the final shortest path
B. To count how many nodes were visited
C. To prevent checking the same node twice and avoid infinite loops
D. To sort the graph's nodes alphabetically

## Hard

**H1.** The book's mango-seller search finds "thom" as the answer. Why is "thom" guaranteed to be the *closest* mango seller in the network, rather than merely *a* mango seller?
A. Because "thom" was added to the graph first
B. Because the queue processes nodes in the order they were discovered, so any seller found earlier in the queue is guaranteed to be no farther than one found later
C. Because the `person_is_seller` function always returns the alphabetically first match
D. Because `searched` sets are ordered by distance automatically

**H2.** Alice and Bob are both direct out-neighbors of "you," and both have Peggy as a shared out-neighbor. Without a `searched` set, what specifically goes wrong?
A. The program crashes with a KeyError
B. Peggy gets added to the queue twice and would be checked twice, doing redundant work (and risking an infinite loop if a cycle exists elsewhere)
C. The graph becomes undirected automatically
D. Nothing goes wrong — duplicate queue entries are harmless in all cases

**H3.** Which of these correctly distinguishes a directed graph from an undirected graph, per the chapter?
A. Directed graphs can only have one node; undirected graphs can have many
B. In a directed graph, edges are one-way arrows where direction carries meaning; in an undirected graph, the relationship holds in both directions and you just say "neighbor"
C. Undirected graphs are always trees; directed graphs never are
D. Directed graphs always run in O(n²) time; undirected graphs run in O(n)

**H4.** What is the Big O running time of breadth-first search, and what do its two terms represent?
A. O(log n) — log of the number of nodes
B. O(n²) — nodes squared, because every node is compared to every other node
C. O(V+E) — V is the number of vertices (nodes), E is the number of edges
D. O(1) — BFS always completes in constant time regardless of graph size

**H5.** A developer swaps `collections.deque` for a plain Python `list`, keeping `list.pop(0)` in place of `popleft()`. What happens?
A. The algorithm becomes incorrect because lists can't support FIFO removal
B. The algorithm stays correct but its running time degrades, because `list.pop(0)` is O(n) per call versus `deque.popleft()`'s O(1)
C. The algorithm throws a TypeError immediately
D. Nothing changes; lists and deques have identical performance characteristics

## Very Hard

**V1.** You model a road network as a graph and run plain BFS to find the "shortest path" between two cities, where road segments have different real-world lengths. What is the most accurate assessment of this approach?
A. It's correct, because BFS always finds the shortest path in any graph
B. It's incorrect for finding the shortest *distance* path — BFS only guarantees shortest *hop count*, which is identical to shortest distance only if every edge has equal weight; here you'd need Dijkstra's algorithm or A* instead
C. It's incorrect because BFS cannot be applied to directed graphs
D. It's correct as long as the graph has fewer than 1,000 nodes

**V2.** Why must the `searched` set mark a node as searched specifically *after* confirming it isn't already in the set, rather than when it's first added to the queue?
A. It doesn't matter — both approaches are equivalent
B. Marking as searched only when dequeued/checked (rather than at enqueue time) is what the book's code does, and either choice can be made correct as long as a node already fully processed is never re-processed — but marking too early (at every enqueue) could prevent a node from ever being checked if it's discovered multiple times before its first dequeue
C. The `searched` set must always be a sorted list, not a set, for the algorithm to work
D. Marking at enqueue time would make the algorithm faster with no downside

**V3.** Given the chapter's claim that BFS explores "ring by ring," which scenario would most directly violate that guarantee while still technically using a FIFO queue?
A. Using a queue but enqueuing a node's neighbors in a different, non-deterministic order each run
B. Using a queue but allowing a node to be enqueued with a priority that lets it "jump ahead" of nodes discovered earlier, effectively breaking strict FIFO order
C. Using a queue with more than 10 nodes in it at once
D. Using a queue where nodes are strings instead of integers

**V4.** Two graphs, A and B, have the same number of nodes but graph A has far more edges than graph B. Per the chapter's own O(V+E) analysis, what should you expect?
A. Both graphs' BFS running time will be identical since V is the same
B. Graph A's BFS will tend to take longer, since the E term in O(V+E) grows with the number of edges
C. Graph B's BFS will always take longer because it has fewer edges
D. The number of edges has no effect on BFS's running time, only V matters

**V5.** The book defines a tree as "a graph where no edges ever point back." Which of the following graphs would therefore NOT qualify as a tree?
A. A family tree where every edge points from a child to a parent
B. A directed graph with a cycle, where following edges from some node eventually leads back to that same node
C. A graph with exactly one node and no edges
D. A graph where every node has exactly one out-neighbor pointing strictly toward the root
