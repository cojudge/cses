## Approach

Keep the array in an iterative segment tree whose leaves hold the current values and whose internal nodes hold the sum of their segment. Replacing a position updates one leaf and recomputes the O(log n) ancestors; a range sum combines O(log n) disjoint segment-tree nodes. Sums need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
