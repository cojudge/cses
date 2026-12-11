## Approach

Let `A` be the adjacency matrix (`A[a][b]` = number of edges `a → b`). Entry `(i, j)` of `A^k` is the number of walks with exactly `k` edges from `i` to `j`, because each matrix multiplication extends walks by one edge and sums over the middle node. Compute `A^k` by repeated squaring, using O(log k) matrix multiplications of size `n × n`, and print entry `(1, n)`. Reduce modulo `10^9+7` after each product. A product of two reduced values is below `2^63`, but it overflows 32-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n³ log k)
- **Space Complexity:** O(n²)
