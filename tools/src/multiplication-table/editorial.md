## Approach

The sorted multiplication table's middle entry (at rank `(n^2+1)/2`) is the smallest value `x` such that at least that many entries are at most `x`. The count of entries `i*j <= x` is `sum_i min(n, x / i)` over the `n` rows, computable in O(n) and monotone in `x`, so a binary search over `x` in `[1, n^2]` finds the threshold; stopping the count early once it reaches the target rank keeps the inner loops short in practice.

## Complexity Analysis

- **Time Complexity:** O(n log(n^2)) for the binary search iterations, each O(n) worst case
- **Space Complexity:** O(1)
