## Approach

Insert the numbers `1, 2, ..., n` in increasing order. When the new largest number `i` is inserted into a permutation of the previous numbers, it forms an inversion with exactly those existing elements placed after it, so the insertion can add any number `t` of new inversions with `0 ≤ t ≤ i-1`, and every choice gives a distinct permutation. Hence `dp_next[j]` is the sum of `dp_prev[j-t]` over that range — a sliding window of width `i` over the previous row, maintained in O(1) per entry — and after all insertions `dp[k]` is the number of permutations of `n` with exactly `k` inversions, modulo `1\,000\,000\,007`. Only inversion counts up to the requested `k` are tracked.

## Complexity Analysis

- **Time Complexity:** O(nk) for the DP rows (at most about 6·10^7 operations at the maximum size)
- **Space Complexity:** O(k)
