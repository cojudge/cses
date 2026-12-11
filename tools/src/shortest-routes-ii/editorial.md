## Approach

With at most 500 cities and up to 10^5 queries, precompute the distance between every pair with Floyd–Warshall and answer each query by a table lookup. Initialise the table with 0 on the diagonal, the minimum length over all parallel roads for each pair, and a large "infinity" elsewhere; then for each `k` try every route `i → k → j`. Pick infinity so that adding two of them cannot overflow a 64-bit integer, and print `-1` for pairs that stay at infinity.

## Complexity Analysis

- **Time Complexity:** O(n^3 + m + q)
- **Space Complexity:** O(n^2)
