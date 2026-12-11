## Approach

A necessary city is an articulation point of the connected graph. Run a depth-first search computing discovery times `tin` and lowlink values `low`, where `low[v]` is the earliest discovery time reachable from `v`'s subtree by one back edge. A non-root vertex `p` is an articulation point exactly when some child subtree finishes with `low[child] >= tin[p]` (that subtree has no way back above `p`), and the root of the search tree is one exactly when it has more than one DFS child. The search is iterative with explicit stack frames, because the graph can be a path of 10^5 cities that would overflow a recursive search.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
