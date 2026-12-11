## Approach

Use centroid decomposition. Every path either passes through the centroid `c` of the current component or lies entirely inside one of the parts that remain after removing `c`, so count the paths through `c`, remove it, and repeat on each part (a work stack replaces recursion). To count paths through `c`, process its subtrees one at a time. Compute each subtree's node depths with a BFS. A node at depth `d` forms a valid path with every node at depth `k − d` in the subtrees processed earlier, where `c` itself counts as depth 0. Pair first, then add the subtree's depths to the counts, so that two nodes in the same subtree are never paired. Only reset the depth counts up to the largest depth used, so each component costs time linear in its size; every node takes part in O(log n) components. The answer can be about `n²/2`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
