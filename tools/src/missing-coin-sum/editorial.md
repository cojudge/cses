## Approach

Sort the coins and maintain `reach`: every sum in `1..reach` can be formed using the coins processed so far. When the next coin `c` satisfies `c ≤ reach + 1`, adding it extends the range to `reach + c`. If `c > reach + 1`, nothing can make `reach + 1` (all remaining coins are at least `c`), so that is the answer. If all coins are used, the answer is `reach + 1`.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
