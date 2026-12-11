## Approach

This is a longest-path problem, which Bellman–Ford handles directly by maximising instead of minimising. After `n − 1` rounds of relaxing every tunnel, `best[v]` is the best score of any simple path; if some room still improves in round `n`, it is fed by a positive cycle. Such a room makes the answer unbounded only if it is reachable from room 1 and can still reach room `n`; precompute both with a DFS on the graph and on its reverse. A positive cycle elsewhere (unreachable, or a dead end) must be ignored. Scores reach about 2.5·10^12 in absolute value, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n + m)
