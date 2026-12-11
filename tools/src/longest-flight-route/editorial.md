## Approach

In a DAG the longest route can be computed by dynamic programming in topological order: `cities[v]` is the maximum number of cities on a route from city 1 to `v`, with `cities[1] = 1` and `cities[u] = max(cities[v] + 1)` over flights `v → u`. Processing cities in topological order guarantees `cities[v]` is final before it is extended. Only cities reachable from city 1 (non-zero value) may be extended; otherwise a longer path that starts elsewhere would leak in. Remember the predecessor that gave each maximum and follow it back from `n` to print the route.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
