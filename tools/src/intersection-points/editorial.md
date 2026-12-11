## Approach

Sweep a vertical line from left to right over the events. A horizontal segment at height `y` becomes active at `x1` and inactive after `x2`. A vertical segment at `x` from `y1` to `y2` crosses exactly the horizontal segments that are active at `x` and have `y1 ≤ y ≤ y2`. Keep the active heights in a Fenwick tree indexed by `y` (shifted to be positive), so each vertical segment is answered by a range-count query. Events with equal `x` are processed as insertions, then queries, then removals. The guarantee that endpoints never lie on other segments means that tie order never actually matters. Up to `5·10^4 × 5·10^4` crossings are possible, so the counter must be 64-bit.

## Complexity Analysis

- **Time Complexity:** O(n log n + C), where C = 2·10^6 is the coordinate range of the Fenwick tree
- **Space Complexity:** O(n + C)
