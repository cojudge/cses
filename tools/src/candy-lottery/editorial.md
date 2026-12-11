## Approach

The children are independent, so the probability that the maximum equals exactly `m` is the probability that all `n` children get at most `m` candies minus the probability that all get at most `m-1`: `(m/k)^n - ((m-1)/k)^n`. The expected maximum is the sum of `m` times these probabilities over `m = 1, ..., k`. Powers use floating point, which is accurate well beyond the required six decimal places for `n, k ≤ 100`.

## Complexity Analysis

- **Time Complexity:** O(k)
- **Space Complexity:** O(1)
