## Approach

Build a two-dimensional prefix sum where `pref[i][j]` counts the trees in the rectangle from `(1,1)` to `(i,j)`, combining the cell itself with the prefixes above and to the left and correcting for the doubly counted corner. A query rectangle is then answered with inclusion-exclusion over its four corners in O(1).

## Complexity Analysis

- **Time Complexity:** O(n^2 + q)
- **Space Complexity:** O(n^2)
