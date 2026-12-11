## Approach

Model a state as the pair of amounts in the two containers. The six legal operations (fill, empty, pour either way) are edges whose weights are the amounts of water they transfer — all positive, so Dijkstra's algorithm on this graph yields, for every state, the minimum total amount of moved water reaching it. Any state with amount `x` in container A is a goal; taking the cheapest such state and following predecessor links back to `(0, 0)` gives an optimal move sequence, and unreachable goals (for instance when `x` is not a multiple of `gcd(a, b)`) mean the answer is `-1`.

## Complexity Analysis

- **Time Complexity:** O(a·b log(a·b)) for Dijkstra over the (a+1)(b+1) states
- **Space Complexity:** O(a·b) for distances and predecessor links
