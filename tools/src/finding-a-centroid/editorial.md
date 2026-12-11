## Approach

Root the tree at node 1 (iteratively, so a chain-shaped tree is safe) and compute subtree sizes in a bottom-up pass. From any node, the size of the side lying towards a neighbour is either that neighbour's subtree size, or `n` minus the node's own subtree size when the neighbour is its parent. Starting at the root, repeatedly move to a neighbour whose side contains more than `n / 2` nodes: the side sizes strictly shrink along the walk, so it terminates at a node where every side has at most `n / 2` nodes — a centroid. Such a walk can never loop because the heavy side always loses at least the nodes left behind.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
