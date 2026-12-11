## Approach

Work with 0-based ranks. Permutations of `n` elements that start with the same value form consecutive blocks of `(n−1)!`. So the first element of the permutation with rank `r` is the `⌊r / (n−1)!⌋`-th smallest unused value, and the rest is the permutation of the remaining values with rank `r mod (n−1)!`; repeat. In the other direction, the rank is `Σ c_i · (n−1−i)!`, where `c_i` is the number of unused values smaller than the `i`-th element. Since `20! ≈ 2.4·10^18` fits in a signed 64-bit integer, no big numbers are needed (Python handles them anyway). Remember to convert between 1-based `k` and 0-based ranks.

## Complexity Analysis

- **Time Complexity:** O(t · n²)
- **Space Complexity:** O(n)
