## Approach

Relabel positions by their `a` value so that `a` becomes the identity and `b` becomes a derangement `d`; we need a permutation `c` with `c[v] != v` and `c[v] != d[v]`. Decompose `d` into cycles and concatenate them (long cycles first), letting `c[v]` be the predecessor of `v` in this grand cycle: inside a long cycle the predecessor is neither `v` nor `d[v]`, and across cycle boundaries it comes from a different cycle. The only failures are 2-cycles `(x, y)`, where the predecessor of `y` is `x = d[y]`; with at least two 2-cycles their `c` values are rotated among themselves, and with exactly one 2-cycle the `c` values of `y` and of the last element of the preceding long cycle are swapped. For `n = 2` the single 2-cycle leaves no allowed value at all, which is the only impossible case.

## Complexity Analysis

- **Time Complexity:** O(n) for the cycle decomposition and relabelling
- **Space Complexity:** O(n)
