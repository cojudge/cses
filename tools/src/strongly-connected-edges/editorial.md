## Approach

A strongly connected orientation exists exactly when the undirected graph is connected and bridgeless (Robbins' theorem). Orient the edges of a depth-first search tree away from the root, and every back edge toward its ancestor: in a bridgeless connected graph every vertex can then reach the root by following back edges up from its subtree, and the root can reach every vertex down the tree, so the orientation is strongly connected. Lowlink values from the same iterative DFS detect bridges, and a second DFS root detects disconnectedness; either condition makes the answer `IMPOSSIBLE`. The search uses explicit stack frames so deep graphs are safe.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
