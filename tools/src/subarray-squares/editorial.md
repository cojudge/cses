## Approach

Let `S` be the prefix sums and `dp[t][i]` the minimum cost of splitting the first `i` elements into `t` subarrays. The last cut after position `j` gives `dp[t][i] = min_j dp[t-1][j] + (S[i] - S[j])^2`; expanding the square turns the inner minimum into lines `y = (-2 * S[j]) * X + (dp[t-1][j] + S[j]^2)` evaluated at `X = S[i]`, plus `S[i]^2`. All values are positive, so prefix sums strictly increase: slopes arrive in decreasing order and queries in increasing order, and a deque convex hull trick maintains the lower envelope in amortized constant time per step, with exact `__int128` cross-multiplication for redundancy tests. Costs fit in 64 bits (at most about 9·10^16).

## Complexity Analysis

- **Time Complexity:** O(k · n)
- **Space Complexity:** O(n)
