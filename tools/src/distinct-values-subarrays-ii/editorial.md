## Approach

For each right end `r`, the set of left ends giving at most `k` distinct values is a contiguous range `[left, r]`, and `left` never decreases as `r` grows. Maintain a window with counts per value; after adding `x[r]`, advance `left` while the window holds more than `k` distinct values, then add `r - left + 1` to the answer. The answer reaches about 2·10^10, so use 64-bit integers outside Python.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)
