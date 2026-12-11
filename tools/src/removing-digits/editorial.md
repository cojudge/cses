## Approach

Let `steps[v]` be the minimum number of steps from `v` to 0, with `steps[0] = 0`. From `v` we can subtract any non-zero digit of `v`, so `steps[v] = 1 + min(steps[v - d])` over the digits `d` of `v`. Fill the table for `v = 1..n`. Subtracting the smallest digit greedily is wrong, since it can leave many steps.

## Complexity Analysis

- **Time Complexity:** O(n log n) (each number has O(log n) digits)
- **Space Complexity:** O(n)
