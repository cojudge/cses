## Approach

With prefix sums `P`, a subarray `(j, i]` has length `i - j` and sum `P[i] - P[j]`. For each end `i` we want the minimum `P[j]` with `i - b ≤ j ≤ i - a`. This window of `j` slides one step per `i`, so a monotonic deque (indices with increasing prefix values) maintains the minimum in amortised constant time: push the newly allowed index after popping larger values, and drop indices that have fallen out of the window. The answer is the best `P[i] - min` over all ends `i ≥ a`. Sums reach about 2·10^14, so 64-bit integers are needed outside Python.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
