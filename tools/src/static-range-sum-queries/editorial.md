## Approach

Precompute prefix sums so that `pref[i]` is the sum of the first `i` elements. The elements before `a` are exactly the prefix sum up to `a-1`, so the sum on `[a, b]` is `pref[b] - pref[a-1]` in O(1) per query. Sums can reach 2·10^14, so 64-bit integers are needed.

## Complexity Analysis

- **Time Complexity:** O(n + q)
- **Space Complexity:** O(n)
