## Approach

There are `2^n` subsets but their sums lie in `[0, Σx]` with `Σx ≤ 2^n − 2`, so by pigeonhole two distinct subsets share a sum; deleting their intersection yields two disjoint non-empty equal-sum subsets. Find such a collision incrementally: maintain a hash map from subset sum to a representative mask over the sorted elements, inserting sums with the next element and extracting the disjoint parts when a sum repeats. For near-superincreasing instances (where subset sums are too numerous), run a signed (+1/0/−1) assignment DP over the smaller half — collisions there, or negated matches against the other half found by bounded DFS, likewise yield disjoint equal-sum parts — with the uncapped incremental search as a last resort.

## Complexity Analysis

- **Time Complexity:** O(n · number of distinct subset sums) for the incremental passes (capped), plus the signed-half DP proportional to its distinct signed sums
- **Space Complexity:** O(number of distinct subset sums)
