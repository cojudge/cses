## Approach

A subset has average `a` exactly when the sum of `(x_i - a)` over its elements is zero, regardless of its size — so no size dimension is needed. Count subsets by shifted sum with a 0/1 knapsack DP over the values `x_i - a` (iterating sums in the direction opposite to each shift to avoid reuse), modulo `1\,000\,000\,007`. The answer is the count at shifted sum zero minus one for the empty subset. The shifted-sum range is bounded by `Σ|x_i - a| ≤ 250000`.

## Complexity Analysis

- **Time Complexity:** O(n · Σ|x_i - a|)
- **Space Complexity:** O(Σ|x_i - a|)
