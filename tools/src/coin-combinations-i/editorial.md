## Approach

Let `ways[s]` count ordered sequences of coins summing to `s`, with `ways[0] = 1`. Classify each sequence by its last coin `c`: removing it leaves an ordered sequence for `s - c`, so `ways[s] = sum of ways[s - c]` over all coins `c <= s`, modulo 10^9+7. The loop over sums must be the outer loop; putting coins outside would count combinations instead of orderings.

## Complexity Analysis

- **Time Complexity:** O(n · x)
- **Space Complexity:** O(x)
