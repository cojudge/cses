## Approach

A valid split is a 2-colouring of the friendship graph, which exists exactly when the graph is bipartite (has no odd cycle). Process each connected component separately: give its first pupil team 1, then traverse the component (DFS or BFS) and give every newly reached friend the opposite team of the pupil who reached them. If an edge ever joins two pupils already in the same team, the component contains an odd cycle and the answer is `IMPOSSIBLE`. Do not forget isolated pupils and components not containing pupil 1.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
