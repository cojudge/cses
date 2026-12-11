## Approach

With prefix sums `P[0..n]`, the subarray `(j, i]` has sum divisible by `n` iff `P[i] ≡ P[j] (mod n)`. Count how many prefixes (including the empty one) fall into each remainder class `c`; each class contributes `c(c-1)/2` subarrays. Remainders must be normalised to `0..n-1`: in languages whose `%` can return negative values, use `((p % n) + n) % n`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
