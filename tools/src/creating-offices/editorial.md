## Approach

Root the tree and DP over the subtree: for each node, `dp[u][t]` is the maximum number of offices in its subtree given that the nearest selected office in the subtree is at distance `t` from `u` (with `t = d` as the sentinel for "at least `d` away, or none"). Selecting `u` gives state `0`; not selecting it starts from the sentinel state. Merging a child whose nearest selected office is at distance `c` from `u` is compatible exactly when the previous nearest distance `t` and `c` sum to at least `d` (or one of them is the sentinel), and the merged nearest distance is `min(t, c)`; suffix maxima over the child and current tables make each merge linear in `d`. Merge choices are stored per edge and state, so one optimal set is reconstructed top-down from the root's best state. If `d` exceeds the tree diameter (found with two farthest-node searches), a single office is optimal.

## Complexity Analysis

- **Time Complexity:** O(n · d), where `d` is capped by the tree diameter
- **Space Complexity:** O(n · d)
