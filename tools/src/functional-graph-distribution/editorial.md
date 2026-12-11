## Approach

In a functional graph every component contains exactly one directed cycle, so `k` components means `k` cycles. Fix the number `j` of nodes lying on cycles. They can be any `C(n, j)` of the nodes, and the edges among them form a permutation, which has exactly `k` cycles in `c(j, k)` ways; these are the unsigned Stirling numbers of the first kind, with `c(j, k) = c(j−1, k−1) + (j−1)·c(j−1, k)`. Every other node belongs to a tree hanging off a cycle node, so the non-cycle edges form a forest on all `n` nodes rooted at the `j` chosen nodes. By the generalised Cayley formula there are `j · n^(n−j−1)` such forests (1 when `j = n`). Hence the answer for `k` is `Σ_j c(j, k) · C(n, j) · j · n^(n−j−1)`. Build the Stirling rows one at a time and add each row's contribution immediately, so only O(n) memory is needed.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n)
