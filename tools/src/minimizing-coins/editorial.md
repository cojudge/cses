## Approach

Let `best[s]` be the fewest coins that sum to `s`, with `best[0] = 0` and everything else infinity. For each sum, try every coin as the last one: `best[s] = min(best[s - c] + 1)` over coins `c <= s` with a reachable remainder. If `best[x]` is still infinity the sum is impossible. Greedy (largest coin first) is wrong for general coin sets.

## Complexity Analysis

- **Time Complexity:** O(n · x)
- **Space Complexity:** O(x)
