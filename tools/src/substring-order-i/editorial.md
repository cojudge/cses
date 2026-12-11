## Approach

List the distinct substrings by walking the suffix array. Suffix `sa[i]` has prefixes of lengths `1 .. n − sa[i]`. Those of length at most `lcp[i]` (the LCP with the previous suffix) were already listed, while the ones of lengths `lcp[i] + 1 .. n − sa[i]` are new. The new ones are larger than every substring listed before (the suffixes are sorted) and increase with their length. So the lexicographic list is exactly these groups, one suffix after another. Skip whole groups while `k` exceeds their size; inside the right group the answer is the prefix of length `lcp[i] + k` of the current suffix. `k` can reach `5·10^9`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
