## Approach

Use a segment tree whose nodes store two values for their range: the total sum and the best prefix sum (at least 0, because the empty prefix is allowed). A prefix of `L + R` either stays inside `L` or covers all of `L` and continues into `R`, so `prefix = max(L.prefix, L.sum + R.prefix)` and `sum = L.sum + R.sum`. A point update recomputes the nodes on one root path; a query combines the O(log n) nodes covering `[a, b]` from left to right (the combination is not commutative). Sums reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
