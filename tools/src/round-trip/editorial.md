## Approach

A round trip is a simple cycle, which must have length at least 3 because the graph has no loops or parallel roads. Run a DFS from every unvisited city. In an undirected DFS every non-tree edge goes from a vertex to one of its ancestors, so the first time we see an already visited neighbour `u` that is not the parent of `v`, the tree path from `u` down to `v` plus the road `v–u` is a cycle. Collect it by following parents from `v` up to `u`. Use an explicit stack, because a path of 10^5 cities is too deep for recursion. If no such edge exists the graph is a forest and the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
