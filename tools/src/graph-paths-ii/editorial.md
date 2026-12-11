## Approach

Define the `(min, +)` product of matrices as `C[i][j] = min_t (A[i][t] + B[t][j])`. If `A` holds shortest walks with exactly `x` edges and `B` those with exactly `y` edges, then `C` holds shortest walks with exactly `x + y` edges. This product is associative, so the `k`-th power of the weight matrix can be computed by repeated squaring. The identity element has 0 on the diagonal (walks with zero edges) and "no walk" elsewhere. Using 0 on the diagonal of the weight matrix itself would wrongly allow waiting in place, giving "at most `k` edges". Weights reach `10^9 · 10^9 = 10^18`, which fits in a signed 64-bit integer; keep "no walk" as a separate marker so it is never added.

## Complexity Analysis

- **Time Complexity:** O(n³ log k)
- **Space Complexity:** O(n²)
