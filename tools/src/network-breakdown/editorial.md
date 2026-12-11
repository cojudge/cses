## Approach

Deletions are hard for a DSU, but the process is offline: start from the final graph (only connections that never break), compute its components, and then re-add the broken connections in reverse order. Each re-added connection is a union operation, so a running component count (decremented on every successful merge) gives, in reverse, the number of components after each breakdown. A hash map from unordered endpoint pairs to edge indices identifies which edges ever break and which edge each breakdown refers to.

## Complexity Analysis

- **Time Complexity:** O((n + m + k) α(n))
- **Space Complexity:** O(n + m)
