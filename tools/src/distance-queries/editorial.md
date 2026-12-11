## Approach

Root the tree at node 1 and precompute depths plus binary lifting ancestors, so the lowest common ancestor of any two nodes can be found in logarithmic time: lift the deeper node to the other's depth, then lift both together while their `2^j` ancestors still differ. Every path between `a` and `b` goes up from `a` to their lowest common ancestor `w` and back down to `b`, giving the distance `depth[a] + depth[b] - 2 * depth[w]`.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)
