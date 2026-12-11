## Approach

If `c` equals `a` or `b` the answer is clearly `NO`. Otherwise, build the block-cut tree of the graph. Find its biconnected components (blocks) with Tarjan's low-link DFS; the tree has one node per city and one per block, and joins each city to every block containing it. Two cities stay connected after deleting city `c` exactly when `c` does not lie on the path between them in this tree. Inside a block, any two cities are joined by two vertex-disjoint routes, so only cut vertices on the tree path can separate them. Root the block-cut tree and use Euler tour times and an LCA structure: `c` is on the path `a – b` iff `c` is a descendant of `lca(a, b)` and an ancestor of `a` or of `b`. All DFS traversals are iterative because the recursion could be 10^5 deep.

## Complexity Analysis

- **Time Complexity:** O((n + m) + (n + q) log n)
- **Space Complexity:** O((n + m) log n)
