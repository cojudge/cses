## Approach

Extend each city with one bit telling whether the coupon has been used, giving `2n` states. A flight `a → b` of price `c` connects `(a, 0) → (b, 0)` and `(a, 1) → (b, 1)` with cost `c`, and `(a, 0) → (b, 1)` with cost `⌊c/2⌋`. All costs are non-negative, so Dijkstra from `(1, 0)` gives the answer as the smaller of the distances to `(n, 0)` and `(n, 1)`. (Equivalently: compute distances from city 1 and, in the reversed graph, to city `n`, and try halving every flight.) Simply halving the most expensive flight on the ordinary shortest route is wrong, and totals need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + m) log m)
- **Space Complexity:** O(n + m)
