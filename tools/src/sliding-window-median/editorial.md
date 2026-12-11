## Approach

The required median is the `⌈k/2⌉`-th smallest element of the window. Compress the values to ranks and keep the window in a Fenwick tree of counts: adding or removing an element is one point update, and the `⌈k/2⌉`-th smallest is found by descending the tree with binary lifting (take the largest prefix whose count is still below the target). An equivalent approach keeps two balanced multisets for the lower and upper halves. Note that for even `k` the smaller of the two middle elements is required.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
