## Approach

Compute one MST `T0` with Kruskal's algorithm and its total weight `W`. Edges already in `T0` answer `W`. Forcing a non-tree edge `e` into a spanning tree creates exactly one cycle — the tree path between its endpoints plus `e` — and the cheapest spanning tree containing `e` drops a maximum-weight edge of that cycle, giving `W + w(e) - maxEdgeOnPath(e)`. Maximum edge weights on tree paths are answered for all edges with binary lifting (jump pointers storing both the 2^j-th ancestor and the maximum edge weight on the jump) over an iterative traversal of `T0`.

## Complexity Analysis

- **Time Complexity:** O(m log m + m log n)
- **Space Complexity:** O(n log n)
