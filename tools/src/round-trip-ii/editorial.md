## Approach

Run a depth-first search that keeps three states per city: unvisited, on the current DFS path, and finished. A flight `v → u` where `u` is still on the current path is a back edge: the path from `u` down to `v` followed by that flight is a directed cycle, so print that slice of the path plus `u` again. Flights into finished cities can never close a cycle through the current path (unlike in undirected graphs, a merely "visited" neighbour proves nothing). If the DFS completes without a back edge the graph is acyclic and the answer is `IMPOSSIBLE`. Keep the DFS iterative to survive paths of 10^5 cities.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
