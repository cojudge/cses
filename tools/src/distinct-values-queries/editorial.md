## Approach

Count every value at its first occurrence inside the range: position `i` contributes to the query `[a, b]` exactly when `a ≤ i ≤ b` and the previous occurrence of `x[i]` lies before `a` (`prev[i] < a`). This is a two-dimensional count that can be done offline. Sort the queries by `a` and the positions by `prev[i]`. While sweeping `a` upwards, mark every position with `prev[i] < a` in a Fenwick tree over positions. The answer is the number of marked positions in `[a, b]`. (Sorting by `b` and keeping only the last occurrence of every value marked works equally well.)

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n + q)
