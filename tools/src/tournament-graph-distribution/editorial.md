## Approach

The strongly connected components of a tournament are linearly ordered: between two components all edges point the same way, and the condensation is itself a tournament without cycles, i.e. transitive. So a tournament with `k` components is described by choosing the node set of the top component (the one that beats everyone else), a strongly connected tournament on it, and a tournament with `k − 1` components on the remaining nodes. All edges from the top component to the rest are then forced. With `S(i)` the number of strongly connected tournaments on `i` labelled nodes, this gives `D(m, k) = Σ_i C(m, i) · S(i) · D(m − i, k − 1)`, with `D(0, 0) = 1`. The same decomposition, summed over all `k`, yields `S`: `S(m) = 2^(m(m−1)/2) − Σ_{i<m} C(m, i) · S(i) · 2^((m−i)(m−i−1)/2)`.

## Complexity Analysis

- **Time Complexity:** O(n³) (about n³/6 multiply-adds)
- **Space Complexity:** O(n²)
