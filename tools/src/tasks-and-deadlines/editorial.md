## Approach

The total reward is `sum(d[i]) - sum(f[i])`, and the deadlines do not depend on the order, so we must minimise the sum of finishing times. The classic rule (shortest processing time first) does that: swapping two adjacent tasks where the longer comes first strictly lowers the sum. Deadlines are irrelevant for the order. The result can be negative and reaches about 2·10^17 in magnitude for the sum of finishing times, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
