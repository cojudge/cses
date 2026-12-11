## Approach

During the first trip around the circle the children `2, 4, ..., 2⌊n/2⌋` are removed, so if `k ≤ ⌊n/2⌋` the answer is `2k`. Otherwise `⌈n/2⌉` children remain and we need the `(k − ⌊n/2⌋)`-th removal of a smaller game, which we solve recursively and translate back. If `n` is even, the survivors `1, 3, ..., n−1` continue exactly like a fresh game, so label `r` becomes `2r − 1`. If `n` is odd, child `n` survives the end of the first pass and is skipped next, so the new circle is `n, 1, 3, ..., n−2`: label 1 maps to `n` and label `r > 1` to `2r − 3`. The size halves at every step, so each query takes O(log n).

## Complexity Analysis

- **Time Complexity:** O(q log n)
- **Space Complexity:** O(log n) per query
