## Approach

Let `ways[v]` be the number of routes from level 1 to level `v`. In a DAG, `ways[v]` is the sum of `ways[u]` over all teleporters `u → v`, and it is final once all its predecessors are final, so process the levels in topological order (Kahn's algorithm) and push each level's count to its successors. Start with `ways[1] = 1`; levels unreachable from 1 simply keep 0. Parallel teleporters count as different ways, and every addition is taken modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
