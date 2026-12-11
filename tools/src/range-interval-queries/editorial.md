## Approach

Write each answer as `F(b) − F(a − 1)`, where `F(p)` is the number of positions `i ≤ p` with `c ≤ x[i] ≤ d`. All these `F` evaluations can be answered offline: sort them by `p` and sweep `p` from left to right, inserting `x[p]` into a Fenwick tree indexed by compressed value. `F(p)` is then the number of inserted values whose rank lies in the compressed range of `[c, d]`, which is two prefix queries. Query bounds `c` and `d` need not occur in the array, so map them with `lower_bound` and `upper_bound`. A merge sort tree answers the queries online in O(log² n) as an alternative.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n + q)
