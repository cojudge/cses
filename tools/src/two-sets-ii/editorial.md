## Approach

The total `n(n+1)/2` must be even, otherwise the answer is 0. Let `target` be half of it. Count the subsets of `{1, ..., n-1}` with sum `target` using a 0/1 knapsack (`ways[s] += ways[s - v]` for `s` descending). Fixing `n` into the second set removes the double counting of unordered splits: each split has exactly one set that does not contain `n`, and that set is a subset of `{1..n-1}` summing to `target`. This avoids a modular inverse of 2.

## Complexity Analysis

- **Time Complexity:** O(n · n^2) = O(n^3) in the worst case (sum about n^2/4)
- **Space Complexity:** O(n^2)
