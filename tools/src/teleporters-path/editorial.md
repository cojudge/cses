## Approach

We need a directed Euler path from level 1 to level `n`. It requires `out(1) − in(1) = 1`, `in(n) − out(n) = 1` and equal in- and out-degree for every other level; checking degrees is not enough, because some teleporters might not be reachable from level 1. Run Hierholzer's algorithm from level 1: follow unused teleporters with an explicit stack, and when a level has no unused teleporters left, pop it into the route. The route comes out reversed. If it contains all `m + 1` visits, print it reversed; otherwise some teleporters were never reached and the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
