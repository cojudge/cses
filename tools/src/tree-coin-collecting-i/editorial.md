## Approach

Root the tree at `1` and let `w` be the LCA of `a` and `b`. Any `a`-to-`b` walk visiting a coin meets the direct `a`-`b` path at some node `x` and makes a there-and-back detour to the nearest coin reachable from `x` without first stepping along the path, so the answer is `dist(a, b) + 2 * (minimum detour distance over path nodes)` (a coin on the path itself gives detour `0`). Precompute `down[v]` (nearest coin in `v`'s subtree) and `upDist[v]` (nearest coin outside it). For a node `x` on the `a`-chain below `w`, its detour value excluding the child towards `a` is captured by `H[child]`, the best detour from `parent[child]` avoiding child's subtree; binary lifting stores minima of `H` over ancestor chains, so the best detour along each side chain up to `w` (excluding `w`) is a range-minimum query. Detours from `w` itself exclude both the `a`-side and `b`-side child subtrees (but may use `upDist[w]`), and endpoints use `down[a]`/`down[b]`.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)
