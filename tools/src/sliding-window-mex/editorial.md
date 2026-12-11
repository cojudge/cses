## Approach

A window of `k` elements cannot contain all of `0..k`, so its mex is at most `k` and larger values can be ignored. Keep a count for each value in `0..k` and a min-heap of values that may be missing. When a value's count drops to 0 it is pushed onto the heap. To answer, pop heap entries whose count is positive again (lazy deletion) until the top is truly missing; that top is the mex. A value can be pushed once per time it leaves the window, so the total heap work is O(n log n).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
