## Approach

Store the array in a segment tree where each node holds the minimum of its segment. Replacing a value updates one leaf and recomputes the minimum on the path to the root; a range query takes the minimum of the O(log n) nodes that partition the interval. Unlike sums, the minimum operation is not invertible, so a Fenwick tree cannot replace the segment tree here.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
