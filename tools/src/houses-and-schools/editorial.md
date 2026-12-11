## Approach

In an optimal layout the houses served by one school form a contiguous block, and for a block the best school house is a weighted median of its children counts. Prefix sums of `c` and of `c[i] * i` give any block's cost in O(1) once its median is known; expanding the right end for a fixed left end only moves the median rightward, so all `O(n^2)` block costs are precomputed in quadratic time. The DP over the number of schools, `dp[t][i] = min_j dp[t-1][j] + cost(j+1..i)`, has monotone optima for this cost, so divide-and-conquer optimization evaluates each layer by scanning only the relevant range of last cuts. Costs fit in signed 64 bits (at most about 9·10^18).

## Complexity Analysis

- **Time Complexity:** O(k · n log n) worst-case scans with O(n^2) cost precomputation
- **Space Complexity:** O(n^2)
