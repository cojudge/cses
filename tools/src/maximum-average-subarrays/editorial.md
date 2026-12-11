## Approach

With prefix sums `P`, the average of subarray `j+1..i` is `(P[i] - P[j]) / (i - j)`, the slope from prefix point `(j, P[j])` to `(i, P[i])`. Maintain the upper and lower convex hulls of prefix points seen so far; the maximum slope to the query point is attained on one of the two chains. On each chain the orientation signs `orient(Q, p_k, p_{k+1})` change at most once, so the tangent point is located by binary search, and endpoints plus transition neighbours are compared exactly (ties go to the smallest `j`, i.e. the longest subarray). Hulls are updated incrementally as points arrive in increasing `x`, each point entering and leaving each hull once; all comparisons use exact integer cross-multiplication (`__int128`).

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
