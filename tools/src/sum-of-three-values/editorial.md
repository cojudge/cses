## Approach

Sort the values together with their original positions. For every smallest element `i`, search the remaining suffix for two values summing to `x - a[i]` with two pointers: move the left pointer up when the sum is too small and the right pointer down when it is too large. Because the three indices in sorted order are distinct, the positions are automatically different. Print the stored original positions, not the sorted indices.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n)
