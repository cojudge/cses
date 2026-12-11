## Approach

This is the 0/1 knapsack problem. Let `best[b]` be the maximum pages obtainable with total price at most `b`, initially 0. For each book with price `h` and pages `s`, update `best[b] = max(best[b], best[b - h] + s)` for `b` from `x` down to `h`. Going downwards guarantees every book is used at most once. The answer is `best[x]`. A greedy by pages-per-price fails.

## Complexity Analysis

- **Time Complexity:** O(n · x)
- **Space Complexity:** O(x)
