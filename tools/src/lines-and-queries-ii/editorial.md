## Approach

Build a Li Chao tree over the integer positions `0..10^5`. A line active on `[l, r]` is inserted like a segment-tree range update. It is placed into each of the O(log X) nodes whose ranges exactly tile `[l, r]`, and inside each of them it is inserted the usual Li Chao way: keep the winner at the midpoint and push the loser into the one child where it may still win. Every line found on the path from the root to leaf `x` is therefore active at `x`, and the best active line at `x` is somewhere on that path. A query takes the maximum along the path. If no node on the path holds a line, no line is active and the answer is `NO`. Use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(log² X) per insertion and O(log X) per query, with X = 10^5
- **Space Complexity:** O(X)
