## Approach

Let `g[m]` be the number of array elements that contain all bits of `m` (supersets of `m`), computed with a sum over supersets on masks below the smallest power of two greater than `n`. A non-empty subset has an and that is a superset of `m` exactly when all of its elements are supersets of `m`, so there are `F[m] = 2^g[m] − 1` such subsets. `F` is the superset sum of the wanted exact counts `f`, so run the inverse transform: for each bit, subtract `F[m | bit]` from `F[m]` for every `m` without that bit. Then print `f[0..n]`. Keep every value reduced modulo `10^9 + 7`, and add the modulus after subtractions so values stay non-negative.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
