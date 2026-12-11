## Approach

Keep the free-room counts in a segment tree storing the maximum in each segment. To place a group, walk down from the root always preferring the left child whose maximum is at least the group's size; this reaches the leftmost hotel that fits, or reports failure when the root maximum is too small. Then decrease that leaf by the group size and refresh its ancestors.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n)
