## Approach

A substring occurs at two different positions exactly when it is a common prefix of two different suffixes. For two suffixes, the longest common prefix is maximal among neighbours in sorted order, so the longest repeating substring has length `max lcp[i]` over the LCP array of the suffix array. It is the prefix of length `lcp[i]` of suffix `sa[i]` for an index `i` achieving the maximum. If the maximum is 0, no letter repeats and the answer is `-1`. Occurrences may overlap (as in `abab` inside `ababab`), which the suffix approach handles naturally.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
