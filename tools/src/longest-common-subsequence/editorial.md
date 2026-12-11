## Approach

Let `len[i][j]` be the LCS length of the suffixes `a[i..]` and `b[j..]`. If `a[i] == b[j]` then `len[i][j] = 1 + len[i+1][j+1]`, otherwise it is `max(len[i+1][j], len[i][j+1])`. Starting from `(0, 0)` walk forward: when the elements match take them, otherwise move in the direction with the larger value. This reconstructs a subsequence in the correct order directly. Since several subsequences may exist, the judge uses a checker that verifies the printed sequence.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(n · m)
