## Approach

Kingdoms are the strongly connected components of the teleporter graph. Kosaraju's algorithm finds them in two passes: a DFS over the whole graph records planets in order of finishing time; then, taking planets in decreasing finishing time, a search in the reversed graph from each still unlabelled planet labels exactly one component. The planet that finishes last lies in a source component, which in the reversed graph is a sink, so the search cannot leak into other kingdoms. Both passes are written iteratively to handle components of 10^5 planets.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
