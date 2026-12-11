## Approach

Model the choice as a flow network: a source connects to each row with capacity `a[i]`, each row to each column with capacity 1, and each column to a sink with capacity `b[j]`. Integrality of flow gives a 0/1 matrix whose row and column sums match the demands exactly when the maximum flow saturates both sides; the used row-to-column edges are read back from residual capacities. If the sums differ or the flow falls short, the answer is `-1`.

## Complexity Analysis

- **Time Complexity:** O(maxflow) with Dinic on a unit-capacity bipartite network, easily fast for n ≤ 50
- **Space Complexity:** O(n²)
