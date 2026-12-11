## Approach

This is maximum bipartite matching. Kuhn's algorithm processes the boys one by one and searches for an augmenting path: try each girl the boy likes; if she is free, pair them, otherwise try to re-pair her current partner with another girl, recursively. Girls visited in the current search are marked so each is tried once per search. If a path is found, every boy on it switches to the girl he was trying, increasing the matching by one; by Berge's theorem the matching is maximum when no augmenting path exists. A greedy matching without re-pairing can get stuck far below the optimum.

## Complexity Analysis

- **Time Complexity:** O(n·k)
- **Space Complexity:** O(n + m + k)
