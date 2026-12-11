## Approach

The answer is the maximum flow from computer 1 to computer `n`. Edmonds–Karp repeatedly finds a shortest augmenting path in the residual graph with BFS, pushes its bottleneck capacity, and adds the same amount to the reverse residual edges so later paths can undo earlier choices; without those reverse edges a greedy choice can block the optimum. Using shortest paths bounds the number of augmentations by O(n·m), which is tiny here. Capacities sum to well over 2^31, so use 64-bit integers (Python ints are fine).

## Complexity Analysis

- **Time Complexity:** O(n·m^2) for Edmonds–Karp (far less in practice)
- **Space Complexity:** O(n + m)
