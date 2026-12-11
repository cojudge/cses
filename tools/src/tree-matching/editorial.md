## Approach

Root the tree at node 1 and process nodes bottom-up. When a node is still unmatched, match it with one of its still-unmatched children if such a child exists. Pairing a leaf with its parent is always safe — that edge can be added without blocking a better use of either endpoint — and processing children before parents lets this greedy choice propagate correctly up the tree.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
