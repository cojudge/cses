## Approach

Swap the order of summation: instead of summing the number of distinct values over all subarrays, sum over each distinct value `v` the number of subarrays containing `v` at least once. For a fixed `v`, the subarrays avoiding it are exactly the subarrays inside the gaps between consecutive occurrences of `v` (including the two end gaps), contributing `gap·(gap+1)/2` each. Subtracting this avoidance count, summed over all values with a hash map of last occurrence positions, from `(number of distinct values) × (total number of subarrays)` gives the answer.

## Complexity Analysis

- **Time Complexity:** O(n) expected time for the scan and hash-map updates
- **Space Complexity:** O(number of distinct values)
