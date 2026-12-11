## Approach

With prefix xors `p[0] = 0, p[1], ..., p[n]`, the subarray xors are exactly the values `p[i] xor p[j]` for `i < j`. All prefixes are below `2^20`, so let `cnt[v]` be the number of prefixes equal to `v` and compute the xor convolution `pairs[w] = Σ cnt[u] · cnt[u xor w]` with the fast Walsh–Hadamard transform (transform, square pointwise, transform back). Every `w ≠ 0` with `pairs[w] > 0` is an answer. For `w = 0` the convolution also counts pairing a prefix with itself, so `0` is an answer only if some prefix value occurs at least twice. Counts reach about `4·10^10`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + V log V), with V = 2^20
- **Space Complexity:** O(V)
