## Approach

Use heavy-light decomposition. Root the tree, compute subtree sizes, and let each node's heavy child be its child with the largest subtree. Following heavy children splits the tree into chains, and numbering the nodes chain by chain makes every chain a contiguous range of positions. Any root-to-node path crosses only O(log n) chains, since each light edge at least halves the subtree size. Store the values by position in a segment tree with point assignment and range maximum. To answer a query, repeatedly lift whichever endpoint's chain head is deeper, taking the maximum over that chain segment, until both endpoints are in the same chain; then query the range between them. Use BFS instead of recursion, because the tree can be a path of length `2·10^5`.

## Complexity Analysis

- **Time Complexity:** O(n + q log² n)
- **Space Complexity:** O(n)
