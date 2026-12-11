## Approach

For unrooted trees, first find the center(s) by repeatedly stripping leaves level by level; isomorphic trees have the same center structure (one center, or two joined by an edge). Root each tree at its center — for a bicentral tree, cut the central edge and join the two rooted sides under a virtual root — and compute AHU codes bottom-up: a node's signature is its height followed by the sorted codes of its children, mapped through a dictionary shared by the two trees. The roots (or virtual roots) receive the same code exactly when the unrooted trees are isomorphic.

## Complexity Analysis

- **Time Complexity:** O(n log n) per test case (sorting child codes)
- **Space Complexity:** O(n)
