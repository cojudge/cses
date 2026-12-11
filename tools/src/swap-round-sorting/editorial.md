## Approach

Decompose the permutation into cycles of `i -> x[i]`. A cycle of length 1 needs no round and length 2 needs one round; any longer cycle cannot be sorted in one round (a single round is an involution, while an L-cycle with L ≥ 3 is not), so the answer is 0, 1 or 2 rounds according to the longest cycle. Two rounds always suffice: on a cycle `c[0..L-1]` (in following order), round 1 applies the reflection `tau(j) = -j (mod L)` and round 2 applies `sigma(j) = 1 - j (mod L)`. Both are involutions, hence disjoint swaps within each round, and `sigma(tau(j)) = j + 1` sends every element exactly to its target position, sorting the cycle.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
