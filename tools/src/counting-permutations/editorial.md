## Approach

Apply inclusion-exclusion over the adjacencies `{i, i+1}` that appear as neighbours in the permutation. Forcing a specific set of `k` adjacencies glues the values into `n-k` blocks; if the forced adjacencies form `t` blocks, there are `C(k-1, t-1) * C(n-k, t)` such sets (choose the block lengths and place the blocks with at least one unforced adjacency between them), each non-singleton block — an interval of consecutive values — can appear in increasing or decreasing order (`2^t` orientations), and the blocks permute in `(n-k)!` ways. Summing with sign `(-1)^k` over all `k` and `t`, with factorials and inverse factorials for the binomials, gives the count of permutations with no bad adjacency.

## Complexity Analysis

- **Time Complexity:** O(n^2) for the double sum (each term O(1) via factorials)
- **Space Complexity:** O(n)
