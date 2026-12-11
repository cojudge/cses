## Approach

Track the effect of appending bits through gains: appending `c` to a string creates `T - snap_c` new distinct subsequences, where `T` is the current count including the empty subsequence and `snap_c` is `T` before the previous `c`. Writing `g_c = T - snap_c` for the gain of appending `c` again, the pair evolves as `(g0, g1) -> (g0, g0 + g1)` for a `0` and `(g0 + g1, g1)` for a `1`, starting from `(1, 1)`, and the invariant `T = g0 + g1 - 1` holds throughout. Reaching exactly `n` distinct subsequences therefore means reaching a coprime pair `(a, n + 2 - a)` from `(1, 1)` by those moves, using subtractive-Euclidean steps as the length. The optimum is the minimum step count over all coprime `a`; strong candidates are floors of `(n + 2) * p / q` for small coprime `p, q` and neighbours of powers of two. Reversing the subtractive Euclid path of the best pair gives the appended characters in forward order.

## Complexity Analysis

- **Time Complexity:** O(log n) candidate evaluations, each O(log n)
- **Space Complexity:** O(log n)
