## Approach

The `A` squares form a permutation matrix and so do the `B` squares, and the only interaction is that no square may receive both letters. Count pairs of permutations that extend the placed letters, using inclusion–exclusion over a set `K` of "doubled" squares that receive both letters. A doubled square must be one of three kinds:
1. an empty square whose row and column contain no letter at all;
2. a square already holding `A` whose row and column contain no `B` (there are `pa` of these);
3. a square holding `B` whose row and column contain no `A` (there are `pb` of these).

Squares of different kinds never share a row or column, so choose `k` non-attacking squares of the first kind in `C(r,k)·C(c,k)·k!` ways, where `r` and `c` count the rows and columns without any letter. Choose `x` squares of kind 2 and `y` of kind 3 freely. The remaining `A` permutation then has `(freeA − k − y)!` completions and the `B` permutation `(freeB − k − x)!`. The sums over `x` and `y` are independent, so the answer is `Σ_k (−1)^k C(r,k) C(c,k) k! · F(freeA − k, pb) · F(freeB − k, pa)`, where `F(m, p) = Σ_y (−1)^y C(p, y) (m − y)!`.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n²) to read the grid
