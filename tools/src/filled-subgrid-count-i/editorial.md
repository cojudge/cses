## Approach

For each cell, let `dp[i][j]` be the side length of the largest monochromatic square ending at `(i, j)` (with its bottom-right corner there). If the cells above, to the left and diagonally above-left all carry the same letter as `(i, j)`, this square is one plus the minimum of the three neighbouring `dp` values; otherwise it is `1`. Every side length from `1` up to `dp[i][j]` gives a distinct monochromatic square ending at `(i, j)`, so adding `dp[i][j]` to the count of its letter accounts for all of them. Only the previous row of the DP table is needed.

## Complexity Analysis

- **Time Complexity:** O(n^2) for the single pass over the grid
- **Space Complexity:** O(n + k)
