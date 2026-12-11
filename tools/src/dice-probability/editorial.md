## Approach

Run a dynamic program over the throws: `dp[s]` is the probability that the throws made so far sum to `s`. One more throw spreads each probability equally over the six sums `s+1` through `s+6`. After `n` throws, add the probabilities for sums between `a` and `b` and print the result rounded to six decimal places.

## Complexity Analysis

- **Time Complexity:** O(n^2) (there are O(n) reachable sums per throw, each with 6 transitions)
- **Space Complexity:** O(n)
