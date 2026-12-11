## Approach

A walk from `a` to `b` that must visit a set of nodes in a tree has to cover the smallest subtree `T'` spanning `a`, `b` and those nodes. Every edge of `T'` is traversed at least twice, except the edges of the `a`–`b` path, which need only one traversal. A DFS-like tour achieves this, so the answer is `2·|E(T')| − dist(a, b)`.

Let `T` be the subtree spanned by the coins; find it by repeatedly deleting leaves without a coin. A multi-source BFS from `T` gives every node its attach point `p(v)` (the node where its path enters `T`) and its distance `d(v)` to `T`. If `p(a) ≠ p(b)`, the branches from `a` and `b` are disjoint, so `|E(T')| = |E(T)| + d(a) + d(b)`. If both attach at the same node `p`, the branches may share edges. Their union is the subtree spanned by `a`, `b` and `p`, with `(d(a) + d(b) + dist(a, b)) / 2` edges. Distances come from an LCA structure (Euler tour + sparse table).

## Complexity Analysis

- **Time Complexity:** O(n log n + q)
- **Space Complexity:** O(n log n)
