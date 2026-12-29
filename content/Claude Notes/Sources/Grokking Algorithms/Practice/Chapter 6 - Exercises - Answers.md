---
title: "Chapter 6 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 6 — Exercises — Answers

Full worked answers for [[Chapter 6 - Exercises]].

### 1. BFS for a "degrees of connection" feature
BFS is exactly the right tool here *if* the connection graph is unweighted (every mutual-connection edge "costs" the same, regardless of how close the two people are in real life) — which is the typical assumption for a basic connections graph. You'd also need to confirm directedness: most professional-networking connections are mutual (undirected — "connected to," not "follows"), so you'd treat each connection as a bidirectional edge (equivalent to adding both `A → B` and `B → A` to a directed adjacency-list representation, or just modeling it undirected directly). If connections instead had different "closeness" weights (e.g., frequency of interaction), plain BFS's shortest-path guarantee would no longer apply and you'd need Dijkstra's algorithm instead — exactly the boundary flagged in the chapter note's first-principles breakdown.

### 2. Hand-trace of `search(graph, "you")`
Starting state: `search_queue = deque(["alice", "bob", "claire"])`, `searched = set()`.
- **Iter 1**: dequeue `"alice"` (not in searched, not a seller) → `search_queue += graph["alice"] = ["peggy"]` → queue: `["bob", "claire", "peggy"]`; `searched = {"alice"}`.
- **Iter 2**: dequeue `"bob"` (not seller) → `search_queue += graph["bob"] = ["anuj", "peggy"]` → queue: `["claire", "peggy", "anuj", "peggy"]`; `searched = {"alice", "bob"}`.
- **Iter 3**: dequeue `"claire"` (not seller) → `search_queue += graph["claire"] = ["thom", "jonny"]` → queue: `["peggy", "anuj", "peggy", "thom", "jonny"]`; `searched = {"alice", "bob", "claire"}`.
- **Iter 4**: dequeue `"peggy"` (not seller, "y" ≠ "m") → `search_queue += graph["peggy"] = []` → queue: `["anuj", "peggy", "thom", "jonny"]`; `searched = {..., "peggy"}`.
- **Iter 5**: dequeue `"anuj"` (not seller) → `search_queue += [] ` → queue: `["peggy", "thom", "jonny"]`; `searched = {..., "anuj"}`.
- **Iter 6**: dequeue `"peggy"` — **already in `searched`**, skipped entirely (no re-check, no re-enqueue). Queue: `["thom", "jonny"]`.
- **Iter 7**: dequeue `"thom"` — `person_is_seller("thom")` → `"thom"[-1] == 'm'` → **True**. Returns `"thom"`.

Result: **`"thom"`** is returned — the only out-neighbor whose name ends in "m," found after exactly 7 dequeues, with Peggy correctly checked only once despite being added to the queue twice.

### 3. Plain `list` + `list.pop(0)` instead of `deque` + `popleft()`
**Correctness is unaffected** — a plain Python list still supports FIFO removal via `pop(0)` (removing and returning the first element), so the algorithm would still visit nodes in the same order and return the same correct result. **Running time degrades**, though: `list.pop(0)` is O(n) because every remaining element has to be shifted left by one position in memory, while `deque.popleft()` is O(1) because a deque is backed by a doubly linked structure of blocks designed for O(1) operations at both ends. Since BFS calls dequeue once per queued node, using `list.pop(0)` turns the queue-management cost alone into O(n) per dequeue × up to V+E enqueues ≈ O((V+E)²) in the worst case, silently degrading the whole algorithm from O(V+E) to something quadratic — a correctness-preserving but performance-destroying substitution.

### 4. A graph with a cycle that causes an infinite loop without `searched`
Example: nodes `"you"` and `"peggy"`, with edges `you → peggy` and `peggy → you` (this is literally the book's own example, p. 140–141). Without a `searched` set: starting `search_queue = deque(["peggy"])`. Dequeue `"peggy"` (not a seller) → enqueue `graph["peggy"] = ["you"]` → queue: `["you"]`. Dequeue `"you"` (not a seller) → enqueue `graph["you"] = ["peggy"]` → queue: `["peggy"]`. This repeats forever — `"you"` and `"peggy"` keep re-enqueueing each other with no termination condition, because nothing records that either has already been checked.

### 5. Reconstructing the actual shortest path, not just whether one exists
Add a `parent` dictionary that records, for every node the moment it's first enqueued, which node enqueued it: change `search_queue += graph[person]` to a loop like `for neighbor in graph[person]: if neighbor not in searched and neighbor not in parent: parent[neighbor] = person; search_queue.append(neighbor)`. Once `person_is_seller(person)` returns True for some node `target`, walk backward: start at `target`, repeatedly look up `parent[target]` and prepend it to a list, until you reach the original start node (which has no parent entry) — reversing that list gives the exact shortest path from start to target, not just the fact that one exists. This is a direct, minimal extension of the book's own `search()` — it adds one dictionary and one backward-walk loop, without changing BFS's core queue/searched-set logic at all.

### 6. Why a stack instead of a queue could find a non-closest seller
A stack is LIFO: it always processes the **most recently added** item next, not the earliest. If you seed a stack with `["alice", "bob", "claire"]` and push `alice`'s out-neighbors (`["peggy"]`) onto it, `peggy` — a second-degree connection — would be popped and checked *before* `bob` and `claire`, both first-degree connections, simply because she was pushed more recently. If `peggy` happens to be a seller but `bob` or `claire` also are, a stack-driven search could report `peggy` (farther, second-degree) as the answer while never even having checked `bob`/`claire` (closer, first-degree) yet — violating the "closest connection" guarantee entirely. This is precisely why the book insists on a queue: only strict insertion-order processing (FIFO) guarantees finishing an entire "ring" of equally-distant nodes before starting on any node one ring farther out.
