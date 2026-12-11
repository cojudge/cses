## Approach

Let `h[t]` be one plus the length of the `t`-th zero gap (before the first one, between consecutive ones, and after the last one). Substrings with no ones lie inside a single gap, contributing the triangular numbers of its length. A substring containing ones `i … i+k−1` can start in `h[i−1]` ways and end in `h[i+k−1]` ways, so the count for each `k ≥ 1` is the autocorrelation `Σ_t h[t]·h[t+k]` of the gap sequence; all of these values appear in a single convolution of `h` with its reversal.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the convolution
- **Space Complexity:** O(n)
