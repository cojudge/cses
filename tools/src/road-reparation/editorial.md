## Approach

The cheapest set of roads connecting all cities is a minimum spanning tree. Kruskal's algorithm sorts the roads by cost and adds a road whenever it joins two different components, tracked with a union-find structure; by the cut property each such road belongs to some minimum spanning tree. If fewer than `n − 1` roads were added, the graph is disconnected and the answer is `IMPOSSIBLE`. The total can reach about 10^14, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(m log m)
- **Space Complexity:** O(n + m)
