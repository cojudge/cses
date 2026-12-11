## Approach

By linearity of expectation the expected number of inversions is the sum over all pairs `i < j` of the probability that `x[i] > x[j]`. The two values are independent and uniform, so for a pair with limits `r[i]` and `r[j]` the probability is the number of value pairs `(u, v)` with `u > v` divided by `r[i] * r[j]`; fixing `v` gives `max(0, r[i] - v)` choices for `u`, which is summed directly.

## Complexity Analysis

- **Time Complexity:** O(n^2 · max r) = O(n^2 · 100)
- **Space Complexity:** O(n)
