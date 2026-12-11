## Approach

Fix the ordering of the vertices by their labels and orient every edge from its smaller endpoint to its larger endpoint. Along any directed path the labels strictly increase at every step, so returning to the starting vertex would require a strictly larger label than itself — impossible. Hence the oriented graph is acyclic for every undirected input graph, with no search or exploration needed.

## Complexity Analysis

- **Time Complexity:** O(m)
- **Space Complexity:** O(1) besides the input
