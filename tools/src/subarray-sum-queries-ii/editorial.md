## Approach

Build a segment tree where each node stores four values for its range: total sum, best prefix, best suffix and best subarray, all at least 0 since empty pieces are allowed. Two adjacent ranges `L`, `R` merge as: prefix = `max(L.prefix, L.sum + R.prefix)`, suffix = `max(R.suffix, R.sum + L.suffix)`, best = `max(L.best, R.best, L.suffix + R.prefix)`. A query collects the O(log n) nodes covering `[a, b]` and merges them in left-to-right order (the merge is not commutative); the answer is the best value of the result. Answers reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n)
