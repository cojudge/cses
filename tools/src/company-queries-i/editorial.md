## Approach

Precompute binary lifting ancestors: `up[v][j]` is the employee `2^j` levels above `v`, built from `up[v][0]` (the direct boss) by composing jumps. A query for the boss `k` levels above `x` follows the jumps for the set bits of `k`; there are only O(log n) of them, so each query is logarithmic instead of climbing one boss at a time — essential on a chain-shaped hierarchy. Reaching above the general director yields the sentinel `0`, reported as `-1`.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)
