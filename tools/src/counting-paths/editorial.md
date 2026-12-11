## Approach

Root the tree at node 1 and use difference counts: for a path between `a` and `b`, add `1` at both endpoints, subtract `1` at their lowest common ancestor, and subtract another `1` at the ancestor's parent. Accumulating these counts bottom-up (each node adds its total into its parent) makes the accumulated value at a node exactly the number of paths passing through that node, because a path contributes to precisely the nodes on the route between its endpoints. Binary lifting supplies each lowest common ancestor in logarithmic time, and the traversal is iterative so a chain-shaped tree is safe.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n log n)
