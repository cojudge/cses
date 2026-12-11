## Approach

With `n ≤ 20`, a DP over all `2^n` subsets of people works. For a subset `S`, store the pair `(rides, last)`: the minimum number of rides that carries exactly the people in `S`, and among such schedules the smallest weight in the last, still-open ride. Compare pairs lexicographically: fewer rides is always better, and with equal rides a lighter last ride leaves more room. To compute `S`, try every person `i` in `S` as the one added last to `S \ {i}`: they join the open ride if it stays within `x`, otherwise they start a new ride. Start from the empty set with one empty open ride, i.e. `(1, 0)`; the answer is the ride count for the full set.

## Complexity Analysis

- **Time Complexity:** O(2^n · n)
- **Space Complexity:** O(2^n)
