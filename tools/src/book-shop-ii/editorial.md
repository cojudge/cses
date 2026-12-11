## Approach

This is a bounded knapsack: `dp[w]` is the maximum number of pages obtainable by spending exactly `w`. Binary splitting turns each book's copies (capped by what the budget allows) into bundles of `1, 2, 4, …` copies — every feasible copy count is a sum of distinct bundle sizes — after which a standard descending 0/1 knapsack over the bundles gives the optimum for the full budget.

## Complexity Analysis

- **Time Complexity:** O(x · Σ log kᵢ) for the bundle knapsack loops
- **Space Complexity:** O(x)
