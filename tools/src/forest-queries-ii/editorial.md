## Approach

A static prefix-sum table would need O(n²) work per toggle. A two-dimensional Fenwick tree supports both operations in O(log² n): a toggle adds `+1` or `−1` at one cell (depending on whether a tree is planted or cut, so keep the grid itself to know which), and the number of trees in rows `1..y`, columns `1..x` is a nested prefix query. A rectangle is four such prefix counts combined by inclusion–exclusion. Building the tree by `n²` point insertions costs O(n² log² n), which is fine for `n = 1000` in C++.

## Complexity Analysis

- **Time Complexity:** O(n² log² n + q log² n)
- **Space Complexity:** O(n²)
