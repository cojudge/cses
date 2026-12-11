## Approach

Let `F(L)` be the number of paths with at most `L` edges; the answer is `F(k2) − F(k1 − 1)`. Compute both with centroid decomposition. A path either passes through the current centroid `c` or lies inside one part after removing `c`, so count the paths through `c`, then remove it and repeat (a work stack replaces recursion). With `count[d]` the number of nodes at depth `d` from `c`, prefix sums give the number of ordered node pairs with depth sum `≤ L` in time linear in the maximum depth. Take this for the whole component, subtract the same quantity for each subtree of `c` (those pairs do not form a path through `c`), and subtract the centroid paired with itself. What remains counts every path through `c` exactly twice. Every array is bounded by its component's size, and each node lies in O(log n) components. The answer can reach about `n²/2`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
