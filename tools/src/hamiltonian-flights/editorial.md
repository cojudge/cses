## Approach

Use dynamic programming over subsets: `ways[mask][v]` is the number of routes that start at city 1, visit exactly the cities in `mask`, and end at `v`. It equals the sum of `ways[mask \ {v}][u]` over flights `u → v` with `u` in the smaller set. Masks are processed in increasing order, so the smaller subsets are ready. Two prunings keep it fast: skip masks without city 1, and skip masks that contain city `n` unless they contain every city (the route must end there). The answer is `ways[all][n]` modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(2^n · (n + m))
- **Space Complexity:** O(2^n · n)
