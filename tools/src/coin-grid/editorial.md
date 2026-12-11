## Approach

Build a bipartite graph with the rows on one side and the columns on the other, joining row `i` to column `j` whenever that cell holds a coin. Choosing a row or column to clear picks a vertex of this graph, and every coin (edge) must have a chosen endpoint, so the task is a minimum vertex cover. By König's theorem its size equals a maximum matching, which a standard augmenting-path search finds; the cover itself is then read off from the vertices reachable by alternating paths starting at free rows — take the rows outside the reachable set and the columns inside it.

## Complexity Analysis

- **Time Complexity:** O(n·E) = O(n³) for the matching search on an n×n grid, plus a linear alternating reachability sweep
- **Space Complexity:** O(n²) for the grid and adjacency lists
