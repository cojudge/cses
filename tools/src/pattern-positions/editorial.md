## Approach

Build the suffix array of the string. The suffixes that start with a pattern `p` form one contiguous block of the suffix array, found by two binary searches. The first occurrence of `p` is the smallest starting index among them. To get that minimum in O(1), precompute a sparse table of range minimums over the suffix array. Print the minimum plus one (positions are 1-indexed), or `-1` for an empty block. (In a suffix automaton, store for each state the first end position of its substrings: the answer is `firstEnd − |p| + 2`.)

## Complexity Analysis

- **Time Complexity:** O(n log² n + Σ|p| log n)
- **Space Complexity:** O(n log n)
