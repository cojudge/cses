## Approach

For a distance `k`, the answer is the autocorrelation sum `sum_i a[i] * a[i + k]` of the binary array. All of these sums appear in one convolution: convolving the reversed string with the string itself gives, at index `n - 1 + k`, exactly the pairs of ones at distance `k`. The convolution is computed with an NTT under the prime `998244353` (primitive root 3); since every count is at most `n ≤ 2·10^5`, far below the modulus, the modular results are the exact counts. This replaces the quadratic enumeration of all pairs of one positions.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
