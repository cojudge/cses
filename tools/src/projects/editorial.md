## Approach

This is weighted interval scheduling. Sort the projects by their last day and let `best[i]` be the largest reward you can collect using only the first `i` projects in that order. For project `i` there are two choices: skip it (`best[i−1]`), or take it. If you take it, the other chosen projects must all end strictly before its first day. The sorted end days are monotone, so a binary search finds how many projects `j` satisfy this, and taking project `i` gives `best[j] + p[i]`. The days are shared resources, so "strictly before" matters: two projects that meet on the same day conflict. Totals reach `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
