## Approach

Let `pos[x]` be the position of `x`. A round ends after collecting `x` exactly when `x + 1` lies to the left of `x`, so the number of rounds is `1 +` the number of `x` with `pos[x+1] < pos[x]`. That is one plus the number of descents of the inverse permutation. Inversion is a bijection on permutations, so the answer for `k` is the Eulerian number `A(n, k−1)`: the number of permutations of `n` elements with `k−1` descents. Inserting the value `m` into a permutation of `m−1` elements, either at the end or inside a descent, keeps the descent count. The other `m − d` gaps (inside an ascent, or at the front) add one descent. This gives `A(m, d) = (d+1)·A(m−1, d) + (m−d)·A(m−1, d−1)`. Keep one row at a time, modulo `10^9 + 7`.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n)
