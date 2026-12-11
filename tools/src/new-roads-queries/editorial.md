## Approach

Roads are only added, so connectivity between a queried pair is monotone in the day: once connected, the pair stays connected. Each query's first connecting day can therefore be binary searched in `[0, m]`, and all queries are searched in parallel — in each round they are grouped by their midpoint day, the roads are swept once in order with a disjoint-set union, and each query narrows its interval according to whether its endpoints are connected at its midpoint. Queries that are never connected keep the answer `-1` (a query with `a = b` is connected at day `0`). About `log m` sweeps of all roads and queries suffice.

## Complexity Analysis

- **Time Complexity:** O((m + q) log m · α(n))
- **Space Complexity:** O(n + m + q)
