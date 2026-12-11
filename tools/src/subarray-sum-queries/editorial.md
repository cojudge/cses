## Approach

Recomputing Kadane's algorithm after each update costs O(n), too slow for 2·10^5 updates. Instead keep a segment tree where each node stores, for its range: the total sum, the best prefix sum, the best suffix sum and the best subarray sum (all at least 0 because empty pieces are allowed). Merging `L` and `R`: prefix = `max(L.prefix, L.sum + R.prefix)`, suffix = `max(R.suffix, R.sum + L.suffix)`, best = `max(L.best, R.best, L.suffix + R.prefix)`. An update rebuilds one root path, and the answer is the root's best value. Use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)
