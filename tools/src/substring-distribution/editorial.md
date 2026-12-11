## Approach

Walk the suffix array with its LCP array. As in counting all distinct substrings, suffix `sa[i]` contributes exactly the new substrings of lengths `lcp[i] + 1, ..., n − sa[i]`, one of each length, since shorter prefixes were already seen with the previous suffix. So every suffix adds `+1` on a contiguous range of lengths. Record the ranges in a difference array and take prefix sums to obtain the count for every length. (In a suffix automaton, state `v` similarly covers the lengths `len(link(v)) + 1 .. len(v)`.)

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
