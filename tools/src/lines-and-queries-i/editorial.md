## Approach

All query points are integers in `[0, 10^5]`, so use a Li Chao tree over that range. Every node stores at most one line. To insert a new line into a node, compare it with the stored line at the node's midpoint and keep the winner there. Two lines cross at most once, so the loser can only be better on one side of the midpoint (the side where it wins at the endpoint); continue inserting it into that child only. A query for `x` follows the path from the root to leaf `x` and takes the maximum of the stored lines there. That path holds the best line for `x`, because a line was only ever pushed away from a node on the side where it loses. Values reach `10^9·10^5 + 10^9`, which fits in 64 bits.

## Complexity Analysis

- **Time Complexity:** O(n log X), with X = 10^5
- **Space Complexity:** O(X)
