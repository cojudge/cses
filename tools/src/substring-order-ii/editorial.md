## Approach

Build the answer one letter at a time, keeping the block `[lo, hi)` of the suffix array whose suffixes start with the current prefix `P` (of length `d`). Among all substrings starting with `P`, the copies of `P` itself come first, one per occurrence, so `hi − lo` of them. If `k` is at most that, the answer is `P`. Otherwise skip them and look at the extensions. Inside the block, the suffixes are grouped by their next character `s[sa[i] + d]` in increasing order, and each group is found by binary search. The group for character `c` contains `Σ (n − sa[i] − d)` substrings that start with `P + c`, computed in O(1) from prefix sums of suffix lengths. Skip groups while `k` is larger, then descend into the right one. Each step adds one letter, and `k` needs 64 bits.

## Complexity Analysis

- **Time Complexity:** O(n log n + |answer| · σ log n), with σ = 26
- **Space Complexity:** O(n)
