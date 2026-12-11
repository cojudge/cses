## Approach

Each method has a direct formula. Adjacent swaps must fix every inversion exactly once, giving the inversion count (Fenwick tree over values). Swapping any two elements sorts each cycle of the permutation `i -> p[i]` in `length - 1` swaps, totalling `n` minus the number of cycles. Moving an element anywhere leaves the unmoved elements in their relative order, so they must form an increasing subsequence, and keeping a longest such subsequence (patience sorting) is optimal. Moving elements to the front leaves the unmoved elements as a suffix of the final sorted array — the largest values in increasing order — so scan values downward from `n` while their positions keep decreasing and move all the rest.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the inversion count and LIS computations
- **Space Complexity:** O(n)
