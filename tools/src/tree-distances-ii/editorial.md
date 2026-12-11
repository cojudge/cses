## Approach

Root the tree at node 1. A bottom-up pass computes subtree sizes and, for the root, the sum of distances to all nodes: each child contributes its own internal distance sum plus one extra step for every node in the child's subtree. Then reroot top-down: moving the viewpoint across an edge to a child makes nodes in the child's subtree one step closer and all other nodes one step farther, a change of `n - 2 * size[child]`. Answers can reach about 2·10^10, so 64-bit integers are needed in fixed-width languages.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
