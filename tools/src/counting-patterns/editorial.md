## Approach

Build the suffix array of the string by prefix doubling. Every occurrence of a pattern `p` is the start of a suffix beginning with `p`, and in sorted order these suffixes form one contiguous block. Two binary searches find the block: the first suffix that is not smaller than `p`, and the first suffix after it that no longer starts with `p`. The number of occurrences is the block size; overlapping occurrences are counted automatically, unlike "count non-overlapping matches" library functions. (In a suffix automaton, the answer is the number of end positions stored in the state reached by reading `p`.)

## Complexity Analysis

- **Time Complexity:** O(n log² n + Σ|p| log n)
- **Space Complexity:** O(n)
