## Approach

Fill the grid column by column. The state between two columns is a bitmask of the `n` cells of the next column that are already covered by horizontal dominoes sticking out of the current one. For a given incoming mask, enumerate all ways to finish the current column with a short DFS over its rows. A covered cell is skipped. A free cell either starts a horizontal domino, which sets its bit in the outgoing mask, or, together with the free cell below it, forms a vertical domino. This gives a list of transitions `mask → next mask`, computed once. Then run `m` steps of the DP `ways[next] += ways[mask]` modulo `10^9 + 7`, starting from the empty mask. The answer is the number of ways to end with the empty mask, since nothing may stick out of the last column.

## Complexity Analysis

- **Time Complexity:** O(m · T), where T ≤ 3^n bounds the number of mask transitions (much smaller in practice for n = 10)
- **Space Complexity:** O(T + 2^n)
