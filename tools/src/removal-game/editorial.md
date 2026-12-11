## Approach

Let `diff[l][r]` be the best value of (current player's score minus the opponent's score) when only `x[l..r]` remains. With one number, `diff = x[l]`. Otherwise the player takes an end and the opponent then faces the rest: `diff[l][r] = max(x[l] - diff[l+1][r], x[r] - diff[l][r-1])`. If `S` is the total of all numbers, player 1's score is `(S + diff[0][n-1]) / 2`. Iterate by increasing interval length and keep a single row. Use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n)
