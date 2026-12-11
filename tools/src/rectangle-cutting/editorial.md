## Approach

Let `f[a][b]` be the minimum number of cuts for an `a × b` rectangle. If `a == b` it is already a square and `f = 0`. Otherwise the first cut splits the rectangle into two smaller ones, either `a1 × b` and `(a-a1) × b`, or `a × b1` and `a × (b-b1)`, so `f[a][b] = 1 + min(f[first part] + f[second part])` over all cut positions. The greedy of repeatedly cutting off the largest square is not optimal (e.g. 13 × 11 is cheaper otherwise), so the full DP is needed.

## Complexity Analysis

- **Time Complexity:** O(a · b · (a + b))
- **Space Complexity:** O(a · b)
