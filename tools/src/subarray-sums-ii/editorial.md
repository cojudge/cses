## Approach

A subarray `(j, i]` has sum `x` iff `P[i] - P[j] = x` for prefix sums `P`. Scan left to right with a hash map of how many times each earlier prefix sum occurred (starting with the empty prefix `0`) and add the count of `P[i] - x` at each step. Unlike the positive-only version, this needs no monotonicity, so negative values and zeros are fine. The answer can be as large as about 2·10^10, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)
