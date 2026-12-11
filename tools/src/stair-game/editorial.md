## Approach

View each ball as a token that only moves one stair down per move, and pair up successive moves on the same token. A move from an odd stair `k` to `k-1` can always be mirrored in effect by the previous move that placed balls on `k`, so piles on odd-numbered stairs never change the outcome under optimal play. The game therefore reduces to Nim with heaps equal to the pile sizes on even-numbered stairs `2, 4, 6, ...`: the first player wins exactly when the xor of those piles is nonzero.

## Complexity Analysis

- **Time Complexity:** O(sum of n) over all test cases
- **Space Complexity:** O(1) besides input and output buffers
