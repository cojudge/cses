## Approach

Write the unknown increasing weights through their gaps: with `d[k]` the positive gap before coin `k`, the left-minus-right stack difference equals a positive combination of the suffix balances `B[k] = #(left coins ≥ k) − #(right coins ≥ k)`, one term `d[k]·B[k]` per gap. Hence the left stack is certainly heavier exactly when every `B[k] ≥ 0` and some `B[k] > 0`, the right stack is certainly heavier exactly when every `B[k] ≤ 0` and some `B[k] < 0`, and otherwise a sufficiently large gap of the appropriate sign makes either outcome possible. Moving coin `c` to a stack adds `+1` (left) or `−1` (right) to the prefix `B[1..c]`, so a lazy segment tree storing the global minimum and maximum of `B` answers each move in O(log n).

## Complexity Analysis

- **Time Complexity:** O(n log n) for the n prefix updates
- **Space Complexity:** O(n)
