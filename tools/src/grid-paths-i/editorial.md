## Approach

Let `paths[r][c]` be the number of trap-free right/down paths from the start to square `(r, c)`. A trap has 0 paths. Otherwise a path arrives from above or from the left, so `paths[r][c] = paths[r-1][c] + paths[r][c-1]` (missing neighbours count as 0), with `paths[0][0] = 1` unless the start is a trap. The answer is `paths[n-1][n-1]` modulo 10^9+7.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n^2)
