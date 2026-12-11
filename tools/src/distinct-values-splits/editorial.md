## Approach

Let `dp[i]` be the number of valid splits of the first `i` elements, with `dp[0] = 1`, and keep prefix sums of `dp`. A sliding window maintains the smallest left border `L` such that the segment `x[L..i]` has distinct values (never moving `L` past the previous occurrence of the current value). The last segment of a split of the first `i` elements can start anywhere in `L..i`, so `dp[i]` is the sum of `dp[L−1..i−1]`, obtained in O(1) from the prefix sums, all modulo `1,000,000,007`.

## Complexity Analysis

- **Time Complexity:** O(n) expected time for the single sliding-window pass with hash-map updates
- **Space Complexity:** O(n)
