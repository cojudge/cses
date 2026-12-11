## Approach

Use the bipartite b-matching network of the unweighted puzzle (source to rows with capacity `a[i]`, rows to columns with capacity 1, columns to sink with capacity `b[j]`), but give each row-to-column edge cost `−c[i][j]`. A minimum-cost flow saturating the demand then maximizes the collected coins; successive shortest paths with Dijkstra and potentials computes it, and the used edges are read back from residual capacities. If the flow cannot saturate the demand, the answer is `-1`.

## Complexity Analysis

- **Time Complexity:** O(flow · E log V) with successive shortest paths, easily fast for n ≤ 50
- **Space Complexity:** O(n²)
