## Approach

Every substring is a prefix of some suffix. Sort the suffixes (suffix array) and compute, with Kasai's algorithm, the longest common prefix `lcp[i]` of each suffix with the previous one in sorted order. The prefixes of suffix `sa[i]` of length at most `lcp[i]` already appeared as prefixes of the previous suffix; the remaining `(n − sa[i]) − lcp[i]` prefixes are new. Prefixes shared with earlier suffixes further up are also shared with the previous one, because the suffixes are sorted. Summing gives the answer `n(n+1)/2 − Σ lcp`, which can reach `5·10^9`, so use 64-bit integers. (Equivalently, in a suffix automaton the answer is `Σ (len(v) − len(link(v)))`.)

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
