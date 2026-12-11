## Approach

Let `f[s]` be the number of ways to reach sum `s`. Considering the last throw gives `f[s] = f[s-1] + ... + f[s-6]`, with `f[0] = 1` and `f` of a negative sum equal to `0`. The vector `[f[s], f[s-1], ..., f[s-5]]` advances by a fixed 6x6 companion matrix (first row all ones, subdiagonal ones), so raise that matrix to the power `n` by binary exponentiation and apply it to the initial state at `s = 0`, all modulo `1_000_000_007`.

## Complexity Analysis

- **Time Complexity:** O(6^3 log n) for matrix exponentiation
- **Space Complexity:** O(6^2) = O(1)
