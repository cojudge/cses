## Approach

Every room is a connected component of floor cells in the 4-neighbour grid graph. Scan the cells; whenever an unvisited floor cell is found, count a new room and flood-fill its whole component, marking cells as visited. Use an explicit stack or queue: a single room can contain 10^6 cells, which overflows a recursive DFS.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n·m)
