## Approach

Split the chosen subset into its positive and negative parts. The negative part, by complementation within the set of all negative elements, contributes `negTotal` plus a subset sum of the absolute values, so both sides reduce to generating the smallest subset sums of a nonnegative sorted array. Those are generated in order by a priority queue over states `(sum, last taken index)`: successors either append the next element or swap the last taken element for the next one, visiting every subset exactly once. The `k` smallest combined sums are then produced by a second heap over index pairs of the two sorted streams.

## Complexity Analysis

- **Time Complexity:** O(n log n + k log k) for sorting and generating/merging the first k sums
- **Space Complexity:** O(n + k)
