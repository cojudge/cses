## Approach

The Erdős–Szekeres theorem says every permutation of more than `k²` numbers has an increasing or a decreasing subsequence of length `k + 1`, so the answer is `IMPOSSIBLE` when `n > k²`. Otherwise, cut the values into blocks of `k` consecutive numbers, the first block being the largest values `n−k+1..n`. Write each block in increasing order and the blocks one after another. An increasing subsequence cannot use two blocks, because later blocks hold smaller values, so the longest one is a full block of length `k`; a full block exists because `n ≥ k`. A decreasing subsequence takes at most one element per block, so its length is the number of blocks `⌈n/k⌉ ≤ k`. The longest monotone subsequence therefore has exactly `k` elements.

## Complexity Analysis

- **Time Complexity:** O(n) per test
- **Space Complexity:** O(n)
