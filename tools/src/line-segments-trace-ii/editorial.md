## Approach

Segment `i` is the line `y = s·x + (y1 − s·x1)` with integer slope `s = (y2 − y1)/(x2 − x1)`, restricted to `x1 ≤ x ≤ x2`. Use a Li Chao tree over the positions `0..m`. A segment is inserted like a range update: it goes into each of the O(log m) nodes that exactly cover `[x1, x2]`. Inside such a node it is inserted the usual Li Chao way: the node keeps whichever line is higher at its midpoint, and the other line continues into the one child where it can still win. Then every line stored on the path from the root to leaf `x` covers `x`, so the answer is the maximum over that path, or `−1` if the path holds no line. All values are exact 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log² m + m log m)
- **Space Complexity:** O(m)
