## Approach

Let `P[i]` be the prefix sum of the first `i` elements. A subarray `(j, i]` has sum `x` exactly when `P[i] - P[j] = x`. Scan left to right, keeping counts of earlier prefix sums (including the empty prefix `0`, which is needed for subarrays starting at the first element), and add the count of `P[i] - x` at each step. Because all values are positive, the two-pointer technique works as well, and the Java reference uses it.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)
