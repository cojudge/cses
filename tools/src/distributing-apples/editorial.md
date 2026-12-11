## Approach

A distribution is a sequence of `n` nonnegative counts summing to `m`. By the stars-and-bars argument, such a sequence is determined by choosing which of the `n+m-1` positions (apples plus separators between children) hold the `m` apples, giving `C(n+m-1, m)` distributions. Evaluate this binomial coefficient modulo `1_000_000_007` from factorials and Fermat inverses of the denominator factorials.

## Complexity Analysis

- **Time Complexity:** O(n + m) for the three factorial loops
- **Space Complexity:** O(1)
