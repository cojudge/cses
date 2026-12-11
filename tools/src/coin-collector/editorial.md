## Approach

Within a strongly connected component every room can be visited and you can leave through any of its rooms, so you either collect all of a component's coins or none. Contract each component (found with Kosaraju or Tarjan) into one node whose value is the sum of its coins. The contracted graph is acyclic, so the best walk is a maximum-weight path, computed by dynamic programming in topological order: `best[c] = value[c] + max(best[p])` over components `p` with an edge into `c`. The answer is the largest `best[c]`; it can reach about 10^14, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
