## Approach

For each right end `i`, let `start` be the smallest left end such that `x[start..i]` has distinct values. Then exactly `i - start + 1` subarrays end at `i` are valid, and `start` never decreases as `i` grows. Keep the last position of every value; when `x[i]` occurred at `p >= start`, set `start = p + 1`. Forgetting the `p >= start` check lets `start` move backwards and overcounts. The total reaches about 2·10^10, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)
