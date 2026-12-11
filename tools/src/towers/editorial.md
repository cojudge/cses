## Approach

Greedily place every cube on the tower whose top is the smallest one that is still strictly larger than the cube; if there is none, start a new tower. Replacing that top by the cube keeps the list of tops sorted, so a binary search (`bisect_right`, because equal sizes may not be stacked) finds the position. The number of towers equals the length of the longest non-decreasing subsequence.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
