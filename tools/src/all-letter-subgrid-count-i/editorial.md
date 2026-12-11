## Approach

For a square ending at `(i, j)` to contain a given letter, its side must reach the nearest occurrence of that letter up-left of `(i, j)`; the side needed for that letter is one plus their Chebyshev distance. That distance for all cells and one letter at a time satisfies a simple DP over the three predecessors (above, left, diagonally above-left), and taking the maximum of the needed sides over all `k` letters gives the smallest square ending at `(i, j)` containing every letter (or reports impossibility early if some letter never occurs). Every larger square ending at the same corner also contains all letters, contributing `lim - need + 1` squares where `lim = min(i, j) + 1`.

## Complexity Analysis

- **Time Complexity:** O(k n^2) for the per-letter distance transforms
- **Space Complexity:** O(n^2) for the per-cell maxima (plus O(n) rolling rows)
