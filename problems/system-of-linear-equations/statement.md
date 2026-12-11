You are given `n` linear equations in `m` unknowns `x[1], ..., x[m]`, all taken modulo the prime `P = 10^9+7`:

`a[i][1]·x[1] + a[i][2]·x[2] + ... + a[i][m]·x[m] ≡ b[i] (mod P)` for `i = 1, ..., n`.

Find any values `0 ≤ x[j] < P` that satisfy all equations.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains `m + 1` integers `a[i][1], ..., a[i][m], b[i]`.

**Output**

Print `m` integers `x[1], ..., x[m]` with `0 ≤ x[j] < 10^9+7` satisfying all equations. If there are several solutions, print any of them.

If no solution exists, print only `-1`.

**Constraints:**

- 1 ≤ n, m ≤ 500
- 0 ≤ a[i][j], b[i] < 10^9+7
