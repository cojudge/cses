## Approach

Meet in the middle over pairs. Iterate `k` upward; for each pair `(k, l)` with `l > k`, look up `x - a[k] - a[l]` among stored pairs `(i, j)` whose second index `j` is smaller than `k`. After finishing all `l` for this `k`, add the pairs `(i, k)` for `i < k`. Since every stored pair has both indices below `k` and the current pair has both indices at least `k`, the four positions are always distinct. Storing only one pair per sum is enough.

## Complexity Analysis

- **Time Complexity:** O(n^2) expected
- **Space Complexity:** O(n^2)
