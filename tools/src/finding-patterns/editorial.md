## Approach

Preprocess the string once so that each pattern can be checked in time proportional to its length (times a logarithm). In a suffix array, the suffixes are sorted, so the suffixes that start with a pattern `p` form one contiguous block. A binary search comparing `p` with the first `|p|` characters of the middle suffix finds that block, and `p` occurs iff the block is non-empty. Build the suffix array by prefix doubling: sort suffixes by their first `2^j` characters using the ranks of the previous round. (A suffix automaton is an alternative: `p` occurs iff it can be read along its transitions from the start state.) Searching for each pattern naively in the whole string would cost O(n) per pattern, too slow for `5·10^5` patterns.

## Complexity Analysis

- **Time Complexity:** O(n log² n + Σ|p| log n)
- **Space Complexity:** O(n)
