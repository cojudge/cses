## Approach

Sort the coders by skill and insert them one at a time. The state `dp[open][penalty]` counts partial partitions of the processed coders where `open` teams have started (their lowest member placed) but not yet ended. When the skill advances by a gap `g`, every open team accrues `g` penalty. Each new coder either starts a new team, joins one of the open teams, forms a singleton team, or joins an open team and closes it as its highest member (paying no further gap for that team). After all coders, only states with `open = 0` and total penalty at most `x` are valid.

## Complexity Analysis

- **Time Complexity:** O(n² · x) for the insertion DP over open-team counts and penalty budgets
- **Space Complexity:** O(n · x)
