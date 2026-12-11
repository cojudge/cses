## Approach

Compute any minimum spanning tree with Kruskal's algorithm; its edges qualify trivially. For an edge outside the tree, swapping it with a maximum-weight edge on the tree path between its endpoints gives another spanning tree, which is minimum exactly when the two weights are equal — and by the cut/cycle properties of MSTs, that equality is also necessary for the edge to appear in some MST. Maximum edge weights on tree paths are answered for all non-tree edges with binary lifting (jump pointers storing both the 2^j-th ancestor and the maximum edge weight on the jump), after an iterative traversal of the tree.

## Complexity Analysis

- **Time Complexity:** O(m log m + m log n)
- **Space Complexity:** O(n log n)
