## Approach

Precompute for every cell the lengths of the monochromatic runs ending there extending left (`right`) and up (`up`). A square of side `s` ending at `(i, j)` has its bottom and right borders monochromatic exactly when both runs at `(i, j)` are at least `s`, which bounds the candidate sizes by `lim = min(right[i][j], up[i][j])`; for those sizes the remaining two borders are monochromatic exactly when the run ending at the top-right corner `(i-s+1, j)` and the run ending at the bottom-left corner `(i, j-s+1)` also reach `s` (the corner letters then automatically agree with the letter of `(i, j)`). Counting the sizes passing both checks for every cell gives the per-letter totals.

## Complexity Analysis

- **Time Complexity:** O(n^2 + sum over cells of min(right, up)) — linearithmic in practice on non-uniform grids, O(n^3) worst case on a uniform grid
- **Space Complexity:** O(n^2) for the two run-length tables
