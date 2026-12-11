## Approach

The `A` squares form a permutation matrix and so do the `B` squares, and the only interaction is that no square may receive both letters. Count pairs of permutations that extend the placed letters, using inclusion–exclusion over a set `K` of "doubled" squares that receive both letters. A doubled square must be one of three kinds:
1. an empty square whose row and column contain no letter at all;
2. a square already holding `A` whose row and column contain no `B` (there are `pa` of these);
3. a square holding `B` whose row and column contain no `A` (there are `pb` of these).

Squares of different kinds never share a row or column, so choose `k` non-attacking squares of the first kind in `C(r,k)·C(c,k)·k!` ways, where `r` and `c` count the rows and columns without any letter. Choose `x` squares of kind 2 and `y` of kind 3 freely. The remaining `A` permutation then has `(freeA − k − y)!` completions and the `B` permutation `(freeB − k − x)!`. The sums over `x` and `y` are independent, so the answer is `Σ_k (−1)^k C(r,k) C(c,k) k! · F(freeA − k, pb) · F(freeB − k, pa)`, where `F(m, p) = Σ_y (−1)^y C(p, y) (m − y)!`.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Space Complexity:** O(n²) to read the grid

## Implementation

```python
import sys

MOD = 10**9 + 7


def main():
    tokens = sys.stdin.buffer.read().split()
    n = int(tokens[0])
    grid = [row.decode() for row in tokens[1:1 + n]]

    row_a = [False] * n; row_b = [False] * n; col_a = [False] * n; col_b = [False] * n
    for i, row in enumerate(grid):
        for j, ch in enumerate(row):
            if ch == 'A':
                row_a[i] = col_a[j] = True
            elif ch == 'B':
                row_b[i] = col_b[j] = True

    free_a = row_a.count(False)                                   # rows still needing an A
    free_b = row_b.count(False)
    empty_rows = sum(1 for i in range(n) if not row_a[i] and not row_b[i])
    empty_cols = sum(1 for j in range(n) if not col_a[j] and not col_b[j])
    # placed letters that the other permutation could still land on
    a_targets = sum(1 for i, row in enumerate(grid) for j, ch in enumerate(row)
                    if ch == 'A' and not row_b[i] and not col_b[j])
    b_targets = sum(1 for i, row in enumerate(grid) for j, ch in enumerate(row)
                    if ch == 'B' and not row_a[i] and not col_a[j])

    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], MOD - 2, MOD)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD

    def binom(a, b):
        return 0 if b < 0 or b > a else fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD

    def completions(free, targets):
        # permutations of `free` rows, inclusion-exclusion over `targets` forbidden squares
        total = 0
        for y in range(min(free, targets) + 1):
            term = binom(targets, y) * fact[free - y] % MOD
            total += -term if y % 2 else term
        return total % MOD

    answer = 0
    for k in range(min(empty_rows, empty_cols) + 1):
        doubled = binom(empty_rows, k) * binom(empty_cols, k) % MOD * fact[k] % MOD
        term = doubled * completions(free_a - k, b_targets) % MOD * completions(free_b - k, a_targets) % MOD
        answer += -term if k % 2 else term
    sys.stdout.write(f'{answer % MOD}\n')


main()
```
