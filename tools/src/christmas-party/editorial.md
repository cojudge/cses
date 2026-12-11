## Approach

The distributions are exactly the derangements of `n` gifts: permutations with no fixed point. Let `D[k]` be their number. Gift `k` can go to any of `k-1` other children; either that child does not receive gift `k` in return, leaving a derangement of the remaining `k-1` gifts, or the two children swap gifts, leaving a derangement of the remaining `k-2` gifts. Hence `D[k] = (k-1) * (D[k-1] + D[k-2])` with `D[0] = 1` and `D[1] = 0`, computed iteratively modulo `1_000_000_007` keeping only the last two values.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
