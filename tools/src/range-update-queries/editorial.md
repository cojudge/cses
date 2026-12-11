## Approach

Maintain a difference array in a Fenwick tree: adding `u` on `[a, b]` becomes a point addition of `+u` at `a` and `-u` at `b+1`. The value at position `k` is its initial value plus the prefix sum of the difference array up to `k`, which accumulates exactly the range additions covering `k`. Totals can grow to about 2·10^14, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
