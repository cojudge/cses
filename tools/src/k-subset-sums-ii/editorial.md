## Approach

Sort the array. Subsets of size `m` are increasing position tuples; start from the smallest tuple `(0, 1, …, m−1)`. From any tuple, the next ones are obtained by incrementing a position by one: to enumerate each tuple once, from a state whose last changed position is `p` with current index `idx` and limit, generate the same `p` incremented again (up to its limit) and the switch to position `p−1` incremented to `p`. A min-heap keyed by subset sum pops these states in increasing order, giving the `k` smallest sums.

## Complexity Analysis

- **Time Complexity:** O(n log n + k log k) for sorting and heap generation
- **Space Complexity:** O(n + k)
