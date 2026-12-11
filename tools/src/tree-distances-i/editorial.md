## Approach

Root the tree at node 1 and first compute downward heights: `down[u]` is the longest path from `u` into its subtree. Then reroot top-down keeping `up[u]`, the longest path from `u` that leaves its subtree. For a child, that outside path goes through the parent and must avoid the child's own branch, so it uses the better of the parent's `up` value and the best sibling branch — which is why the two largest child heights at each node are tracked. The answer for a node is the larger of its downward height and its `up` value.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
