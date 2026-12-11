## Approach

Splitting a heap into two heaps is an impartial game, so by the Sprague-Grundy theorem each heap size `n` gets Grundy value `g[n] = mex { g[a] xor g[n-a] : 1 ≤ a < n-a }`, with `g[1] = g[2] = 0` since such heaps cannot be split into two unequal nonempty heaps. A single starting heap is losing exactly when `g[n] = 0`, and the recurrence is far too expensive to rebuild up to `10^6` at runtime (it is quadratic in the heap size), so the program uses the precomputed P-positions: computing the recurrence directly confirms the losing sizes `1, 2, 4, 7, 10, 20, 23, 26, 50, 53, 270, ..., 1222`, and published Grundy-value tables (OEIS A036685; zero counts in ranges far beyond `10^6`) confirm that there is no other losing size up to `10^6`. Every other heap size has a nonzero Grundy value and is winning for the first player.

## Complexity Analysis

- **Time Complexity:** O(t) for `t` queries after an O(1) table lookup
- **Space Complexity:** O(1) besides the fixed table of losing sizes
