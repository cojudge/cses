## Approach

Fix one MST `T0` (Kruskal). A set `S` can lie in some MST only if it is acyclic. For each non-tree edge `e` in `S`, including it forces dropping a distinct tree edge of the same weight from the fundamental cycle of `e` in `T0`, and tree edges belonging to `S` may not be dropped. So the non-tree edges of `S` must be matched injectively to droppable tree edges (same weight, on their tree paths, not in `S`) — a bipartite matching problem per set, solved with augmenting paths. Tree paths and their maximum edges are handled with binary lifting over `T0`, acyclicity of each set with a rollback DSU (union, test, undo), and tree edges of the current set are marked with timestamps so matching adjacency lists only contain droppable edges.

## Complexity Analysis

- **Time Complexity:** O(m log m) preprocessing, plus per set O(|S| α(n)) for acyclicity and matching over the fundamental cycles
- **Space Complexity:** O(n log n)
