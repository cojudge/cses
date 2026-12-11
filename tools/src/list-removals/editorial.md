## Approach

Keep a Fenwick tree over the original positions containing `1` for each element still present. The element to remove is the one whose rank among the present elements equals the given position `p[i]`; a binary-lifting search finds the smallest index whose prefix sum reaches `p[i]`. Print that element and change its entry to `0`.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
