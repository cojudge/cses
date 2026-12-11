## Approach

All values are below `2^20`. The condition `x | y = x` means that `y` is a bitwise subset of `x`, and `x & y = x` means that `y` is a superset of `x`. Build a frequency table `cnt` and compute two sum-over-subsets transforms with the standard bit-by-bit DP: `sub[m]` is the number of elements that are subsets of `m`, and `sup[m]` the number that are supersets of `m`. The third count is the complement: `y` has no common bit with `x` exactly when `y` is a subset of `~x` (within 20 bits), so the answer is `n − sub[~x]`.

## Complexity Analysis

- **Time Complexity:** O(n + V log V), with V = 2^20
- **Space Complexity:** O(V)
